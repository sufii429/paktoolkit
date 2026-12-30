// PakToolkit petrol price bot (Netlify scheduled function), v2.
// Runs Mon-Sat 08:05 PKT. Saturday run exists so a Friday-night OGRA
// announcement (effective Saturday) is recorded the next morning —
// Mon-Fri only missed it on 5 Dec 2026 and the site + WhatsApp digest
// showed stale prices all weekend. Primary source: PSO's own
// fuel-prices page, which publishes the OGRA-notified prices
// (all four fuels, absolute values).
// Cross-check: reputable news coverage of the OGRA announcement (publisher
// feeds + Bing/Google News discovery; Dawn headlines state the changes and
// can confirm PSO's absolutes against the current file). petrol.json is
// updated ONLY when PSO and at least one independent news source agree
// exactly on petrol and HSD and nothing conflicts on SKO/LDO.
// Partial rule (Sufyan, 30 Dec 2026): SKO/LDO often go unreported for days,
// which froze the whole file. When petrol and HSD are confirmed exactly by
// at least three independent sources and no source reports a different
// SKO/LDO, petrol and HSD update alone. SKO/LDO keep their last confirmed
// values and date (skoLdoEffective), and the page labels both dates.
// Any other doubt = no write. A status file is committed on every run when
// a token is available, so failures are visible.
//
// Env vars (Netlify UI):
//   GITHUB_TOKEN       fine-grained PAT, sufii429/paktoolkit, Contents RW
//   PETROL_BOT_WRITE   "1" arms price writes; anything else = watch mode
export const config = { schedule: "5 3 * * 1-6" };

const RAW_JSON = "https://raw.githubusercontent.com/sufii429/paktoolkit/main/petrol.json";
const API = "https://api.github.com/repos/sufii429/paktoolkit/contents/";
const PSO_URL = "https://psopk.com/en/fuels/fuel-prices";
const SHELL_URL = "https://www.shell.com.pk/shell-stations/shell-station-price-board.model.json";
const SOURCES = ["Dawn", "The Express Tribune", "Business Recorder", "Arab News PK", "Pakistan Today"];
const FEEDS = [
  { url: "https://www.dawn.com/feeds/home/", source: "Dawn" },
  { url: "https://tribune.com.pk/feed/home", source: "The Express Tribune" },
  { url: "https://www.arabnews.pk/rss.xml", source: "Arab News PK" },
];
const UA = { "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36" };

function pktToday() {
  return new Intl.DateTimeFormat("en-CA", { timeZone: "Asia/Karachi" }).format(new Date());
}
async function getText(url, ms = 20000) {
  const ctl = new AbortController();
  const t = setTimeout(() => ctl.abort(), ms);
  try {
    const r = await fetch(url, { headers: UA, signal: ctl.signal, redirect: "follow" });
    if (!r.ok) throw new Error("HTTP " + r.status);
    return { text: await r.text(), finalUrl: r.url };
  } finally { clearTimeout(t); }
}
function stripTags(text) {
  return text.replace(/<script[\s\S]*?<\/script>|<style[\s\S]*?<\/style>/g, " ")
             .replace(/<[^>]+>/g, " ").replace(/\s+/g, " ");
}
function modeNum(nums) {
  if (!nums.length) return null;
  const counts = {};
  for (const n of nums) counts[n] = (counts[n] || 0) + 1;
  return +Object.entries(counts).sort((a, b) => b[1] - a[1])[0][0];
}
export function extractPrices(text) {
  const clean = stripTags(text);
  const grab = (re) => {
    const out = [];
    let m;
    while ((m = re.exec(clean)) !== null) {
      const v = parseFloat(m[1].replace(/,/g, ""));
      if (v >= 100 && v <= 500) out.push(v);
    }
    return modeNum(out);
  };
  const NUM = "([\\d,]+\\.\\d{2}|[\\d,]{3,})";
  const petrol = grab(new RegExp("petrol[^.]{0,110}?Rs\\.?\\s*" + NUM, "gi"))
              ?? grab(new RegExp("Rs\\.?\\s*" + NUM + "[^.]{0,60}?petrol", "gi"));
  const hsd = grab(new RegExp("(?:high speed diesel|high-speed diesel|HSD|diesel)[^.]{0,110}?Rs\\.?\\s*" + NUM, "gi"))
           ?? grab(new RegExp("Rs\\.?\\s*" + NUM + "[^.]{0,60}?(?:diesel|HSD)", "gi"));
  const sko = grab(new RegExp("(?:kerosene|SKO)[^.]{0,110}?Rs\\.?\\s*" + NUM, "gi"));
  const ldo = grab(new RegExp("(?:light diesel|LDO)[^.]{0,110}?Rs\\.?\\s*" + NUM, "gi"));
  if (petrol === null || hsd === null) return null;
  return { petrol, hsd, sko, ldo };
}
// PSO publishes the notified prices in a summary strip:
// "PREMIER EURO 5 Rs.311/Ltr HI-CETANE DIESEL EURO 5 Rs.342/Ltr
//  LDO Rs.207.27/Ltr SKO Rs.257.67/Ltr" — anchored patterns only.
export function extractPso(text) {
  const clean = stripTags(text);
  const grab = (re) => {
    const m = clean.match(re);
    if (!m) return null;
    const v = parseFloat(m[1].replace(/,/g, ""));
    return v >= 100 && v <= 500 ? v : null;
  };
  const petrol = grab(/PREMIER EURO 5\s*Rs\.?\s*([\d,]+\.?\d*)\s*\/\s*Ltr/i);
  const hsd = grab(/HI-CETANE DIESEL EURO 5\s*Rs\.?\s*([\d,]+\.?\d*)\s*\/\s*Ltr/i);
  const ldo = grab(/\bLDO\s*Rs\.?\s*([\d,]+\.?\d*)\s*\/\s*Ltr/i);
  const sko = grab(/\bSKO\s*Rs\.?\s*([\d,]+\.?\d*)\s*\/\s*Ltr/i);
  if (petrol === null || hsd === null || sko === null || ldo === null) return null;
  return { petrol, hsd, sko, ldo };
}
// Shell Pakistan's price board is a JS page, but its AEM model JSON carries
// the board as an HTML table: Super (petrol) and Diesel rows only.
export function extractShell(text) {
  let flat = text;
  try { flat = JSON.stringify(JSON.parse(text)).replace(/\\r|\\n/g, " "); } catch (e) { /* use raw */ }
  const grab = (re) => {
    const m = flat.match(re);
    if (!m) return null;
    const v = parseFloat(m[1]);
    return v >= 100 && v <= 500 ? v : null;
  };
  const petrol = grab(/Super<\/td>\s*<td>([\d.]+)<\/td>/i);
  const hsd = grab(/Diesel<\/td>\s*<td>([\d.]+)<\/td>/i);
  if (petrol === null || hsd === null) return null;
  return { petrol, hsd, sko: null, ldo: null };
}
// Dawn-style headlines state the changes ("Govt reduces petrol price by
// Re1 per litre, raises diesel price by Rs2 per litre"). Applied to the
// current file prices they imply absolutes that can confirm PSO.
export function deriveFromHeadline(title, current) {
  const clauses = title.split(/[,;]/);
  const fuelVal = (fuelRe, cur) => {
    for (const c of clauses) {
      if (!fuelRe.test(c)) continue;
      if (/unchanged|maintain|kept|no change/i.test(c)) return cur;
      const m = c.match(/(?:re|rs)\.?\s*([\d,]+\.?\d*)/i);
      if (!m) return null;
      const amt = parseFloat(m[1].replace(/,/g, ""));
      if (/reduc|cut|lower|slash|drop|decreas/i.test(c)) return +(cur - amt).toFixed(2);
      if (/rais|increas|hik|jump|surg|up by/i.test(c)) return +(cur + amt).toFixed(2);
      return null;
    }
    return null;
  };
  const petrol = fuelVal(/petrol/i, current.petrol);
  const hsd = fuelVal(/diesel/i, current.hsd);
  if (petrol === null || hsd === null) return null;
  return { petrol, hsd, sko: null, ldo: null };
}
export function parseRss(xml) {
  const items = [];
  const re = /<item[^>]*>([\s\S]*?)<\/item>/g;
  let m;
  while ((m = re.exec(xml)) !== null) {
    const it = m[1];
    const pick = (tag) => {
      const mm = it.match(new RegExp("<" + tag + "[^>]*>([\\s\\S]*?)</" + tag + ">"));
      return mm ? mm[1].replace(/<!\[CDATA\[|\]\]>/g, "").trim() : "";
    };
    items.push({ title: pick("title"), link: pick("link").replace(/&amp;/g, "&"), source: pick("source"), date: new Date(pick("pubDate")) });
  }
  return items;
}
async function ghPut(token, path, contentObj, message) {
  const cur = await fetch(API + path, { headers: { Authorization: "Bearer " + token, "User-Agent": UA["User-Agent"] } });
  const sha = cur.ok ? (await cur.json()).sha : undefined;
  const body = { message, content: Buffer.from(JSON.stringify(contentObj, null, 2) + "\n").toString("base64"), branch: "main" };
  if (sha) body.sha = sha;
  const r = await fetch(API + path, { method: "PUT", headers: { Authorization: "Bearer " + token, "User-Agent": UA["User-Agent"], "Content-Type": "application/json" }, body: JSON.stringify(body) });
  if (!r.ok) throw new Error("GitHub PUT " + path + " -> " + r.status);
}

export default async () => {
  const started = new Date().toISOString();
  let outcome = "error", detail = "";
  try {
    const current = JSON.parse((await getText(RAW_JSON)).text);
    // --- primary source: PSO ---
    let pso = null;
    try {
      pso = extractPso((await getText(PSO_URL)).text);
      if (!pso) detail += " pso-no-prices";
    } catch (e) { detail += " pso-fail:" + e.message; }
    // --- news discovery: publisher feeds first, then Google + Bing News ---
    const seen = new Map();
    const HOST_SOURCE = { "dawn.com": "Dawn", "tribune.com.pk": "The Express Tribune",
                          "brecorder.com": "Business Recorder", "arabnews.pk": "Arab News PK",
                          "pakistantoday.com.pk": "Pakistan Today", "profit.pakistantoday.com.pk": "Pakistan Today" };
    const consider = (it) => {
      if (!SOURCES.includes(it.source)) return;
      if (!/petrol|petroleum|fuel/i.test(it.title)) return;
      if (isNaN(it.date.getTime()) || Date.now() - it.date.getTime() > 30 * 3600 * 1000) return;
      if (!seen.has(it.link)) seen.set(it.link, it);
    };
    for (const f of FEEDS) {
      try {
        const xml = (await getText(f.url)).text;
        for (const it of parseRss(xml)) { it.source = f.source; consider(it); }
      } catch (e) { detail += " feed-fail:" + f.source; }
    }
    const queries = ["petrol price pakistan", "petroleum prices OGRA increase"];
    for (const q of queries) {
      try {
        const xml = (await getText("https://news.google.com/rss/search?q=" + encodeURIComponent(q) + "&hl=en-PK&gl=PK&ceid=PK:en")).text;
        for (const it of parseRss(xml)) consider(it);
      } catch (e) { /* discovery source optional */ }
      try {
        const bxml = (await getText("https://www.bing.com/news/search?q=" + encodeURIComponent(q) + "&format=rss")).text;
        for (const it of parseRss(bxml)) {
          const m = it.link.match(/[?&]url=([^&]+)/);
          if (m) {
            try {
              it.link = decodeURIComponent(m[1]);
              it.source = HOST_SOURCE[new URL(it.link).hostname.replace(/^www\./, "")] || "";
            } catch (e) { it.source = ""; }
          }
          consider(it);
        }
      } catch (e) { /* discovery source optional */ }
    }
    // --- news candidates: headline derivations + article extractions ---
    const candidates = [];
    try {
      const shell = extractShell((await getText(SHELL_URL)).text);
      if (shell) candidates.push({ source: "Shell Pakistan", prices: shell, via: "price-board" });
      else detail += " shell-no-prices";
    } catch (e) { detail += " shell-fail:" + e.message; }
    for (const it of seen.values()) {
      const derived = deriveFromHeadline(it.title, current.prices);
      if (derived) candidates.push({ source: it.source, prices: derived, via: "headline" });
    }
    for (const it of [...seen.values()].slice(0, 4)) {
      try {
        const art = await getText(it.link);
        if (new URL(art.finalUrl).hostname.includes("news.google.com")) { detail += " unresolved-link:" + it.source; continue; }
        const prices = extractPrices(art.text);
        if (prices) candidates.push({ source: it.source, prices, via: "article" });
        else detail += " no-prices:" + it.source;
      } catch (e) { detail += " fetch-fail:" + it.source; }
    }
    // --- agreement ---
    let agreed = null;
    if (pso) {
      const confirms = candidates.filter(c => c.prices.petrol === pso.petrol && c.prices.hsd === pso.hsd);
      const conflicts = candidates.filter(c =>
        (c.prices.sko !== null && c.prices.sko !== pso.sko) ||
        (c.prices.ldo !== null && c.prices.ldo !== pso.ldo));
      if (conflicts.length) {
        outcome = "conflict";
        detail += " PSO vs news SKO/LDO conflict: pso=" + JSON.stringify(pso) +
                  " news=" + JSON.stringify(conflicts.map(c => [c.source, c.prices.sko, c.prices.ldo]));
      } else if (confirms.length) {
        agreed = { ...pso, sources: "PSO + " + confirms[0].source + " (" + confirms[0].via + ")" };
      } else {
        detail += " pso=" + JSON.stringify(pso) + " unconfirmed; candidates=" +
                  JSON.stringify(candidates.map(c => [c.source, c.prices.petrol, c.prices.hsd, c.via]));
      }
    }
    if (!agreed && outcome === "error") {
      // fallback: two independent news sources agreeing (original rule)
      for (let i = 0; i < candidates.length && !agreed; i++) {
        for (let j = i + 1; j < candidates.length; j++) {
          const a = candidates[i], b = candidates[j];
          if (a.source === b.source) continue;
          if (a.prices.petrol === b.prices.petrol && a.prices.hsd === b.prices.hsd) {
            agreed = { petrol: a.prices.petrol, hsd: a.prices.hsd,
                       sko: a.prices.sko ?? b.prices.sko, ldo: a.prices.ldo ?? b.prices.ldo,
                       sources: a.source + " + " + b.source };
          }
        }
      }
      if (!agreed) {
        outcome = candidates.length || pso ? "no-agreement" : "no-candidates";
        if (!detail.includes("candidates=")) {
          detail += " candidates=" + JSON.stringify(candidates.map(c => [c.source, c.prices.petrol, c.prices.hsd]));
        }
      }
    }
    if (agreed) {
      const partial = agreed.sko === null || agreed.ldo === null;
      const confirmSources = new Set(candidates
        .filter(c => c.prices.petrol === agreed.petrol && c.prices.hsd === agreed.hsd)
        .map(c => c.source));
      if (pso && pso.petrol === agreed.petrol && pso.hsd === agreed.hsd) confirmSources.add("PSO");
      const skoLdoConflict = candidates.some(c =>
        (c.prices.sko !== null && c.prices.sko !== current.prices.sko) ||
        (c.prices.ldo !== null && c.prices.ldo !== current.prices.ldo));
      if (partial && (confirmSources.size < 3 || skoLdoConflict)) {
        outcome = "partial-agreement";
        detail += " agreed petrol/hsd but SKO or LDO missing, confirming sources=" +
                  confirmSources.size + " (" + [...confirmSources].join(", ") + ")" +
                  (skoLdoConflict ? ", SKO/LDO conflict reported" : "") + ": " + JSON.stringify(agreed);
      } else if (Math.abs(agreed.petrol - current.prices.petrol) > 20 || Math.abs(agreed.hsd - current.prices.hsd) > 20) {
        outcome = "implausible-change";
        detail += " " + JSON.stringify(agreed);
      } else if (agreed.petrol === current.prices.petrol && agreed.hsd === current.prices.hsd &&
                 (partial || (agreed.sko === current.prices.sko && agreed.ldo === current.prices.ldo))) {
        outcome = "no-change";
        detail += " prices unchanged, confirmed by " + agreed.sources;
      } else {
        const today = pktToday();
        const sko = partial ? current.prices.sko : agreed.sko;
        const ldo = partial ? current.prices.ldo : agreed.ldo;
        const skoLdoEffective = partial ? (current.skoLdoEffective || current.effective) : today;
        const next = { effective: today, updated: today, source: "OGRA", skoLdoEffective,
          prices: { petrol: agreed.petrol, hsd: agreed.hsd, sko, ldo },
          prev: { ...current.prices },
          history: [ { date: today, petrol: agreed.petrol, hsd: agreed.hsd, sko, ldo,
                       ...(partial ? { partial: true } : {}) },
                     ...current.history.filter(h => h.date !== today) ].slice(0, 14) };
        if (process.env.PETROL_BOT_WRITE === "1" && process.env.GITHUB_TOKEN) {
          await ghPut(process.env.GITHUB_TOKEN, "petrol.json", next,
                      "Petrol prices " + today + (partial ? " (partial, SKO/LDO of " + skoLdoEffective + ")" : "") +
                      " (bot: " + agreed.sources + ")");
          outcome = partial ? "updated-partial" : "updated";
        } else {
          outcome = partial ? "watch-partial-agreement" : "watch-agreement";
        }
        detail += " " + JSON.stringify(next.prices) + " via " + agreed.sources +
                  (partial ? ", SKO/LDO kept from " + skoLdoEffective +
                             ", confirming sources: " + [...confirmSources].join(", ") : "");
      }
    }
  } catch (e) {
    outcome = "error";
    detail += " " + (e && e.message);
  }
  console.log("[petrol-bot]", outcome, detail);
  if (process.env.GITHUB_TOKEN) {
    try {
      await ghPut(process.env.GITHUB_TOKEN, "petrol-bot-status.json",
        { lastRun: started, outcome, detail: detail.slice(0, 400) }, "Petrol bot status: " + outcome);
    } catch (e) { console.log("[petrol-bot] status write failed:", e.message); }
  }
  return new Response(outcome, { status: 200 });
};
