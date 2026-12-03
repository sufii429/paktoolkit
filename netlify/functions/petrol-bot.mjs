// PakToolkit petrol price bot (Netlify scheduled function).
// Runs Mon-Fri 08:05 PKT. Reads candidate fuel prices from reputable news
// coverage of the OGRA announcement, and updates petrol.json ONLY when at
// least two independent sources agree exactly on petrol and HSD (and the
// change is within a sane range). Any doubt = no write. A status file is
// committed on every run when a token is available, so failures are visible.
//
// Env vars (Netlify UI):
//   GITHUB_TOKEN       fine-grained PAT, sufii429/paktoolkit, Contents RW
//   PETROL_BOT_WRITE   "1" arms price writes; anything else = watch mode
export const config = { schedule: "5 3 * * 1-5" };

const RAW_JSON = "https://raw.githubusercontent.com/sufii429/paktoolkit/main/petrol.json";
const API = "https://api.github.com/repos/sufii429/paktoolkit/contents/";
const SOURCES = ["Dawn", "The Express Tribune", "Business Recorder", "Arab News PK", "Pakistan Today"];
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
function modeNum(nums) {
  if (!nums.length) return null;
  const counts = {};
  for (const n of nums) counts[n] = (counts[n] || 0) + 1;
  return +Object.entries(counts).sort((a, b) => b[1] - a[1])[0][0];
}
export function extractPrices(text) {
  const clean = text.replace(/<script[\s\S]*?<\/script>|<style[\s\S]*?<\/style>/g, " ")
                    .replace(/<[^>]+>/g, " ").replace(/\s+/g, " ");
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
export function parseRss(xml) {
  const items = [];
  const re = /<item>([\s\S]*?)<\/item>/g;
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
    const queries = ["petrol price pakistan", "petroleum prices OGRA increase"];
    const seen = new Map();
    const HOST_SOURCE = { "dawn.com": "Dawn", "tribune.com.pk": "The Express Tribune",
                          "brecorder.com": "Business Recorder", "arabnews.pk": "Arab News PK",
                          "pakistantoday.com.pk": "Pakistan Today", "profit.pakistantoday.com.pk": "Pakistan Today" };
    const consider = (it) => {
      if (!SOURCES.includes(it.source)) return;
      if (!/petrol|petroleum|fuel/i.test(it.title)) return;
      if (Date.now() - it.date.getTime() > 30 * 3600 * 1000) return;
      if (!seen.has(it.link)) seen.set(it.link, it);
    };
    for (const q of queries) {
      const xml = (await getText("https://news.google.com/rss/search?q=" + encodeURIComponent(q) + "&hl=en-PK&gl=PK&ceid=PK:en")).text;
      for (const it of parseRss(xml)) consider(it);
      // Bing News RSS: links carry the real publisher URL, and its headlines
      // appear within the hour, long before Google News resolves its links.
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
    }
    const candidates = [];
    for (const it of [...seen.values()].slice(0, 4)) {
      try {
        const art = await getText(it.link);
        if (new URL(art.finalUrl).hostname.includes("news.google.com")) { detail += " unresolved-link:" + it.source; continue; }
        const prices = extractPrices(art.text);
        if (prices) candidates.push({ source: it.source, prices });
        else detail += " no-prices:" + it.source;
      } catch (e) { detail += " fetch-fail:" + it.source; }
    }
    // agreement: two distinct sources with identical petrol + hsd
    let agreed = null;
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
      outcome = candidates.length ? "no-agreement" : "no-candidates";
      detail += " candidates=" + JSON.stringify(candidates.map(c => [c.source, c.prices.petrol, c.prices.hsd]));
    } else if (agreed.sko === null || agreed.ldo === null) {
      outcome = "partial-agreement";
      detail += " agreed petrol/hsd but SKO or LDO missing: " + JSON.stringify(agreed);
    } else if (Math.abs(agreed.petrol - current.prices.petrol) > 20 || Math.abs(agreed.hsd - current.prices.hsd) > 20) {
      outcome = "implausible-change";
      detail += " " + JSON.stringify(agreed);
    } else if (agreed.petrol === current.prices.petrol && agreed.hsd === current.prices.hsd &&
               agreed.sko === current.prices.sko && agreed.ldo === current.prices.ldo) {
      outcome = "no-change";
      detail += " sources agree, prices unchanged (" + agreed.sources + ")";
    } else {
      const today = pktToday();
      const next = { effective: today, updated: today, source: "OGRA",
        prices: { petrol: agreed.petrol, hsd: agreed.hsd, sko: agreed.sko, ldo: agreed.ldo },
        prev: { ...current.prices },
        history: [ { date: today, petrol: agreed.petrol, hsd: agreed.hsd, sko: agreed.sko, ldo: agreed.ldo },
                   ...current.history.filter(h => h.date !== today) ].slice(0, 14) };
      if (process.env.PETROL_BOT_WRITE === "1" && process.env.GITHUB_TOKEN) {
        await ghPut(process.env.GITHUB_TOKEN, "petrol.json", next, "Petrol prices " + today + " (bot: " + agreed.sources + ")");
        outcome = "updated";
      } else {
        outcome = "watch-agreement";
      }
      detail += " " + JSON.stringify(next.prices) + " via " + agreed.sources;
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
