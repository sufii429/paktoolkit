"use strict";
/* ============ CONFIG, rates live here, edit in ONE place ============ */
/* Bijli: base tariff per S.R.O. 279(I)/2026 (notified 12 Feb 2026),
   domestic consumers, sanctioned load under 5 kW. Billing is NOT
   progressive for non-protected consumers: every unit is charged at
   the single rate of the slab the month's total reaches. Only
   protected consumers get the benefit of one previous slab. Lifeline
   consumers pay one flat rate and no fixed charge. Fixed charges are
   Rs per kW of sanctioned load per month and rise with the slab.
   Rates and fixed charges are also editable in the on-page table,
   in case a future notification changes them. */
var BIJLI_CONFIG = {
  gstPercent: 18,
  categories: {
    nonprotected: { label: "Non-protected", slabs: [
      {upTo:100, rate:22.44, fixed:275},{upTo:200, rate:28.91, fixed:300},
      {upTo:300, rate:33.10, fixed:350},{upTo:400, rate:36.46, fixed:400},
      {upTo:500, rate:38.95, fixed:500},{upTo:600, rate:40.22, fixed:675},
      {upTo:700, rate:41.85, fixed:675},{upTo:null, rate:47.20, fixed:675} ]},
    protected: { label: "Protected", slabs: [
      {upTo:100, rate:10.54, fixed:200},{upTo:200, rate:13.01, fixed:300} ]},
    lifeline: { label: "Lifeline", slabs: [
      {upTo:50, rate:3.95, fixed:0},{upTo:100, rate:7.74, fixed:0} ]}
  }
};
/* Salary tax: Finance Act 2026 slabs for tax year 2026-27 (verified).
   Section 4AB surcharge: abolished for salaried individuals from tax
   year 2026-27, no surcharge is added for any income. */
var TAX_CONFIG = {
  slabs: [
    {upTo:600000,    base:0,       rate:0,    over:0},
    {upTo:1200000,   base:0,       rate:0.01, over:600000},
    {upTo:2200000,   base:6000,    rate:0.11, over:1200000},
    {upTo:3200000,   base:116000,  rate:0.20, over:2200000},
    {upTo:4100000,   base:316000,  rate:0.25, over:3200000},
    {upTo:5600000,   base:541000,  rate:0.29, over:4100000},
    {upTo:7000000,   base:976000,  rate:0.32, over:5600000},
    {upTo:null,      base:1424000, rate:0.35, over:7000000}
  ]
};
/* Zakat: Government-notified nisab for 1447 AH (Ramadan 2026): Rs 503,529,
   based on 52.5 tola silver (notified Feb 2026 to SBP). Editable on page. */
var ZAKAT_CONFIG = { nisab: 503529, rate: 0.025 };
var MARLA_SQFT = 272.25; /* 1 Marla = 272.25 sq ft; 1 Kanal = 20 Marla; 1 Acre = 8 Kanal */

/* ============ helpers (no HTML-string injection anywhere, textContent only) ============ */
function $(id){ return document.getElementById(id); }
function num(id){ var v = parseFloat($(id).value); return isNaN(v) ? 0 : v; }
function fmt(n){ var r = Math.round(n); if (r === 0) r = 0; /* avoid "Rs -0" */ return "Rs " + r.toLocaleString("en-PK"); }
function fmtN(n, d){ return n.toLocaleString("en-PK",{maximumFractionDigits:(d==null?2:d)}); }
function el(tag, text){ var e = document.createElement(tag); if(text != null) e.textContent = text; return e; }
function makeTable(container, headers, rows){
  /* NOTE: does NOT clear the container, callers clear first, so a headline
     appended before the table (e.g. exact age) survives. */
  var t = el("table"), thead = el("thead"), tr = el("tr");
  headers.forEach(function(h){ tr.appendChild(el("th", h)); });
  thead.appendChild(tr); t.appendChild(thead);
  var tb = el("tbody");
  rows.forEach(function(r){ var row = el("tr"); r.forEach(function(c){ row.appendChild(el("td", String(c))); }); tb.appendChild(row); });
  t.appendChild(tb); container.appendChild(t);
}
/* ============ screen-reader announcements (audit fix, 2026-11-20) ============
   Result and status regions are persistent live regions: when a tool writes
   its answer, progress or an error into one, screen readers announce it
   politely. The markup carries role="status" already; this net covers any
   region a page builds later. (Modern Web Guidance: one polite live region
   whose content changes, a region that is merely shown is not announced.) */
document.addEventListener("DOMContentLoaded", function(){
  document.querySelectorAll(".result, [id$='-status']").forEach(function(n){
    if (!n.hasAttribute("role")) n.setAttribute("role", "status");
    if (!n.hasAttribute("aria-live")) n.setAttribute("aria-live", "polite");
  });
  /* Numeric keyboards (audit fix 2, 2026-11-20): number fields without an
     explicit inputmode get one, "decimal" when the step allows fractions,
     otherwise "numeric", plus an enterkeyhint. Markup carries these
     already; this net covers fields built later by page scripts. */
  document.querySelectorAll("input[type='number']").forEach(function(n){
    if (!n.hasAttribute("inputmode")) n.setAttribute("inputmode", (n.step && n.step.indexOf(".") >= 0) ? "decimal" : "numeric");
    if (!n.hasAttribute("enterkeyhint")) n.setAttribute("enterkeyhint", "done");
  });
});
/* Subresource Integrity for CDN libraries (audit fix 3, 2026-11-20):
   sha384 hashes computed from the pinned release files themselves.
   crossorigin="anonymous" is required, without it the browser fetches
   no-cors and cannot verify a cross-origin script, so it would block it. */
var SRI = {
  pdfLib: "sha384-weMABwrltA6jWR8DDe9Jp5blk+tZQh7ugpCsF3JwSA53WZM9/14PjS5LAJNHNjAI",
  pdfJs: "sha384-/1qUCSGwTur9vjf/z9lmu/eCUYbpOTgSjmpbMQZ1/CtX2v/WcAIKqRv+U1DUCG6e",
  qrGen: "sha384-lQXOAyZwHXE55JFyrOMB7nY2Wv+m5ZWNtJcHrd1rceRQXAYNLak8ukN5TjBTcIwz"
};
function loadScript(src, integrity){
  return new Promise(function(res, rej){
    var s = document.createElement("script"); s.src = src;
    if (integrity){ s.integrity = integrity; s.crossOrigin = "anonymous"; s.referrerPolicy = "no-referrer"; }
    s.onload = res; s.onerror = function(){ rej(new Error("load failed")); };
    document.head.appendChild(s);
  });
}
var PDFLIB_URL = "https://cdn.jsdelivr.net/npm/pdf-lib@1.17.1/dist/pdf-lib.min.js";
var PDFJS_URL = "https://cdn.jsdelivr.net/npm/pdfjs-dist@3.11.174/build/pdf.min.js";
var PDFJS_WORKER = "https://cdn.jsdelivr.net/npm/pdfjs-dist@3.11.174/build/pdf.worker.min.js";
/* No SRI on the worker: browsers offer no integrity mechanism for a
   workerSrc script, so it stays pinned by exact version only. */
function loadPdfLib(){
  if (window.PDFLib) return Promise.resolve(window.PDFLib);
  return loadScript(PDFLIB_URL, SRI.pdfLib).then(function(){ return window.PDFLib; });
}
function loadPdfJs(){
  if (window.pdfjsLib) return Promise.resolve(window.pdfjsLib);
  return loadScript(PDFJS_URL, SRI.pdfJs).then(function(){
    window.pdfjsLib.GlobalWorkerOptions.workerSrc = PDFJS_WORKER;
    return window.pdfjsLib;
  });
}
var QRGEN_URL = "https://cdn.jsdelivr.net/npm/qrcode-generator@1.4.4/qrcode.min.js";
function loadQrGen(){
  if (window.qrcode) return Promise.resolve(window.qrcode);
  return loadScript(QRGEN_URL, SRI.qrGen).then(function(){ return window.qrcode; });
}
function download(url, name){ var a = el("a"); a.href = url; a.download = name; a.textContent = "Download: " + name; a.className = "dl"; return a; }
function fileToImage(file){
  return new Promise(function(res, rej){
    var img = new Image();
    img.onload = function(){ res(img); };
    img.onerror = rej;
    img.src = URL.createObjectURL(file);
  });
}
/* Home live search */
document.addEventListener("DOMContentLoaded", function(){
  var search = $("toolSearch");
  if (search) search.addEventListener("input", function(){
    var q = search.value.trim().toLowerCase();
    document.querySelectorAll(".tool-card").forEach(function(c){
      c.style.display = (!q || c.getAttribute("data-search").toLowerCase().indexOf(q) >= 0) ? "" : "none";
    });
    document.querySelectorAll(".cat-section").forEach(function(s){
      var any = false;
      s.querySelectorAll(".tool-card").forEach(function(c){ if (c.style.display !== "none") any = true; });
      s.style.display = any ? "" : "none";
    });
  });
});

/* ============ 1. Bijli Bill ============ */
function bijliMethodFor(units, category){
  /* Returns {mode, slabs, catUsed, note}. Mode "single": one slab rate
     on ALL units (non-protected, and lifeline which gets no slab
     benefit). Mode "previous": protected consumers only, the first
     slab keeps its lower rate (benefit of one previous slab). */
  if (category === "protected" && units > 200)
    return { mode: "single", slabs: BIJLI_CONFIG.categories.nonprotected.slabs, catUsed: "nonprotected",
             note: "Protected status is lost above 200 units, so all units are calculated on the non-protected tariff." };
  if (category === "lifeline" && units > 100){
    var toProtected = units <= 200;
    return { mode: toProtected ? "previous" : "single",
             slabs: toProtected ? BIJLI_CONFIG.categories.protected.slabs : BIJLI_CONFIG.categories.nonprotected.slabs,
             catUsed: toProtected ? "protected" : "nonprotected",
             note: "Lifeline tariff no longer applies above 100 units, so the " + (toProtected ? "protected" : "non-protected") + " tariff is used instead." };
  }
  return { mode: category === "protected" ? "previous" : "single",
           slabs: BIJLI_CONFIG.categories[category].slabs, catUsed: category, note: "" };
}
function bijliSlabIndex(slabs, units){
  for (var i = 0; i < slabs.length; i++)
    if (slabs[i].upTo == null || units <= slabs[i].upTo) return i;
  return slabs.length - 1;
}
function bijliSlabLabel(slabs, i){
  var prev = i === 0 ? 0 : slabs[i - 1].upTo;
  return (prev + 1) + " – " + (slabs[i].upTo == null ? "above" : slabs[i].upTo);
}
function computeBijli(units, category, gstPct, extraPerUnit, kw, overrides){
  var m = bijliMethodFor(units, category);
  /* Editable-table overrides belong to the category the user picked;
     when a fallback rule switches the tariff, official rates apply. */
  var useOv = (m.catUsed === category) ? overrides : null;
  function rateAt(i){ var o = useOv && useOv.rates ? useOv.rates[i] : null; return (o != null && !isNaN(o)) ? o : m.slabs[i].rate; }
  function fixedAt(i){ var o = useOv && useOv.fixeds ? useOv.fixeds[i] : null; return (o != null && !isNaN(o)) ? o : (m.slabs[i].fixed || 0); }
  var rows = [], base = 0, idx = bijliSlabIndex(m.slabs, units);
  if (m.mode === "previous"){
    var prev = 0;
    m.slabs.forEach(function(s, i){
      var top = (s.upTo == null ? units : Math.min(units, s.upTo));
      var u = Math.max(0, top - prev);
      if (u > 0) { rows.push([ bijliSlabLabel(m.slabs, i), u, fmtN(rateAt(i)), fmtN(u * rateAt(i)) ]); base += u * rateAt(i); }
      prev = (s.upTo == null ? units : s.upTo);
    });
  } else {
    var r = rateAt(idx);
    rows.push([ bijliSlabLabel(m.slabs, idx), units, fmtN(r), fmtN(units * r) ]);
    base = units * r;
  }
  var fixedPerKw = fixedAt(idx), fixed = fixedPerKw * kw;
  var extra = units * extraPerUnit;
  var subtotal = base + fixed + extra;
  var gst = subtotal * gstPct / 100;
  return { rows: rows, base: base, fixedPerKw: fixedPerKw, fixed: fixed, extra: extra, gst: gst, total: subtotal + gst, note: m.note };
}
function renderBijliRates(){
  var cat = $("b-cat").value, box = $("b-rates"); if (!box) return;
  box.textContent = "";
  var t = el("table"), tb = el("tbody");
  var hr = el("tr"); hr.appendChild(el("th","Slab (units)")); hr.appendChild(el("th","Rate (Rs/unit, editable)")); hr.appendChild(el("th","Fixed charge (Rs/kW, editable)")); tb.appendChild(hr);
  BIJLI_CONFIG.categories[cat].slabs.forEach(function(s, i){
    var tr = el("tr");
    tr.appendChild(el("td", bijliSlabLabel(BIJLI_CONFIG.categories[cat].slabs, i)));
    var td = el("td"), inp = el("input"); inp.type = "number"; inp.step = "0.01"; inp.min = "0";
    inp.inputMode = "decimal"; inp.enterKeyHint = "done"; /* numeric keyboard (audit fix 2, 2026-11-20) */
    inp.value = s.rate; inp.className = "rate-input"; inp.id = "b-rate-" + i;
    td.appendChild(inp); tr.appendChild(td);
    var td2 = el("td"), inp2 = el("input"); inp2.type = "number"; inp2.step = "1"; inp2.min = "0";
    inp2.inputMode = "decimal"; inp2.enterKeyHint = "done";
    inp2.value = s.fixed || 0; inp2.className = "rate-input"; inp2.id = "b-fixed-" + i;
    td2.appendChild(inp2); tr.appendChild(td2);
    tb.appendChild(tr);
  });
  t.appendChild(tb); box.appendChild(t);
}
function initBijli(){
  if (!$("b-calc")) return;
  renderBijliRates();
  $("b-cat").addEventListener("change", renderBijliRates);
  $("b-calc").addEventListener("click", function(){
    var units = num("b-units"), cat = $("b-cat").value;
    if (!units || units <= 0){
      var out0 = $("b-result"); out0.className = "result show"; out0.textContent = "";
      out0.appendChild(el("p", "Please enter the units consumed, a number above 0 (read it from your meter or your last bill)."));
      return;
    }
    var kw = num("b-kw"); if (kw < 0) kw = 0;
    var overrides = { rates: [], fixeds: [] };
    BIJLI_CONFIG.categories[cat].slabs.forEach(function(s, i){
      var f = $("b-rate-" + i); overrides.rates.push(f ? parseFloat(f.value) : s.rate);
      var g = $("b-fixed-" + i); overrides.fixeds.push(g ? parseFloat(g.value) : (s.fixed || 0));
    });
    var r = computeBijli(units, cat, num("b-gst") || 0, num("b-extra") || 0, kw, overrides);
    var out = $("b-result"); out.className = "result show"; out.textContent = "";
    out.appendChild(el("div", "Estimated bill")).className = "";
    var big = el("div", fmt(r.total)); big.className = "big"; out.appendChild(big);
    var tbl = el("div"); out.appendChild(tbl);
    makeTable(tbl, ["Slab (units)","Units","Rate (Rs)","Amount (Rs)"], r.rows);
    var lines = el("div");
    lines.appendChild(el("p", "Energy charges: " + fmt(r.base)));
    lines.appendChild(el("p", "Fixed charge (" + fmt(r.fixedPerKw) + " per kW × " + fmtN(kw) + " kW): " + fmt(r.fixed)));
    lines.appendChild(el("p", "FPA / extra charges: " + fmt(r.extra)));
    lines.appendChild(el("p", "GST: " + fmt(r.gst)));
    if (r.note) { var n = el("p", r.note); n.className = "note"; lines.appendChild(n); }
    out.appendChild(lines);
  });
}

/* ============ 2. Marla / Kanal ============ */
var AREA_TO_SQFT = { marla: 272.25, kanal: 272.25 * 20, sqft: 1, sqyard: 9, sqm: 10.7639, acre: 272.25 * 20 * 8 };
function convertArea(value, from){ var sqft = value * AREA_TO_SQFT[from], out = {}; for (var k in AREA_TO_SQFT) out[k] = sqft / AREA_TO_SQFT[k]; return out; }
function initArea(){
  if (!$("a-calc")) return;
  $("a-calc").addEventListener("click", function(){
    var r = convertArea(num("a-value"), $("a-from").value);
    var out = $("a-result"); out.className = "result show"; out.textContent = "";
    makeTable(out, ["Unit","Value"], [
      ["Marla", fmtN(r.marla)],["Kanal", fmtN(r.kanal)],["Square Feet", fmtN(r.sqft)],
      ["Square Yard (Gaj)", fmtN(r.sqyard)],["Square Metre", fmtN(r.sqm)],["Acre", fmtN(r.acre, 4)] ]);
  });
}

/* ============ 3. Salary Tax ============ */
function computeTax(annual){
  var slab = TAX_CONFIG.slabs[TAX_CONFIG.slabs.length - 1];
  for (var i = 0; i < TAX_CONFIG.slabs.length; i++){
    if (TAX_CONFIG.slabs[i].upTo == null || annual <= TAX_CONFIG.slabs[i].upTo) { slab = TAX_CONFIG.slabs[i]; break; }
  }
  var base = slab.base + slab.rate * Math.max(0, annual - slab.over);
  /* No surcharge: Section 4AB surcharge abolished for salaried
     individuals from tax year 2026-27 (Finance Act 2026). */
  return { baseTax: base, surcharge: 0, totalTax: base };
}
function initTax(){
  if (!$("t-calc")) return;
  $("t-calc").addEventListener("click", function(){
    var monthlyIn = num("t-monthly"), annualIn = num("t-annual");
    var annual = annualIn > 0 ? annualIn : monthlyIn * 12;
    var r = computeTax(annual), takeAnnual = annual - r.totalTax;
    var out = $("t-result"); out.className = "result show"; out.textContent = "";
    var big = el("div", "Tax per month: " + fmt(r.totalTax / 12)); big.className = "big"; out.appendChild(big);
    makeTable(out, ["Item","Amount"], [
      ["Annual salary", fmt(annual)],["Annual tax (base)", fmt(r.baseTax)],
      ["Surcharge, Section 4AB (abolished for salaried individuals from tax year 2026-27)", fmt(0)],
      ["Total annual tax", fmt(r.totalTax)],["Take-home per year", fmt(takeAnnual)],
      ["Take-home per month", fmt(takeAnnual / 12)] ]);
  });
}

/* ============ 4. MDCAT Aggregate ============ */
function computeAggregate(mObt, mTot, fObt, fTot, dObt, dTot){
  return (mObt / mTot * 100 * 0.10) + (fObt / fTot * 100 * 0.40) + (dObt / dTot * 100 * 0.50);
}
function initMdcat(){
  if (!$("m-calc")) return;
  $("m-calc").addEventListener("click", function(){
    var agg = computeAggregate(num("m-mat-o"), num("m-mat-t") || 1, num("m-fsc-o"), num("m-fsc-t") || 1, num("m-md-o"), num("m-md-t") || 1);
    var out = $("m-result"); out.className = "result show"; out.textContent = "";
    var big = el("div", "Aggregate: " + agg.toFixed(2) + "%"); big.className = "big"; out.appendChild(big);
    makeTable(out, ["Part","Contribution"], [
      ["Matric (10%)", (num("m-mat-o") / (num("m-mat-t") || 1) * 10).toFixed(2) + "%"],
      ["FSc (40%)", (num("m-fsc-o") / (num("m-fsc-t") || 1) * 40).toFixed(2) + "%"],
      ["MDCAT (50%)", (num("m-md-o") / (num("m-md-t") || 1) * 50).toFixed(2) + "%"] ]);
  });
}

/* ============ 5. Zakat ============ */
function computeZakat(totalAssets, liabilities, nisab){
  var net = Math.max(0, totalAssets - liabilities);
  return { net: net, reached: net >= nisab, zakat: net >= nisab ? net * ZAKAT_CONFIG.rate : 0 };
}
function initZakat(){
  if (!$("z-calc")) return;
  if ($("z-nisab")) $("z-nisab").value = ZAKAT_CONFIG.nisab;
  $("z-calc").addEventListener("click", function(){
    var assets = num("z-cash") + num("z-gold") + num("z-silver") + num("z-other");
    var nisab = num("z-nisab") || ZAKAT_CONFIG.nisab;
    var r = computeZakat(assets, num("z-liab"), nisab);
    var out = $("z-result"); out.className = "result show"; out.textContent = "";
    var big = el("div", r.reached ? "Zakat due: " + fmt(r.zakat) : "Nisab not reached, no Zakat due on these assets");
    big.className = "big"; out.appendChild(big);
    makeTable(out, ["Item","Amount"], [["Total assets", fmt(assets)],["Liabilities", fmt(num("z-liab"))],
      ["Net zakatable assets", fmt(r.net)],["Nisab used", fmt(nisab)],["Zakat at 2.5%", fmt(r.zakat)] ]);
  });
}

/* ============ 6. Image Compressor to KB ============ */
function canvasBlob(canvas, type, q){ return new Promise(function(res){ canvas.toBlob(res, type, q); }); }
function initCompress(){
  if (!$("c-go")) return;
  if ($("c-file")) $("c-file").addEventListener("change", function(){
    var f0 = this.files[0];
    if (f0) $("c-status").textContent = "Selected: " + f0.name + " (" + fmtN(f0.size / 1024, 1) + " KB)";
  });
  $("c-go").addEventListener("click", async function(){
    var f = $("c-file").files[0], out = $("c-result"), status = $("c-status");
    out.textContent = ""; status.textContent = "";
    if (!f) { status.textContent = "Please choose an image first."; return; }
    var target = (num("c-target") || 200) * 1024;
    if (f.size <= target){
      /* Already under the target, hand the original back untouched instead
         of re-encoding it smaller for no reason (audit follow-up, 2026-11-10:
         a 9.3 KB photo with a 20 KB target was being squashed to 5 KB). */
      out.className = "result show";
      out.appendChild(el("p", "Before: " + fmtN(f.size / 1024, 1) + " KB  →  After: " + fmtN(f.size / 1024, 1) + " KB, your image is already under the target, so it is kept exactly as it is (best quality)."));
      var pv0 = document.createElement("img"); pv0.className = "preview"; pv0.alt = "Compressed image preview";
      pv0.src = URL.createObjectURL(f); out.appendChild(pv0);
      out.appendChild(download(URL.createObjectURL(f), f.name));
      status.textContent = "";
      return;
    }
    status.textContent = "Working on: " + f.name + " (" + fmtN(f.size / 1024, 1) + " KB)";
    try {
      var img = await fileToImage(f);
      var scale = 1, blob = null;
      for (var round = 0; round < 12 && !blob; round++){
        var cv = document.createElement("canvas");
        cv.width = Math.max(1, Math.round(img.naturalWidth * scale));
        cv.height = Math.max(1, Math.round(img.naturalHeight * scale));
        var ctx = cv.getContext("2d"); ctx.fillStyle = "#fff"; ctx.fillRect(0, 0, cv.width, cv.height);
        ctx.drawImage(img, 0, 0, cv.width, cv.height);
        /* Coarse quality sweep, then a short bisection inside the winning
           bracket, lands much closer to the target than the old 0.07 steps
           (20 KB target used to come out at 16.5 KB). */
        for (var q = 0.92; q >= 0.05; q -= 0.06){
          var b = await canvasBlob(cv, "image/jpeg", q);
          if (b && b.size <= target) {
            blob = b;
            var lo2 = q, hi2 = Math.min(0.92, q + 0.06);
            for (var it = 0; it < 4; it++){
              var mid = (lo2 + hi2) / 2, mb = await canvasBlob(cv, "image/jpeg", mid);
              if (mb && mb.size <= target) { blob = mb; lo2 = mid; } else { hi2 = mid; }
            }
            break;
          }
        }
        if (!blob) scale *= 0.8;
      }
      if (!blob) { status.textContent = "Could not reach the target size; try a larger target KB."; return; }
      out.className = "result show";
      out.appendChild(el("p", "Before: " + fmtN(f.size / 1024, 1) + " KB  →  After: " + fmtN(blob.size / 1024, 1) + " KB"));
      var pv = document.createElement("img"); pv.className = "preview"; pv.alt = "Compressed image preview";
      pv.src = URL.createObjectURL(blob); out.appendChild(pv);
      out.appendChild(download(URL.createObjectURL(blob), "compressed.jpg"));
    } catch(e){ status.textContent = "That file could not be read as an image."; }
  });
}

/* ============ 7. Passport Photo ============ */
/* Background removal: the IMG.LY matting engine (@imgly/background-removal)
  , a photo-grade segmentation model that keeps hair edges clean, which the
   lighter MediaPipe selfie model (built for video calls) could not (Mazeen's
   tests, 2026-11-09). The same engine as the Gemini-built maker he reviewed
   and approved adopting. Runs 100% in the visitor's browser, the photo
   never leaves the device; the model downloads once from CDN (~40 MB) and
   is cached by the browser. Lazy-loaded via dynamic import on first removal
   only. The finished cut-out is cached per photo, so zoom changes and the
   print sheet stay instant. */
var IMGLY_URL = "https://esm.sh/@imgly/background-removal@1.4.5"; /* jsDelivr's +esm bundle of this package is broken (lodash named-export failure, diagnosed 2026-11-09); esm.sh serves a working build */
var imglyModPromise = null, imglyWarmPromise = null, imglyCutout = null, imglyCutoutKey = null;
function loadImglyModule(){
  if (!imglyModPromise) imglyModPromise = import(IMGLY_URL);
  return imglyModPromise;
}
function loadImgly(){
  return loadImglyModule().then(function(m){ return m.default || m.removeBackground; });
}
function imglyConfig(onProgress){
  return {
    model: "medium", /* 1.4.5 schema: "small" (44 MB) | "medium" (88 MB). Head-to-head on Mazeen's selfie, 2026-11-09: medium's hair edges are smooth and natural; small's are ragged with a pale fringe, medium stays live on his "whichever works better" instruction. */
    output: { format: "image/png", quality: 1 },
    progress: onProgress
  };
}
/* Intent preload (Mazeen's agreed jugaad, 2026-11-09): as soon as the visitor
   picks a photo or chooses a White/Blue background, warm the model in the
   background with a slim % line, so "Make" feels instant, without forcing
   an 88 MB download on every casual page view. */
function warmImgly(onProgress){
  if (imglyWarmPromise) return imglyWarmPromise;
  imglyWarmPromise = loadImglyModule().then(function(m){
    if (m && m.preload) return m.preload(imglyConfig(onProgress));
  }).catch(function(){ /* warm-up is best-effort; Make retries and reports normally */ });
  return imglyWarmPromise;
}
function imglyRemove(img, fileKey, statusEl){
  if (imglyCutout && imglyCutoutKey === fileKey) return Promise.resolve(imglyCutout);
  return loadImgly().then(function(removeBackground){
    var iw = img.naturalWidth, ih = img.naturalHeight;
    var scale = Math.min(1, 1536 / Math.max(iw, ih));
    var ic = document.createElement("canvas");
    ic.width = Math.max(1, Math.round(iw * scale)); ic.height = Math.max(1, Math.round(ih * scale));
    ic.getContext("2d").drawImage(img, 0, 0, ic.width, ic.height);
    return new Promise(function(resolve, reject){
      ic.toBlob(function(blob){ if (blob) resolve(blob); else reject(new Error("input encode failed")); }, "image/png");
    }).then(function(blob){
      return removeBackground(blob, imglyConfig(function(key, current, total){
        if (!statusEl) return;
        if (key.indexOf("fetch") === 0 && total > 0) statusEl.textContent = "Downloading the AI model: " + Math.round(100 * current / total) + "% (first time only, then it stays cached)";
        else statusEl.textContent = "Removing the background…";
      }));
    }).then(function(outBlob){
      return new Promise(function(resolve, reject){
        var u = URL.createObjectURL(outBlob), cut = new Image();
        cut.onload = function(){
          var cc = document.createElement("canvas");
          cc.width = cut.naturalWidth; cc.height = cut.naturalHeight;
          var cctx2 = cc.getContext("2d");
          cctx2.drawImage(cut, 0, 0);
          URL.revokeObjectURL(u);
          /* Solidify the matte: the model sometimes leaves broad skin areas
             (a bare shoulder) at mid alpha, composited they look like a blue
             ghost, and a gentle curve cannot rescue alphas that low. Rule:
             a pixel DEEP inside the person (far from any background pixel)
             with any real alpha is body, force it solid. Pixels near the
             boundary keep a soft lift, so hair edges stay natural; genuine
             gaps (between curls, arm-to-torso) sit at ~0 alpha and stay open. */
          var W2 = cc.width, H2 = cc.height;
          var id = cctx2.getImageData(0, 0, W2, H2), dd = id.data;
          /* Morphological closing (dilate x2, then erode x2): seals thin
             zero-alpha channels the model cuts along wires/cords crossing
             the body, and thin edge slivers, anything narrower than ~4px.
             Wide genuine gaps (between hair curls) and the silhouette's
             large shapes pass through unchanged. */
          var aIn = new Float32Array(W2 * H2), aTmp = new Float32Array(W2 * H2), aPass, pi, pj, pk;
          for (pi = 0; pi < W2 * H2; pi++) aIn[pi] = dd[pi * 4 + 3];
          for (pk = 0; pk < 2; pk++){
            for (pj = 0; pj < W2 * H2; pj++){
              var ax = pj % W2, ay = (pj - ax) / W2, mx = 0;
              for (var ddy = -1; ddy <= 1; ddy++) for (var ddx = -1; ddx <= 1; ddx++){
                var nx = ax + ddx, ny = ay + ddy;
                if (nx >= 0 && nx < W2 && ny >= 0 && ny < H2) mx = Math.max(mx, aIn[ny * W2 + nx]);
              }
              aTmp[pj] = mx;
            }
            aPass = aIn; aIn = aTmp; aTmp = aPass;
          }
          for (pk = 0; pk < 2; pk++){
            for (pj = 0; pj < W2 * H2; pj++){
              var ax2 = pj % W2, ay2 = (pj - ax2) / W2, mn2 = 255;
              for (var edy = -1; edy <= 1; edy++) for (var edx = -1; edx <= 1; edx++){
                var ex = ax2 + edx, ey = ay2 + edy;
                if (ex >= 0 && ex < W2 && ey >= 0 && ey < H2) mn2 = Math.min(mn2, aIn[ey * W2 + ex]);
              }
              aTmp[pj] = mn2;
            }
            aPass = aIn; aIn = aTmp; aTmp = aPass;
          }
          for (pi = 0; pi < W2 * H2; pi++) dd[pi * 4 + 3] = Math.round(aIn[pi]);
          var dist = new Float32Array(W2 * H2), INF = 1e6, xx, yy, qq;
          for (qq = 0; qq < W2 * H2; qq++) dist[qq] = dd[qq * 4 + 3] <= 24 ? 0 : INF;
          for (yy = 0; yy < H2; yy++) for (xx = 0; xx < W2; xx++){
            qq = yy * W2 + xx; if (dist[qq] === 0) continue;
            var m1 = dist[qq];
            if (xx > 0) m1 = Math.min(m1, dist[qq - 1] + 1);
            if (yy > 0) m1 = Math.min(m1, dist[qq - W2] + 1);
            if (xx > 0 && yy > 0) m1 = Math.min(m1, dist[qq - W2 - 1] + 1.41);
            if (xx < W2 - 1 && yy > 0) m1 = Math.min(m1, dist[qq - W2 + 1] + 1.41);
            dist[qq] = m1;
          }
          for (yy = H2 - 1; yy >= 0; yy--) for (xx = W2 - 1; xx >= 0; xx--){
            qq = yy * W2 + xx; if (dist[qq] === 0) continue;
            var m2 = dist[qq];
            if (xx < W2 - 1) m2 = Math.min(m2, dist[qq + 1] + 1);
            if (yy < H2 - 1) m2 = Math.min(m2, dist[qq + W2] + 1);
            if (xx < W2 - 1 && yy < H2 - 1) m2 = Math.min(m2, dist[qq + W2 + 1] + 1.41);
            if (xx > 0 && yy < H2 - 1) m2 = Math.min(m2, dist[qq + W2 - 1] + 1.41);
            dist[qq] = m2;
          }
          for (qq = 0; qq < W2 * H2; qq++){
            var a2 = dd[qq * 4 + 3];
            if (a2 > 24 && dist[qq] >= 10) dd[qq * 4 + 3] = 255;
            else if (a2 > 18 && a2 < 255) dd[qq * 4 + 3] = Math.min(255, Math.round((a2 - 18) * 1.8) + 18);
          }
          /* Enclosed-pocket fill: tiny zero-alpha pockets fully surrounded by
             person (an armpit shadow the model zeroed) would otherwise print
             as blue holes inside the body. Fill ONLY small pockets whose own
             photo colour is unlike the corner background colour, a genuine
             see-through gap shows the wall's colour and is left alone. */
          var cR = 0, cG = 0, cB = 0, cN = 0, bx, by2;
          var corners = [[0, 0], [W2 - 12, 0], [0, H2 - 12], [W2 - 12, H2 - 12]];
          for (var ci = 0; ci < 4; ci++) for (by2 = 0; by2 < 12; by2++) for (bx = 0; bx < 12; bx++){
            var cp = ((corners[ci][1] + by2) * W2 + corners[ci][0] + bx) * 4;
            cR += dd[cp]; cG += dd[cp + 1]; cB += dd[cp + 2]; cN++;
          }
          cR /= cN; cG /= cN; cB /= cN;
          var seen = new Uint8Array(W2 * H2), stack = [];
          for (var s0 = 0; s0 < W2 * H2; s0++){
            if (seen[s0] || dd[s0 * 4 + 3] > 24) continue;
            var comp = [], touches = false, mR = 0, mG = 0, mB = 0;
            stack.length = 0; stack.push(s0); seen[s0] = 1;
            while (stack.length){
              var cur = stack.pop(); comp.push(cur);
              var cx2 = cur % W2, cy2 = (cur - cx2) / W2;
              if (cx2 === 0 || cy2 === 0 || cx2 === W2 - 1 || cy2 === H2 - 1) touches = true;
              mR += dd[cur * 4]; mG += dd[cur * 4 + 1]; mB += dd[cur * 4 + 2];
              if (cx2 > 0 && !seen[cur - 1] && dd[(cur - 1) * 4 + 3] <= 24){ seen[cur - 1] = 1; stack.push(cur - 1); }
              if (cx2 < W2 - 1 && !seen[cur + 1] && dd[(cur + 1) * 4 + 3] <= 24){ seen[cur + 1] = 1; stack.push(cur + 1); }
              if (cy2 > 0 && !seen[cur - W2] && dd[(cur - W2) * 4 + 3] <= 24){ seen[cur - W2] = 1; stack.push(cur - W2); }
              if (cy2 < H2 - 1 && !seen[cur + W2] && dd[(cur + W2) * 4 + 3] <= 24){ seen[cur + W2] = 1; stack.push(cur + W2); }
            }
            if (!touches && comp.length <= 1500){
              var n2 = comp.length;
              var dR = mR / n2 - cR, dG = mG / n2 - cG, dB = mB / n2 - cB;
              if (Math.sqrt(dR * dR + dG * dG + dB * dB) > 45)
                for (var fi = 0; fi < n2; fi++) dd[comp[fi] * 4 + 3] = 255;
            }
          }
          cctx2.putImageData(id, 0, 0);
          imglyCutout = cc; imglyCutoutKey = fileKey;
          resolve(cc);
        };
        cut.onerror = function(){ reject(new Error("cutout decode failed")); };
        cut.src = u;
      });
    });
  });
}
/* Solidify a cutout canvas's matte in place (shared post-processing for the
   BiRefNet path; the imgly path carries its own inline copy of the same
   algorithm, kept untouched because it is battle-tested): morphological
   closing seals thin zero-alpha channels along wires; a chamfer interior
   fill forces deep-interior pixels solid (kills the "blue ghost" over skin);
   a soft lift keeps hair edges natural; small enclosed pockets whose colour
   is unlike the corner background are filled. */
function solidifyCutout(cc){
  var W2 = cc.width, H2 = cc.height;
  var cctx2 = cc.getContext("2d");
  var id = cctx2.getImageData(0, 0, W2, H2), dd = id.data;
  var aIn = new Float32Array(W2 * H2), aTmp = new Float32Array(W2 * H2), aPass, pi, pj, pk;
  for (pi = 0; pi < W2 * H2; pi++) aIn[pi] = dd[pi * 4 + 3];
  for (pk = 0; pk < 2; pk++){
    for (pj = 0; pj < W2 * H2; pj++){
      var ax = pj % W2, ay = (pj - ax) / W2, mx = 0;
      for (var ddy = -1; ddy <= 1; ddy++) for (var ddx = -1; ddx <= 1; ddx++){
        var nx = ax + ddx, ny = ay + ddy;
        if (nx >= 0 && nx < W2 && ny >= 0 && ny < H2) mx = Math.max(mx, aIn[ny * W2 + nx]);
      }
      aTmp[pj] = mx;
    }
    aPass = aIn; aIn = aTmp; aTmp = aPass;
  }
  for (pk = 0; pk < 2; pk++){
    for (pj = 0; pj < W2 * H2; pj++){
      var ax2 = pj % W2, ay2 = (pj - ax2) / W2, mn2 = 255;
      for (var edy = -1; edy <= 1; edy++) for (var edx = -1; edx <= 1; edx++){
        var ex = ax2 + edx, ey = ay2 + edy;
        if (ex >= 0 && ex < W2 && ey >= 0 && ey < H2) mn2 = Math.min(mn2, aIn[ey * W2 + ex]);
      }
      aTmp[pj] = mn2;
    }
    aPass = aIn; aIn = aTmp; aTmp = aPass;
  }
  for (pi = 0; pi < W2 * H2; pi++) dd[pi * 4 + 3] = Math.round(aIn[pi]);
  var dist = new Float32Array(W2 * H2), INF = 1e6, xx, yy, qq;
  for (qq = 0; qq < W2 * H2; qq++) dist[qq] = dd[qq * 4 + 3] <= 24 ? 0 : INF;
  for (yy = 0; yy < H2; yy++) for (xx = 0; xx < W2; xx++){
    qq = yy * W2 + xx; if (dist[qq] === 0) continue;
    var m1 = dist[qq];
    if (xx > 0) m1 = Math.min(m1, dist[qq - 1] + 1);
    if (yy > 0) m1 = Math.min(m1, dist[qq - W2] + 1);
    if (xx > 0 && yy > 0) m1 = Math.min(m1, dist[qq - W2 - 1] + 1.41);
    if (xx < W2 - 1 && yy > 0) m1 = Math.min(m1, dist[qq - W2 + 1] + 1.41);
    dist[qq] = m1;
  }
  for (yy = H2 - 1; yy >= 0; yy--) for (xx = W2 - 1; xx >= 0; xx--){
    qq = yy * W2 + xx; if (dist[qq] === 0) continue;
    var m2 = dist[qq];
    if (xx < W2 - 1) m2 = Math.min(m2, dist[qq + 1] + 1);
    if (yy < H2 - 1) m2 = Math.min(m2, dist[qq + W2] + 1);
    if (xx < W2 - 1 && yy < H2 - 1) m2 = Math.min(m2, dist[qq + W2 + 1] + 1.41);
    if (xx > 0 && yy < H2 - 1) m2 = Math.min(m2, dist[qq + W2 - 1] + 1.41);
    dist[qq] = m2;
  }
  for (qq = 0; qq < W2 * H2; qq++){
    var a2 = dd[qq * 4 + 3];
    if (a2 > 24 && dist[qq] >= 10) dd[qq * 4 + 3] = 255;
    else if (a2 > 18 && a2 < 255) dd[qq * 4 + 3] = Math.min(255, Math.round((a2 - 18) * 1.8) + 18);
  }
  var cR = 0, cG = 0, cB = 0, cN = 0, bx, by2;
  var corners = [[0, 0], [W2 - 12, 0], [0, H2 - 12], [W2 - 12, H2 - 12]];
  for (var ci = 0; ci < 4; ci++) for (by2 = 0; by2 < 12; by2++) for (bx = 0; bx < 12; bx++){
    var cp = ((corners[ci][1] + by2) * W2 + corners[ci][0] + bx) * 4;
    cR += dd[cp]; cG += dd[cp + 1]; cB += dd[cp + 2]; cN++;
  }
  cR /= cN; cG /= cN; cB /= cN;
  var seen = new Uint8Array(W2 * H2), stack = [];
  for (var s0 = 0; s0 < W2 * H2; s0++){
    if (seen[s0] || dd[s0 * 4 + 3] > 24) continue;
    var comp = [], touches = false, mR = 0, mG = 0, mB = 0;
    stack.length = 0; stack.push(s0); seen[s0] = 1;
    while (stack.length){
      var cur = stack.pop(); comp.push(cur);
      var cx2 = cur % W2, cy2 = (cur - cx2) / W2;
      if (cx2 === 0 || cy2 === 0 || cx2 === W2 - 1 || cy2 === H2 - 1) touches = true;
      mR += dd[cur * 4]; mG += dd[cur * 4 + 1]; mB += dd[cur * 4 + 2];
      if (cx2 > 0 && !seen[cur - 1] && dd[(cur - 1) * 4 + 3] <= 24){ seen[cur - 1] = 1; stack.push(cur - 1); }
      if (cx2 < W2 - 1 && !seen[cur + 1] && dd[(cur + 1) * 4 + 3] <= 24){ seen[cur + 1] = 1; stack.push(cur + 1); }
      if (cy2 > 0 && !seen[cur - W2] && dd[(cur - W2) * 4 + 3] <= 24){ seen[cur - W2] = 1; stack.push(cur - W2); }
      if (cy2 < H2 - 1 && !seen[cur + W2] && dd[(cur + W2) * 4 + 3] <= 24){ seen[cur + W2] = 1; stack.push(cur + W2); }
    }
    if (!touches && comp.length <= 1500){
      var n2 = comp.length;
      var dR = mR / n2 - cR, dG = mG / n2 - cG, dB = mB / n2 - cB;
      if (Math.sqrt(dR * dR + dG * dG + dB * dB) > 45)
        for (var fi = 0; fi < n2; fi++) dd[comp[fi] * 4 + 3] = 255;
    }
  }
  cctx2.putImageData(id, 0, 0);
  return cc;
}

/* ============ 7b. BiRefNet engine (primary) ============ */
/* BiRefNet-lite (MIT) driven directly through ONNX Runtime Web, the engine
   hunt's winner (Mazeen's phone tests, 2026-11-09): on his selfie its hair
   edges are clean where the imgly ISNet matte left a pale remnant over the
   crown. The fp32 export is used: the fp16 exports declare a float32 input
   anyway, and on WebGPU the fp16 graph returns a degenerate all-negative
   mask on his phone's GPU, so execution order is WASM-first until/unless a
   WebGPU+fp32 run is proven on real hardware (engine-test page, B2-G).
   A mask sanity check (foreground coverage) guards every run: a degenerate
   mask falls through to the next path, then to the imgly fallback.
   The 512 model's one-time download is ~190 MB; the bytes are kept in
   Cache Storage (plain HTTP cache proved unreliable, his phone re-downloaded
   model files repeatedly during testing). Photo never leaves the device. */
var BIREF_MODEL_URL = "https://huggingface.co/studioludens/birefnet-lite-512/resolve/main/onnx/model.onnx";
var BIREF_CACHE_NAME = "paktoolkit-biref-v1";
var BIREF_EPS = ["wasm"]; /* flip to ["webgpu", "wasm"] only when B2-G proves WebGPU+fp32 on Mazeen's phone */
var birefOrtPromise = null, birefBytesPromise = null, birefWarmPromise = null;
var birefSessions = {}, birefCutout = null, birefCutoutKey = null;
function loadOrt(){
  if (!birefOrtPromise) birefOrtPromise = import("https://esm.sh/onnxruntime-web@1.21.0").then(function(ort){
    try { ort.env.wasm.wasmPaths = "https://cdn.jsdelivr.net/npm/onnxruntime-web@1.21.0/dist/"; } catch (e) {}
    return ort;
  });
  return birefOrtPromise;
}
function birefModelBytes(onProgress){
  if (birefBytesPromise) return birefBytesPromise;
  birefBytesPromise = (async function(){
    try {
      var cache = await caches.open(BIREF_CACHE_NAME);
      var hit = await cache.match(BIREF_MODEL_URL);
      if (hit){ if (onProgress) onProgress(1, 1); return new Uint8Array(await hit.arrayBuffer()); }
    } catch (e) { /* Cache Storage unavailable, plain fetch below */ }
    var res = await fetch(BIREF_MODEL_URL);
    if (!res.ok) throw new Error("model download failed (" + res.status + ")");
    var total = +res.headers.get("Content-Length") || 0, got = 0, chunks = [];
    if (res.body && res.body.getReader){
      var reader = res.body.getReader();
      for (;;){ var r = await reader.read(); if (r.done) break; chunks.push(r.value); got += r.value.length; if (onProgress && total) onProgress(got, total); }
    } else {
      var ab = await res.arrayBuffer(); chunks = [new Uint8Array(ab)]; got = chunks[0].length;
    }
    var buf = new Uint8Array(got), off = 0;
    for (var i = 0; i < chunks.length; i++){ buf.set(chunks[i], off); off += chunks[i].length; }
    try {
      var c2 = await caches.open(BIREF_CACHE_NAME);
      await c2.put(BIREF_MODEL_URL, new Response(buf.slice().buffer, { headers: { "Content-Type": "application/octet-stream" } }));
    } catch (e) { /* caching is best-effort */ }
    return buf;
  })();
  birefBytesPromise.catch(function(){ birefBytesPromise = null; });
  return birefBytesPromise;
}
function warmBiref(onProgress){
  if (birefWarmPromise) return birefWarmPromise;
  birefWarmPromise = birefModelBytes(onProgress).then(function(){ return true; });
  return birefWarmPromise;
}
var BR_MEAN = [0.485, 0.456, 0.406], BR_STD = [0.229, 0.224, 0.225];
function birefInput(img, size){
  var c = document.createElement("canvas"); c.width = size; c.height = size;
  var x = c.getContext("2d", { willReadFrequently: true });
  x.drawImage(img, 0, 0, size, size);
  var px = x.getImageData(0, 0, size, size).data, n = size * size;
  var data = new Float32Array(3 * n);
  for (var i = 0; i < n; i++) for (var ch = 0; ch < 3; ch++)
    data[ch * n + i] = (px[i * 4 + ch] / 255 - BR_MEAN[ch]) / BR_STD[ch];
  return data;
}
async function birefAlphaCanvas(img, statusEl){
  var ort = await loadOrt();
  var bytes = await birefModelBytes(function(got, total){
    if (statusEl && total > 1) statusEl.textContent = "Downloading the AI model: " + Math.round(100 * got / total) + "% (first time only, then it stays on your device)";
  });
  var size = 512, lastErr = null;
  for (var e = 0; e < BIREF_EPS.length; e++){
    var ep = BIREF_EPS[e];
    try {
      if (!birefSessions[ep]) birefSessions[ep] = await ort.InferenceSession.create(bytes, { executionProviders: [ep] });
      var session = birefSessions[ep];
      if (statusEl) statusEl.textContent = "Removing the background…";
      var feeds = {}; feeds[session.inputNames[0]] = new ort.Tensor("float32", birefInput(img, size), [1, 3, size, size]);
      var out = await session.run(feeds), t = out[session.outputNames[0]];
      var raw = t.data, n = size * size, mn = Infinity, mx = -Infinity, i2, v;
      for (i2 = 0; i2 < n; i2++){ v = raw[i2]; if (v < mn) mn = v; if (v > mx) mx = v; }
      var needSigmoid = mn < -0.01 || mx > 1.01, fg = 0;
      var alpha = document.createElement("canvas"); alpha.width = size; alpha.height = size;
      var actx = alpha.getContext("2d"), imgData = actx.createImageData(size, size);
      for (i2 = 0; i2 < n; i2++){
        v = raw[i2]; if (needSigmoid) v = 1 / (1 + Math.exp(-v));
        if (v > 0.5) fg++;
        var g = Math.max(0, Math.min(255, Math.round(v * 255)));
        imgData.data[i2 * 4] = 255; imgData.data[i2 * 4 + 1] = 255; imgData.data[i2 * 4 + 2] = 255; imgData.data[i2 * 4 + 3] = g;
      }
      var coverage = fg / n;
      if (coverage < 0.04 || coverage > 0.96) throw new Error("degenerate mask (fg " + Math.round(coverage * 100) + "%) on " + ep);
      actx.putImageData(imgData, 0, 0);
      return alpha;
    } catch (err) { lastErr = err; delete birefSessions[ep]; }
  }
  throw lastErr || new Error("BiRefNet failed");
}
function birefRemove(img, fileKey, statusEl){
  if (birefCutout && birefCutoutKey === fileKey) return Promise.resolve(birefCutout);
  return birefAlphaCanvas(img, statusEl).then(function(alpha){
    var iw = img.naturalWidth, ih = img.naturalHeight;
    var scale = Math.min(1, 1536 / Math.max(iw, ih));
    var cc = document.createElement("canvas");
    cc.width = Math.max(1, Math.round(iw * scale)); cc.height = Math.max(1, Math.round(ih * scale));
    var ctx = cc.getContext("2d");
    ctx.drawImage(img, 0, 0, cc.width, cc.height);
    ctx.globalCompositeOperation = "destination-in";
    ctx.drawImage(alpha, 0, 0, cc.width, cc.height);
    ctx.globalCompositeOperation = "source-over";
    solidifyCutout(cc);
    birefCutout = cc; birefCutoutKey = fileKey;
    return cc;
  });
}
/* Dispatcher: BiRefNet first, imgly medium as the automatic fallback. */
var smartCutout = null, smartCutoutKey = null;
function removeBgSmart(img, fileKey, statusEl){
  if (smartCutout && smartCutoutKey === fileKey) return Promise.resolve(smartCutout);
  return birefRemove(img, fileKey, statusEl).catch(function(){
    if (statusEl) statusEl.textContent = "Switching to the backup AI engine…";
    return imglyRemove(img, fileKey, statusEl);
  }).then(function(cc){ smartCutout = cc; smartCutoutKey = fileKey; return cc; });
}


/* Auto face crop: MediaPipe BlazeFace (lazy loaded, on-device) finds the
   face so the passport frame can put the head at the official size, 29 to
   34 mm of the 45 mm height. Any failure falls back to the centre crop. */
var faceDetectorPromise = null;
function loadFaceDetector(){
  if (!faceDetectorPromise){
    faceDetectorPromise = import("https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@0.10.14/vision_bundle.mjs").then(function(mp){
      return mp.FilesetResolver.forVisionTasks("https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@0.10.14/wasm").then(function(vision){
        return mp.FaceDetector.createFromOptions(vision, {
          baseOptions: { modelAssetPath: "https://storage.googleapis.com/mediapipe-models/face_detector/blaze_face_short_range/float16/1/blaze_face_short_range.tflite", delegate: "CPU" },
          runningMode: "IMAGE"
        });
      });
    }).catch(function(e){ faceDetectorPromise = null; throw e; });
  }
  return faceDetectorPromise;
}
function detectFace(img){
  return loadFaceDetector().then(function(fd){
    var scale = Math.min(1, 1024 / Math.max(img.naturalWidth, img.naturalHeight));
    var cv = document.createElement("canvas");
    cv.width = Math.round(img.naturalWidth * scale);
    cv.height = Math.round(img.naturalHeight * scale);
    cv.getContext("2d").drawImage(img, 0, 0, cv.width, cv.height);
    var res = fd.detect(cv), best = null;
    (res.detections || []).forEach(function(d){
      var b = d.boundingBox;
      if (!best || b.width * b.height > best.width * best.height) best = b;
    });
    if (!best) return null;
    return { x: best.originX / scale, y: best.originY / scale, w: best.width / scale, h: best.height / scale };
  }).catch(function(){ return null; });
}
function passportCrop(W, H, face, zoom){
  var ratio = 35 / 45, cropW, cropH, sx, sy;
  if (face){
    /* The detector box is about 55% of the full head height, so a crop
       1/0.375 times the box puts the head near 68% of the frame. */
    cropH = face.h / 0.375 / zoom; cropW = cropH * ratio;
    sx = face.x + face.w / 2 - cropW / 2;
    sy = face.y + face.h / 2 - cropH * 0.54;
  } else {
    cropW = W / zoom; cropH = cropW / ratio;
    if (cropH > H / zoom) { cropH = H / zoom; cropW = cropH * ratio; }
    sx = (W - cropW) / 2; sy = (H - cropH) / 3;
  }
  if (cropW > W) { cropW = W; cropH = cropW / ratio; }
  if (cropH > H) { cropH = H; cropW = cropH * ratio; }
  sx = Math.max(0, Math.min(sx, W - cropW));
  sy = Math.max(0, Math.min(sy, H - cropH));
  return { sx: sx, sy: sy, cropW: cropW, cropH: cropH };
}

var PASSPORT_BLUE = "#4f9fe0";
var passportCanvas = null;
function initPassport(){
  if (!$("p-go")) return;
  /* Intent preload: warm the AI as soon as a photo is chosen or a removal
     background is selected; the slim line shows progress, page stays usable. */
  var preEl = $("p-preload");
  function warm(){
    if (!preEl || smartCutout) return;
    var hasFile = $("p-file") && $("p-file").files && $("p-file").files.length > 0;
    var wantsBg = !$("p-bg") || $("p-bg").value !== "keep";
    if (!hasFile && !wantsBg) return;
    preEl.style.display = "";
    if (!birefWarmPromise) preEl.textContent = "The AI is getting ready, the model is downloading in the background; set your photo and zoom meanwhile…";
    warmBiref(function(got, total){
      if (total > 1 && !smartCutout) preEl.textContent = "The AI is getting ready, model download: " + Math.round(100 * got / total) + "% (first time only)";
    });
    birefWarmPromise.then(function(){ if (!smartCutout) preEl.textContent = "AI is ready ✓, your photo will now process right away."; });
  }
  if ($("p-file")) $("p-file").addEventListener("change", warm);
  if ($("p-bg")) $("p-bg").addEventListener("change", warm);
  if ($("p-file")) $("p-file").addEventListener("change", function(){ loadFaceDetector().catch(function(){}); });
  $("p-go").addEventListener("click", async function(){
    var f = $("p-file").files[0], status = $("p-status"), out = $("p-result");
    out.textContent = ""; status.textContent = "";
    if (!f) { status.textContent = "Please choose a photo first."; return; }
    status.textContent = "Photo: " + f.name;
    try {
      var img = await fileToImage(f), zoom = parseFloat($("p-zoom").value) || 1;
      status.textContent = "Finding your face for the passport crop…";
      var face = await detectFace(img);
      var crop = passportCrop(img.naturalWidth, img.naturalHeight, face, zoom);
      var sx = crop.sx, sy = crop.sy, cropW = crop.cropW, cropH = crop.cropH;
      var cv = document.createElement("canvas"); cv.width = 413; cv.height = 531;
      var ctx = cv.getContext("2d"); ctx.fillStyle = "#fff"; ctx.fillRect(0, 0, 413, 531);
      var bgMode = $("p-bg") ? $("p-bg").value : "keep", failMsg = "";
      if (bgMode === "keep"){
        ctx.drawImage(img, sx, sy, cropW, cropH, 0, 0, 413, 531);
      } else {
        status.textContent = "Removing the background with AI, the first time, the model downloads once (about 190 MB, Wi-Fi recommended), then every photo is instant…";
        try {
          var cutout = await removeBgSmart(img, f.name + ":" + f.size + ":" + f.lastModified, status);
          var cs = cutout.width / img.naturalWidth;
          ctx.fillStyle = bgMode === "blue" ? PASSPORT_BLUE : "#ffffff";
          ctx.fillRect(0, 0, 413, 531);
          ctx.drawImage(cutout, sx * cs, sy * cs, cropW * cs, cropH * cs, 0, 0, 413, 531);
          status.textContent = "";
        } catch(e){
          ctx.drawImage(img, sx, sy, cropW, cropH, 0, 0, 413, 531);
          failMsg = "Background removal could not run (it needs internet once, for the model download). Here is the photo with its original background:";
        }
      }
      passportCanvas = cv;
      cv.className = "preview"; out.appendChild(cv);
      var b = await canvasBlob(cv, "image/jpeg", 0.95);
      out.appendChild(el("p", "Passport size: 35 × 45 mm (413 × 531 px at 300 DPI)" + (face ? ", your face was found and framed automatically at the official head size" : ", no face was detected so a centre crop was used, adjust the zoom if the framing looks off") + (bgMode !== "keep" && !failMsg ? ", background replaced by the AI matting model: clean hair edges, works on busy backgrounds too." : ".")));
      out.appendChild(download(URL.createObjectURL(b), "passport-photo.jpg"));
      status.textContent = failMsg; /* keep a removal-failure note visible instead of wiping it */
    } catch(e){ status.textContent = "That file could not be read as an image."; }
  });
  if ($("p-sheet")) $("p-sheet").addEventListener("click", async function(){
    var status = $("p-status"), out = $("p-result");
    if (!passportCanvas){ status.textContent = "Make the passport photo first, then the print sheet."; return; }
    var sheet = document.createElement("canvas"); sheet.width = 1200; sheet.height = 1800;
    var sctx = sheet.getContext("2d"); sctx.fillStyle = "#fff"; sctx.fillRect(0, 0, 1200, 1800);
    var xs = [172, 615], ys = [354, 915];
    for (var r = 0; r < 2; r++) for (var c = 0; c < 2; c++) sctx.drawImage(passportCanvas, xs[c], ys[r]);
    var b = await canvasBlob(sheet, "image/jpeg", 0.95);
    out.appendChild(download(URL.createObjectURL(b), "passport-photo-sheet-4x6.jpg"));
  });
}

/* ============ 8. Image Converter ============ */
function initConvert(){
  if (!$("v-go")) return;
  if ($("v-file")) $("v-file").addEventListener("change", function(){
    var f0 = this.files[0];
    if (f0) $("v-status").textContent = "Image: " + f0.name + " (" + fmtN(f0.size / 1024, 1) + " KB)";
  });
  $("v-go").addEventListener("click", async function(){
    var f = $("v-file").files[0], status = $("v-status"), out = $("v-result");
    out.textContent = ""; status.textContent = "";
    if (!f) { status.textContent = "Please choose an image first."; return; }
    status.textContent = "Image: " + f.name + " (" + fmtN(f.size / 1024, 1) + " KB)";
    try {
      var img = await fileToImage(f), type = $("v-format").value;
      var cv = document.createElement("canvas"); cv.width = img.naturalWidth; cv.height = img.naturalHeight;
      var ctx = cv.getContext("2d");
      if (type !== "image/png") { ctx.fillStyle = "#fff"; ctx.fillRect(0, 0, cv.width, cv.height); }
      ctx.drawImage(img, 0, 0);
      var ext = type === "image/png" ? "png" : (type === "image/webp" ? "webp" : "jpg");
      var b = await canvasBlob(cv, type, 0.92);
      out.className = "result show";
      out.appendChild(el("p", "Original size: " + fmtN(f.size / 1024, 1) + " KB  →  Converted size: " + fmtN(b.size / 1024, 1) + " KB"));
      var pv = document.createElement("img"); pv.className = "preview"; pv.alt = "Converted image preview";
      pv.src = URL.createObjectURL(b); out.appendChild(pv);
      out.appendChild(download(URL.createObjectURL(b), "converted." + ext));
    } catch(e){ status.textContent = "That file could not be read as an image."; }
  });
}

/* ============ 9. Merge PDF ============ */
function initMerge(){
  if (!$("mp-go")) return;
  $("mp-go").addEventListener("click", async function(){
    var files = $("mp-files").files, status = $("mp-status"), out = $("mp-result");
    out.textContent = ""; status.textContent = "";
    if (files.length < 2) { status.textContent = "Please choose at least two PDF files to merge."; return; }
    var list = el("p"); list.textContent = "Files: " + Array.prototype.map.call(files, function(f){ return f.name; }).join(", ");
    out.appendChild(list);
    status.textContent = "Loading the PDF library…";
    try {
      var PDFLib = await loadPdfLib();
      var merged = await PDFLib.PDFDocument.create();
      for (var i = 0; i < files.length; i++){
        var doc = await PDFLib.PDFDocument.load(await files[i].arrayBuffer());
        var pages = await merged.copyPages(doc, doc.getPageIndices());
        pages.forEach(function(p){ merged.addPage(p); });
      }
      var bytes = await merged.save();
      status.textContent = "Merged " + files.length + " files.";
      out.appendChild(download(URL.createObjectURL(new Blob([bytes], {type: "application/pdf"})), "merged.pdf"));
    } catch(e){ status.textContent = "Sorry, the PDF library or a file failed to load. Check your connection and that every file is a valid PDF, then try again."; status.className = "err"; }
  });
}

/* ============ 10. Split PDF ============ */
function parsePageRange(text, total){
  var pages = new Set();
  text.split(",").forEach(function(part){
    part = part.trim(); if (!part) return;
    if (part.indexOf("-") >= 0){ var ab = part.split("-"), a = parseInt(ab[0], 10), b = parseInt(ab[1], 10);
      for (var p = a; p <= b; p++) if (p >= 1 && p <= total) pages.add(p - 1);
    } else { var n = parseInt(part, 10); if (n >= 1 && n <= total) pages.add(n - 1); }
  });
  return Array.from(pages).sort(function(x, y){ return x - y; });
}
function initSplit(){
  if (!$("sp-go")) return;
  $("sp-go").addEventListener("click", async function(){
    var f = $("sp-file").files[0], status = $("sp-status"), out = $("sp-result");
    out.textContent = ""; status.textContent = "";
    if (!f) { status.textContent = "Please choose a PDF file first."; return; }
    status.textContent = "File: " + f.name + ", loading the PDF library…";
    try {
      var PDFLib = await loadPdfLib();
      var doc = await PDFLib.PDFDocument.load(await f.arrayBuffer());
      var idx = parsePageRange($("sp-range").value, doc.getPageCount());
      if (!idx.length) { status.textContent = "No valid pages in that range. The PDF has " + doc.getPageCount() + " pages."; return; }
      var nd = await PDFLib.PDFDocument.create();
      var pages = await nd.copyPages(doc, idx);
      pages.forEach(function(p){ nd.addPage(p); });
      var bytes = await nd.save();
      status.textContent = "Extracted " + idx.length + " page(s).";
      out.appendChild(download(URL.createObjectURL(new Blob([bytes], {type: "application/pdf"})), "extracted-pages.pdf"));
    } catch(e){ status.textContent = "Sorry, the PDF library or file failed to load. Check your connection and that the file is a valid PDF."; status.className = "err"; }
  });
}

/* ============ 11. JPG ↔ PDF ============ */
function initJpgPdf(){
  if (!$("j-go")) return;
  $("j-go").addEventListener("click", async function(){
    var files = $("j-files").files, status = $("j-status"), out = $("j-result");
    out.textContent = ""; status.textContent = "";
    if (!files.length) { status.textContent = "Please choose one or more images."; return; }
    status.textContent = "Images: " + Array.prototype.map.call(files, function(f){ return f.name; }).join(", ") + ", loading the PDF library…";
    try {
      var PDFLib = await loadPdfLib();
      var doc = await PDFLib.PDFDocument.create();
      for (var i = 0; i < files.length; i++){
        var buf = await files[i].arrayBuffer();
        var emb = files[i].type === "image/png" ? await doc.embedPng(buf) : await doc.embedJpg(buf);
        var page = doc.addPage([emb.width, emb.height]);
        page.drawImage(emb, {x: 0, y: 0, width: emb.width, height: emb.height});
      }
      var bytes = await doc.save();
      status.textContent = "Created a PDF with " + files.length + " page(s).";
      out.appendChild(download(URL.createObjectURL(new Blob([bytes], {type: "application/pdf"})), "images-to-pdf.pdf"));
    } catch(e){ status.textContent = "Sorry, the PDF library or an image failed to load. JPG and PNG images work best."; status.className = "err"; }
  });
  $("pj-go").addEventListener("click", async function(){
    var f = $("pj-file").files[0], status = $("pj-status"), out = $("pj-result");
    out.textContent = ""; status.textContent = "";
    if (!f) { status.textContent = "Please choose a PDF file first."; return; }
    status.textContent = "File: " + f.name + ", loading the PDF reader…";
    try {
      await loadScript(PDFJS_URL, SRI.pdfJs);
      window.pdfjsLib.GlobalWorkerOptions.workerSrc = PDFJS_WORKER;
      var pdf = await window.pdfjsLib.getDocument({ data: await f.arrayBuffer() }).promise;
      status.textContent = "Rendering " + pdf.numPages + " page(s) to JPG…";
      for (var pno = 1; pno <= pdf.numPages; pno++){
        var page = await pdf.getPage(pno), vp = page.getViewport({ scale: 2 });
        var cv = document.createElement("canvas"); cv.width = vp.width; cv.height = vp.height;
        await page.render({ canvasContext: cv.getContext("2d"), viewport: vp }).promise;
        var b = await canvasBlob(cv, "image/jpeg", 0.92);
        out.appendChild(download(URL.createObjectURL(b), "page-" + pno + ".jpg"));
      }
    } catch(e){ status.textContent = "Sorry, the PDF reader failed to load, or the file is not a valid PDF. Check your connection and try again."; status.className = "err"; }
  });
}



/* ============ Petrol Prices (data file updated daily; page reads it live) ============ */
var PETROL_SEED = { effective: "2026-12-03", updated: "2026-12-03", source: "OGRA",
  prices: { petrol: 312.00, hsd: 340.00, sko: 257.67, ldo: 207.27 },
  prev: { petrol: 310.00, hsd: 340.00, sko: null, ldo: null },
  history: [ { date: "2026-12-03", petrol: 312.00, hsd: 340.00, sko: 257.67, ldo: 207.27 } ] };
var PETROL_MONTHS = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];
function petrolDate(iso){
  var p = (iso || "").split("-");
  if (p.length !== 3) return iso || "";
  return (+p[2]) + " " + PETROL_MONTHS[(+p[1]) - 1] + " " + p[0];
}
function petrolRs(n){ return "Rs " + (+n).toFixed(2); }
function fetchPetrol(){
  function ok(r){ if (!r.ok) throw new Error("bad"); return r.json(); }
  return fetch("https://raw.githubusercontent.com/sufii429/paktoolkit/main/petrol.json", { cache: "no-store" })
    .then(ok)
    .catch(function(){ return fetch("/assets/petrol.json", { cache: "no-store" }).then(ok); })
    .catch(function(){ return PETROL_SEED; });
}
function initPetrolStrip(){
  var strip = $("petrol-strip");
  if (!strip) return;
  fetchPetrol().then(function(d){
    strip.textContent = "Petrol " + petrolRs(d.prices.petrol) + " · Diesel (HSD) " + petrolRs(d.prices.hsd) +
      " · Updated " + petrolDate(d.effective) + " · See all fuel prices";
  });
}
function initPetrol(){
  if (!$("fp-cards")) return;
  var data = PETROL_SEED;
  function diffHtml(key){
    var prev = data.prev ? data.prev[key] : null, cur = data.prices[key];
    if (prev === null || prev === undefined) return '<div class="fp-diff"></div>';
    var diff = Math.round((cur - prev) * 100) / 100;
    if (diff === 0) return '<div class="fp-diff">No change</div>';
    if (diff > 0) return '<div class="fp-diff fp-up">+ ' + petrolRs(diff) + '</div>';
    return '<div class="fp-diff fp-down">- ' + petrolRs(-diff) + '</div>';
  }
  function render(){
    var names = [["petrol", "Petrol"], ["hsd", "Diesel (HSD)"], ["sko", "Kerosene (SKO)"], ["ldo", "Light Diesel (LDO)"]];
    var skoLdoDate = data.skoLdoEffective || data.effective;
    var partial = skoLdoDate !== data.effective;
    $("fp-cards").innerHTML = names.map(function(n){
      var diff = (partial && (n[0] === "sko" || n[0] === "ldo"))
        ? '<div class="fp-diff">Last confirmed ' + petrolDate(skoLdoDate) + '</div>'
        : diffHtml(n[0]);
      return '<div class="fp-card"><div class="fp-name">' + n[1] + '</div><div class="fp-price">' +
        petrolRs(data.prices[n[0]]) + '</div>' + diff + '</div>';
    }).join("");
    $("fp-meta").textContent = partial
      ? "Petrol and Diesel effective " + petrolDate(data.effective) +
        " · Kerosene and Light Diesel last confirmed " + petrolDate(skoLdoDate) +
        " · Source: OGRA (Oil and Gas Regulatory Authority) · Prices per litre"
      : "Effective " + petrolDate(data.effective) +
        " · Source: OGRA (Oil and Gas Regulatory Authority) · Prices per litre";
    var rows = (data.history || []).map(function(h){
      return "<tr><td>" + petrolDate(h.date) + (h.partial ? " *" : "") + "</td><td>" + (+h.petrol).toFixed(2) + "</td><td>" +
        (+h.hsd).toFixed(2) + "</td><td>" + (+h.sko).toFixed(2) + "</td><td>" + (+h.ldo).toFixed(2) + "</td></tr>";
    }).join("");
    var note = (data.history || []).some(function(h){ return h.partial; })
      ? '<p class="small">* Petrol and Diesel updated on this date. Kerosene and Light Diesel are the last confirmed rates from an earlier date.</p>' : "";
    $("fp-history").innerHTML = '<table class="reqtable"><tr><th>Date</th><th>Petrol</th><th>HSD</th><th>SKO</th><th>LDO</th></tr>' + rows + "</table>" + note;
  }
  render();
  fetchPetrol().then(function(d){ data = d; render(); });
  $("fp-go").addEventListener("click", function(){
    var litres = parseFloat($("fp-litres").value) || 0, price = data.prices[$("fp-type").value];
    var out = $("fp-cost"); out.className = "result show";
    out.textContent = litres + " litres at " + petrolRs(price) + " per litre = Rs " +
      (litres * price).toLocaleString("en-PK", { maximumFractionDigits: 2 });
  });
  $("fp-mgo").addEventListener("click", function(){
    var km = parseFloat($("fp-km").value) || 0, avg = parseFloat($("fp-avg").value) || 0,
        days = parseFloat($("fp-days").value) || 0, price = data.prices[$("fp-type").value];
    var out = $("fp-month"); out.className = "result show";
    if (!avg) { out.textContent = "Please enter your vehicle's average (km per litre)."; return; }
    var litres = km * days / avg;
    out.textContent = "About " + litres.toFixed(1) + " litres a month, costing about Rs " +
      (litres * price).toLocaleString("en-PK", { maximumFractionDigits: 0 }) + " at today's price.";
  });
}

/* ============ 11B. PDF Editor (text PDFs; OCR for scans comes later) ============ */
function peMapFont(fontName){
  var n = (fontName || "").toLowerCase(), fam = "helv";
  if (n.indexOf("times") >= 0 || n.indexOf("serif") >= 0 || n.indexOf("georgia") >= 0 ||
      n.indexOf("garamond") >= 0 || n.indexOf("roman") >= 0) fam = "times";
  else if (n.indexOf("courier") >= 0 || n.indexOf("mono") >= 0) fam = "courier";
  return { fam: fam, bold: n.indexOf("bold") >= 0, italic: n.indexOf("italic") >= 0 || n.indexOf("oblique") >= 0 };
}
function peHexToRgb01(hex){
  var h = (hex || "#000000").replace("#", "");
  if (h.length === 3) h = h[0] + h[0] + h[1] + h[1] + h[2] + h[2];
  var v = parseInt(h, 16);
  return [((v >> 16) & 255) / 255, ((v >> 8) & 255) / 255, (v & 255) / 255];
}
function peRgbToHex(r, g, b){
  function p(x){ var t = Math.max(0, Math.min(255, Math.round(x))).toString(16); return t.length < 2 ? "0" + t : t; }
  return "#" + p(r) + p(g) + p(b);
}
/* Sample the rendered page around a text line: the most common colour in the
   box is the background; the average of the pixels far from it is the ink. */
function peSampleColours(ctx, vp, rec, scale, dpr){
  try {
    var x0 = Math.max(0, Math.floor(rec.x * scale * dpr));
    var w = Math.max(2, Math.floor((rec.width || rec.size * 4) * scale * dpr));
    var baseY = (vp.height - rec.y * scale) * dpr;
    var y0 = Math.max(0, Math.floor(baseY - rec.size * 1.05 * scale * dpr));
    var h = Math.max(2, Math.floor(rec.size * 1.35 * scale * dpr));
    if (x0 + w > ctx.canvas.width) w = ctx.canvas.width - x0;
    if (y0 + h > ctx.canvas.height) h = ctx.canvas.height - y0;
    if (w < 1 || h < 1) return;
    var data = ctx.getImageData(x0, y0, w, h).data, buckets = {}, i, r, g, b, key;
    for (i = 0; i < data.length; i += 16) {
      r = data[i]; g = data[i + 1]; b = data[i + 2];
      key = (r >> 5) + "," + (g >> 5) + "," + (b >> 5);
      if (!buckets[key]) buckets[key] = { n: 0, r: 0, g: 0, b: 0 };
      buckets[key].n++; buckets[key].r += r; buckets[key].g += g; buckets[key].b += b;
    }
    var bg = null;
    for (key in buckets) if (!bg || buckets[key].n > bg.n) bg = buckets[key];
    if (!bg) return;
    var bgr = bg.r / bg.n, bgg = bg.g / bg.n, bgb = bg.b / bg.n;
    rec.bg = peRgbToHex(bgr, bgg, bgb);
    var fgPx = [];
    for (i = 0; i < data.length; i += 4) {
      r = data[i]; g = data[i + 1]; b = data[i + 2];
      var d = Math.abs(r - bgr) + Math.abs(g - bgg) + Math.abs(b - bgb);
      if (d > 90) fgPx.push([d, r, g, b]);
    }
    if (fgPx.length) {
      fgPx.sort(function(a, b2){ return b2[0] - a[0]; });
      var take = Math.max(1, Math.floor(fgPx.length * 0.3)), fr = 0, fg2 = 0, fb = 0;
      for (i = 0; i < take; i++) { fr += fgPx[i][1]; fg2 += fgPx[i][2]; fb += fgPx[i][3]; }
      rec.color = peRgbToHex(fr / take, fg2 / take, fb / take);
    }
  } catch (e) { /* sampling is best-effort; defaults apply */ }
}

function initPdfEditor(){
  if (!$("pe-file")) return;
  var state = { bytes: null, name: "", pdf: null, pageNo: 1, items: {}, edits: {}, adds: {}, vp: null, scale: 1, adding: false };
  window.__peState = state;

  function status(msg, isErr){
    var st = $("pe-status"); st.textContent = msg || ""; st.className = isErr ? "err" : "";
  }
  function famCss(fam){ return fam === "times" ? "Georgia, 'Times New Roman', serif" : fam === "courier" ? "'Courier New', monospace" : "Helvetica, Arial, sans-serif"; }

  async function showPage(pno){
    state.pageNo = pno;
    $("pe-pageno").textContent = "Page " + pno + " of " + state.pdf.numPages;
    $("pe-prev").disabled = pno <= 1;
    $("pe-next").disabled = pno >= state.pdf.numPages;
    var page = await state.pdf.getPage(pno);
    var base = page.getViewport({ scale: 1 });
    var wrapW = Math.min(($("pe-wrap").parentElement.clientWidth || 860), 920);
    var scale = wrapW / base.width, vp = page.getViewport({ scale: scale });
    state.vp = vp; state.scale = scale;
    var cv = $("pe-canvas"), dpr = window.devicePixelRatio || 1;
    cv.width = Math.floor(vp.width * dpr); cv.height = Math.floor(vp.height * dpr);
    cv.style.width = vp.width + "px"; cv.style.height = vp.height + "px";
    var ctx = cv.getContext("2d");
    await page.render({ canvasContext: ctx, viewport: vp, transform: dpr !== 1 ? [dpr, 0, 0, dpr, 0, 0] : undefined }).promise;
    if (!state.items[pno]) {
      var tc = await page.getTextContent(), items = [];
      tc.items.forEach(function(it){
        if (!it.str || !it.str.trim()) { items.push(null); return; }
        var rec = { str: it.str, x: it.transform[4], y: it.transform[5],
                    size: Math.hypot(it.transform[2], it.transform[3]),
                    width: it.width || 0, fontName: it.fontName || "", color: "#000000", bg: "#ffffff" };
        peSampleColours(ctx, vp, rec, scale, dpr);
        items.push(rec);
      });
      state.items[pno] = items;
    }
    buildOverlay(pno);
  }

  function startEdit(span, get, set){
    if (span.dataset.editing) return;
    span.dataset.editing = "1";
    span.contentEditable = "true";
    span.classList.add("pe-editing");
    var before = get();
    span.focus();
    try { var r = document.createRange(); r.selectNodeContents(span); var sel = window.getSelection(); sel.removeAllRanges(); sel.addRange(r); } catch (e) {}
    function commit(restore){
      delete span.dataset.editing;
      span.contentEditable = "false";
      span.classList.remove("pe-editing");
      set(restore ? before : span.textContent);
    }
    span.onblur = function(){ commit(false); };
    span.onkeydown = function(e){
      if (e.key === "Enter") { e.preventDefault(); span.blur(); }
      else if (e.key === "Escape") { span.textContent = before; span.blur(); }
      e.stopPropagation();
    };
  }

  function buildOverlay(pno){
    var ov = $("pe-overlay"), vp = state.vp, scale = state.scale;
    ov.textContent = "";
    var items = state.items[pno] || [], any = false;
    items.forEach(function(rec, idx){
      if (!rec) return;
      any = true;
      var key = pno + ":" + idx;
      var span = el("span");
      span.className = "pe-item";
      span.textContent = (key in state.edits) ? state.edits[key] : rec.str;
      if (key in state.edits) span.classList.add("pe-edited");
      var fs = rec.size * scale;
      span.style.left = (rec.x * scale) + "px";
      span.style.top = (vp.height - rec.y * scale - fs * 1.04) + "px";
      span.style.fontSize = fs + "px";
      span.style.lineHeight = fs + "px";
      span.style.minWidth = Math.max(10, (rec.width || 0) * scale) + "px";
      span.style.fontFamily = famCss(peMapFont(rec.fontName).fam);
      span.title = "Click to edit this text";
      span.addEventListener("mousedown", function(e){ if (state.adding) return; e.preventDefault(); });
      span.addEventListener("click", function(e){
        if (state.adding) return;
        e.stopPropagation();
        span.style.color = rec.color; span.style.background = rec.bg;
        startEdit(span,
          function(){ return (key in state.edits) ? state.edits[key] : rec.str; },
          function(v){
            span.style.color = ""; span.style.background = "";
            if (v !== rec.str) { state.edits[key] = v; span.classList.add("pe-edited"); }
            else { delete state.edits[key]; span.classList.remove("pe-edited"); }
            span.textContent = v;
            updateExportNote();
          });
      });
      ov.appendChild(span);
    });
    (state.adds[pno] || []).forEach(function(rec){ ov.appendChild(addSpan(pno, rec)); });
    $("pe-note").textContent = any ? "" :
      "This page has no selectable text, it looks like a scanned image. OCR editing for scanned pages is not available in this tool yet.";
    updateExportNote();
  }

  function addSpan(pno, rec){
    var vp = state.vp, scale = state.scale;
    var span = el("span");
    span.className = "pe-item pe-added";
    span.textContent = rec.str;
    var fs = rec.size * scale;
    span.style.left = (rec.x * scale) + "px";
    span.style.top = (vp.height - rec.y * scale - fs * 1.04) + "px";
    span.style.fontSize = fs + "px";
    span.style.lineHeight = fs + "px";
    span.style.fontFamily = famCss(rec.fam);
    span.style.fontWeight = rec.bold ? "700" : "400";
    span.style.color = rec.color;
    span.title = "Your added text, click to edit, clear it to remove";
    span.addEventListener("mousedown", function(e){ if (state.adding) return; e.preventDefault(); });
    span.addEventListener("click", function(e){
      if (state.adding) return;
      e.stopPropagation();
      startEdit(span,
        function(){ return rec.str; },
        function(v){
          rec.str = v; span.textContent = v;
          if (!v) { var arr = state.adds[pno]; arr.splice(arr.indexOf(rec), 1); span.remove(); }
          updateExportNote();
        });
    });
    return span;
  }

  function updateExportNote(){
    var n = Object.keys(state.edits).length, m = 0, p;
    for (p in state.adds) m += state.adds[p].length;
    $("pe-export").textContent = (n + m) > 0 ?
      "Download edited PDF (" + (n + m) + " change" + ((n + m) > 1 ? "s" : "") + ")" : "Download edited PDF";
  }

  $("pe-overlay").addEventListener("click", function(e){
    if (!state.adding || e.target !== $("pe-overlay")) return;
    var rect = $("pe-overlay").getBoundingClientRect();
    var pt = state.vp.convertToPdfPoint(e.clientX - rect.left, e.clientY - rect.top);
    var rec = { x: pt[0], y: pt[1], size: Math.max(6, parseFloat($("pe-size").value) || 14),
                fam: $("pe-font").value, bold: $("pe-bold").checked, color: $("pe-color").value, str: "" };
    if (!state.adds[state.pageNo]) state.adds[state.pageNo] = [];
    state.adds[state.pageNo].push(rec);
    var span = addSpan(state.pageNo, rec);
    $("pe-overlay").appendChild(span);
    setAdding(false);
    span.style.color = rec.color;
    startEdit(span,
      function(){ return ""; },
      function(v){
        rec.str = v; span.textContent = v;
        if (!v) { var arr = state.adds[state.pageNo]; arr.splice(arr.indexOf(rec), 1); span.remove(); }
        updateExportNote();
      });
  });

  function setAdding(on){
    state.adding = on;
    $("pe-add").classList.toggle("pe-add-on", on);
    $("pe-overlay").style.cursor = on ? "crosshair" : "";
    if (on) status("Click anywhere on the page to place your new text.");
  }
  $("pe-add").addEventListener("click", function(){ setAdding(!state.adding); });

  $("pe-prev").addEventListener("click", function(){ if (state.pageNo > 1) showPage(state.pageNo - 1); });
  $("pe-next").addEventListener("click", function(){ if (state.pageNo < state.pdf.numPages) showPage(state.pageNo + 1); });

  $("pe-file").addEventListener("change", async function(){
    var f = this.files[0];
    if (!f) return;
    status("Loading " + f.name + " …");
    try {
      await loadPdfJs();
      state.bytes = await f.arrayBuffer();
      state.name = f.name.replace(/\.pdf$/i, "");
      state.pdf = await window.pdfjsLib.getDocument({ data: state.bytes.slice(0) }).promise;
      state.items = {}; state.edits = {}; state.adds = {};
      $("pe-bar").hidden = false; $("pe-wrap").hidden = false; $("pe-export").hidden = false;
      $("pe-result").textContent = "";
      await showPage(1);
      status("Click any line of text to edit it, or use + Add text. When you are done, press Download edited PDF.");
    } catch (e) {
      status("Sorry, that file could not be opened as a PDF. If it is password-protected, remove the password first and try again.", true);
    }
  });

  async function peExport(){
    status("Preparing your edited PDF…");
    try {
      var PDFLib = await loadPdfLib();
      var doc = await PDFLib.PDFDocument.load(state.bytes.slice(0));
      var cache = {};
      async function fontFor(fam, bold, italic){
        var key = fam + (bold ? "b" : "") + (italic ? "i" : "");
        if (!cache[key]) {
          var names = { helv: ["Helvetica", "HelveticaBold", "HelveticaOblique", "HelveticaBoldOblique"],
                        times: ["TimesRoman", "TimesRomanBold", "TimesRomanItalic", "TimesRomanBoldItalic"],
                        courier: ["Courier", "CourierBold", "CourierOblique", "CourierBoldOblique"] };
          cache[key] = await doc.embedFont(PDFLib.StandardFonts[names[fam][(bold ? 1 : 0) + (italic ? 2 : 0)]]);
        }
        return cache[key];
      }
      function rgb(hex){ var c = peHexToRgb01(hex); return PDFLib.rgb(c[0], c[1], c[2]); }
      var key, parts, pno, idx, rec, pg, font, w, p, i;
      for (key in state.edits) {
        parts = key.split(":"); pno = +parts[0]; idx = +parts[1];
        rec = (state.items[pno] || [])[idx];
        if (!rec) continue;
        pg = doc.getPage(pno - 1);
        var mf = peMapFont(rec.fontName);
        font = await fontFor(mf.fam, mf.bold, mf.italic);
        w = rec.width;
        if (!w || w < 1) w = font.widthOfTextAtSize(rec.str, rec.size);
        pg.drawRectangle({ x: rec.x - 1.5, y: rec.y - rec.size * 0.30, width: w + 3, height: rec.size * 1.34, color: rgb(rec.bg || "#ffffff") });
        if (state.edits[key]) pg.drawText(state.edits[key], { x: rec.x, y: rec.y, size: rec.size, font: font, color: rgb(rec.color || "#000000") });
      }
      for (p in state.adds) {
        pg = doc.getPage(+p - 1);
        for (i = 0; i < state.adds[p].length; i++) {
          rec = state.adds[p][i];
          if (!rec.str) continue;
          font = await fontFor(rec.fam, rec.bold, false);
          pg.drawText(rec.str, { x: rec.x, y: rec.y, size: rec.size, font: font, color: rgb(rec.color) });
        }
      }
      var outBytes = await doc.save();
      var blob = new Blob([outBytes], { type: "application/pdf" });
      var out = $("pe-result"); out.textContent = "";
      out.appendChild(download(URL.createObjectURL(blob), (state.name || "document") + "-edited.pdf"));
      status("Done, your edited PDF is ready below. Your original file was not changed.");
    } catch (e) {
      status("Sorry, the edited PDF could not be written. Try a smaller file, or check that the original opens normally.", true);
    }
  }
  window.__peExport = peExport;
  $("pe-export").addEventListener("click", peExport);
}

/* ============ 12. Age & Date Difference ============ */
function dateDiffYMD(from, to){
  var y = to.getFullYear() - from.getFullYear(), m = to.getMonth() - from.getMonth(), d = to.getDate() - from.getDate();
  if (d < 0) { m -= 1; d += new Date(to.getFullYear(), to.getMonth(), 0).getDate(); }
  if (m < 0) { y -= 1; m += 12; }
  var days = Math.round((to - from) / 86400000);
  return { years: y, months: m, days: d, totalDays: days };
}
function initAge(){
  if (!$("age-go")) return;
  var today = new Date(); var iso = today.toISOString().slice(0, 10);
  if ($("age-at") && !$("age-at").value) $("age-at").value = iso;
  if ($("d2") && !$("d2").value) $("d2").value = iso;
  $("age-go").addEventListener("click", function(){
    var dob = new Date($("dob").value + "T00:00:00"), at = new Date($("age-at").value + "T00:00:00");
    var out = $("age-result");
    if (isNaN(dob) || isNaN(at) || at < dob) { out.className = "result show"; out.textContent = "Please pick a birth date and a later “age at” date."; return; }
    var r = dateDiffYMD(dob, at);
    out.className = "result show"; out.textContent = "";
    var big = el("div", r.years + " years, " + r.months + " months, " + r.days + " days"); big.className = "big"; out.appendChild(big);
    makeTable(out, ["Measure","Value"], [["Total days", fmtN(r.totalDays, 0)],["Total weeks", fmtN(Math.floor(r.totalDays / 7), 0) + " (" + (r.totalDays % 7) + " extra days)"],["Total months (approx.)", fmtN(r.totalDays / 30.44, 1)]]);
  });
  $("dd-go").addEventListener("click", function(){
    var a = new Date($("d1").value + "T00:00:00"), b = new Date($("d2").value + "T00:00:00");
    var out = $("dd-result");
    if (isNaN(a) || isNaN(b)) { out.className = "result show"; out.textContent = "Please pick both dates."; return; }
    var from = a <= b ? a : b, to = a <= b ? b : a, r = dateDiffYMD(from, to);
    out.className = "result show"; out.textContent = "";
    var big = el("div", r.years + " years, " + r.months + " months, " + r.days + " days (" + fmtN(r.totalDays, 0) + " days in total)");
    big.className = "big"; out.appendChild(big);
  });
}

/* ============ 13. WhatsApp Link Maker ============ */
/* [name, dial code], Pakistan first (the default), then alphabetical.
   The select is filled from this list; the page itself carries no options. */
var WA_COUNTRIES = [
  ["Pakistan", "92"], ["Afghanistan", "93"], ["Albania", "355"], ["Algeria", "213"],
  ["Argentina", "54"], ["Australia", "61"], ["Austria", "43"], ["Azerbaijan", "994"],
  ["Bahrain", "973"], ["Bangladesh", "880"], ["Belarus", "375"], ["Belgium", "32"],
  ["Brazil", "55"], ["Bulgaria", "359"], ["Cambodia", "855"], ["Canada", "1"],
  ["Chile", "56"], ["China", "86"], ["Colombia", "57"], ["Croatia", "385"],
  ["Cyprus", "357"], ["Czechia", "420"], ["Denmark", "45"], ["Egypt", "20"],
  ["Estonia", "372"], ["Ethiopia", "251"], ["Finland", "358"], ["France", "33"],
  ["Georgia", "995"], ["Germany", "49"], ["Ghana", "233"], ["Greece", "30"],
  ["Hong Kong", "852"], ["Hungary", "36"], ["Iceland", "354"], ["India", "91"],
  ["Indonesia", "62"], ["Iraq", "964"], ["Ireland", "353"], ["Israel", "972"],
  ["Italy", "39"], ["Japan", "81"], ["Jordan", "962"], ["Kazakhstan", "7"],
  ["Kenya", "254"], ["Kuwait", "965"], ["Latvia", "371"], ["Lebanon", "961"],
  ["Libya", "218"], ["Lithuania", "370"], ["Malaysia", "60"], ["Maldives", "960"],
  ["Mexico", "52"], ["Morocco", "212"], ["Myanmar", "95"], ["Nepal", "977"],
  ["Netherlands", "31"], ["New Zealand", "64"], ["Nigeria", "234"], ["Norway", "47"],
  ["Oman", "968"], ["Palestine", "970"], ["Philippines", "63"], ["Poland", "48"],
  ["Portugal", "351"], ["Qatar", "974"], ["Romania", "40"], ["Russia", "7"],
  ["Saudi Arabia", "966"], ["Serbia", "381"], ["Singapore", "65"], ["Slovakia", "421"],
  ["South Africa", "27"], ["South Korea", "82"], ["Spain", "34"], ["Sri Lanka", "94"],
  ["Sudan", "249"], ["Sweden", "46"], ["Switzerland", "41"], ["Syria", "963"],
  ["Taiwan", "886"], ["Thailand", "66"], ["Turkey", "90"], ["Uganda", "256"],
  ["Ukraine", "380"], ["United Arab Emirates", "971"], ["United Kingdom", "44"],
  ["United States", "1"], ["Uzbekistan", "998"], ["Vietnam", "84"], ["Yemen", "967"],
  ["Zimbabwe", "263"]
];
/* Clean a typed number into full international digits for wa.me:
   digits only; a leading 00 is an international call prefix; if the digits
   already start with the selected country code, keep them; otherwise treat
   the input as a local number, drop its trunk 0(s) and prepend the code. */
function waFullNumber(cc, raw){
  var d = (raw || "").replace(/\D/g, "");
  if (!d) return "";
  if (d.indexOf("00") === 0) return d.slice(2);
  if (d.indexOf(cc) === 0 && d.length > cc.length + 6) return d;
  return cc + d.replace(/^0+/, "");
}
function initWhatsapp(){
  var ccSel = $("wa-cc"); if (!ccSel) return;
  WA_COUNTRIES.forEach(function(c){
    var o = document.createElement("option");
    o.value = c[1]; o.textContent = c[0] + " (+" + c[1] + ")";
    if (c[0] === "Pakistan") o.selected = true;
    ccSel.appendChild(o);
  });
  var paintedFor = "";
  function paintQr(text){
    try {
      var qr = window.qrcode(0, "M"); qr.addData(text); qr.make();
      var n = qr.getModuleCount(), cell = 8, quiet = cell * 4, size = n * cell + quiet * 2;
      var cv = $("wa-qr-canvas"); cv.width = size; cv.height = size;
      var ctx = cv.getContext("2d");
      ctx.fillStyle = "#ffffff"; ctx.fillRect(0, 0, size, size);
      ctx.fillStyle = "#000000";
      for (var r = 0; r < n; r++) for (var c = 0; c < n; c++)
        if (qr.isDark(r, c)) ctx.fillRect(quiet + c * cell, quiet + r * cell, cell, cell);
      paintedFor = text;
    } catch (e) { /* link still works without the QR */ }
  }
  function drawQr(text){
    if (!text || text === paintedFor) return;
    loadQrGen().then(function(){ paintQr(text); }).catch(function(){
      var note = $("wa-qr-note");
      if (note) note.textContent = "The QR code could not be loaded (check your connection), the link and buttons above work without it.";
    });
  }
  function currentLink(){
    var full = waFullNumber(ccSel.value, $("wa-num").value);
    if (full.length < 7 || full.length > 15) return "";
    var link = "https://wa.me/" + full, msg = $("wa-msg").value.trim();
    if (msg) link += "?text=" + encodeURIComponent(msg);
    return link;
  }
  function update(){
    var link = currentLink(), out = $("wa-result"), hint = $("wa-hint");
    if (!link) {
      out.className = "result";
      hint.textContent = $("wa-num").value.trim()
        ? "That number looks too short or too long, check the country and the number."
        : "Pick your country and type the number, your link and QR code appear here instantly. Spaces, dashes and a starting 0 are cleaned automatically.";
      return;
    }
    hint.textContent = "";
    out.className = "result show";
    var a = $("wa-link"); a.href = link; a.textContent = link;
    drawQr(link);
  }
  $("wa-num").addEventListener("input", update);
  $("wa-msg").addEventListener("input", update);
  ccSel.addEventListener("change", update);
  $("wa-copy").addEventListener("click", function(){
    var link = currentLink(); if (!link) return;
    var note = $("wa-note");
    function done(){ note.textContent = "Link copied, paste it in your Instagram bio, Facebook page, website or anywhere else."; }
    function fallback(){
      var t = document.createElement("textarea");
      t.value = link; document.body.appendChild(t); t.select();
      try { document.execCommand("copy"); done(); }
      catch (e) { note.textContent = "Copy did not work here, long-press the link above to copy it."; }
      document.body.removeChild(t);
    }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(link).then(done, fallback);
    else fallback();
  });
  $("wa-open").addEventListener("click", function(){
    var link = currentLink(); if (link) window.open(link, "_blank", "noopener");
  });
  update();
}

/* ============ 14. Invoice Maker ============ */
var INV_CUR = {
  PKR: { sym: "Rs ", locale: "en-PK", name: "Pakistani Rupees", sub: "Paisa" },
  USD: { sym: "$", locale: "en-US", name: "US Dollars", sub: "Cents" },
  GBP: { sym: "£", locale: "en-GB", name: "British Pounds", sub: "Pence" },
  AED: { sym: "AED ", locale: "en-AE", name: "UAE Dirhams", sub: "Fils" }
};
function invWords(n){
  var ones = ["", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"];
  var tens = ["", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"];
  function below1000(x){
    var s = "";
    if (x >= 100) { s += ones[Math.floor(x / 100)] + " Hundred"; x %= 100; if (x) s += " "; }
    if (x >= 20) { s += tens[Math.floor(x / 10)]; x %= 10; if (x) s += "-" + ones[x]; }
    else if (x > 0) s += ones[x];
    return s;
  }
  if (n === 0) return "Zero";
  var parts = [], scales = [[1000000000, "Billion"], [1000000, "Million"], [1000, "Thousand"]];
  for (var i = 0; i < scales.length; i++)
    if (n >= scales[i][0]) { parts.push(below1000(Math.floor(n / scales[i][0])) + " " + scales[i][1]); n %= scales[i][0]; }
  if (n > 0) parts.push(below1000(n));
  return parts.join(" ");
}
function initInvoice(){
  var itemsBox = $("inv-items"); if (!itemsBox) return;
  document.body.classList.add("inv-print"); /* scopes the print CSS to this page */
  function iso(d){ return d.toISOString().slice(0, 10); }
  var now = new Date();
  if (!$("inv-issue").value) $("inv-issue").value = iso(now);
  if (!$("inv-due").value) $("inv-due").value = iso(new Date(now.getTime() + 7 * 86400000));
  function cur(){ return INV_CUR[$("inv-cur").value] || INV_CUR.PKR; }
  function money(v){ var c = cur(); return c.sym + v.toLocaleString(c.locale, { minimumFractionDigits: 2, maximumFractionDigits: 2 }); }
  function prettyDate(v){
    if (!v) return "-";
    var p = v.split("-"); if (p.length !== 3) return v;
    var months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
    return parseInt(p[2], 10) + " " + months[parseInt(p[1], 10) - 1] + " " + p[0];
  }
  function refreshDel(){
    var rows = itemsBox.querySelectorAll(".inv-item");
    rows.forEach(function(r){ var b = r.querySelector(".inv-del"); if (b) b.style.visibility = rows.length > 1 ? "visible" : "hidden"; });
  }
  function addItem(){
    var row = el("div"); row.className = "inv-item";
    var dIn = el("input"); dIn.type = "text"; dIn.className = "inv-desc";
    dIn.placeholder = "Item description"; dIn.setAttribute("aria-label", "Item description");
    var nums = el("div"); nums.className = "inv-nums";
    var qIn = el("input"); qIn.type = "number"; qIn.className = "inv-qty";
    qIn.min = "0"; qIn.step = "any"; qIn.value = "1";
    qIn.setAttribute("aria-label", "Quantity"); qIn.setAttribute("inputmode", "decimal"); qIn.setAttribute("enterkeyhint", "done");
    var rIn = el("input"); rIn.type = "number"; rIn.className = "inv-rate";
    rIn.min = "0"; rIn.step = "any"; rIn.placeholder = "0";
    rIn.setAttribute("aria-label", "Rate"); rIn.setAttribute("inputmode", "decimal"); rIn.setAttribute("enterkeyhint", "done");
    var amt = el("span"); amt.className = "inv-amt";
    var del = el("button", "✕"); del.type = "button"; del.className = "inv-del";
    del.setAttribute("aria-label", "Remove this item");
    del.addEventListener("click", function(){ row.remove(); refreshDel(); update(); });
    [dIn, qIn, rIn].forEach(function(n){ n.addEventListener("input", update); });
    nums.appendChild(qIn); nums.appendChild(rIn); nums.appendChild(amt); nums.appendChild(del);
    row.appendChild(dIn); row.appendChild(nums);
    itemsBox.appendChild(row);
    refreshDel();
  }
  function update(){
    var sub = 0, tbody = $("inv-p-items"); tbody.textContent = "";
    itemsBox.querySelectorAll(".inv-item").forEach(function(row){
      var desc = row.querySelector(".inv-desc").value.trim();
      var qty = parseFloat(row.querySelector(".inv-qty").value) || 0;
      var rate = parseFloat(row.querySelector(".inv-rate").value) || 0;
      var amt = qty * rate; sub += amt;
      row.querySelector(".inv-amt").textContent = money(amt);
      var tr = el("tr");
      tr.appendChild(el("td", desc || "-"));
      var qTd = el("td", qty % 1 === 0 ? String(qty) : fmtN(qty, 2)); qTd.className = "num";
      var rTd = el("td", money(rate)); rTd.className = "num";
      var aTd = el("td", money(amt)); aTd.className = "num";
      tr.appendChild(qTd); tr.appendChild(rTd); tr.appendChild(aTd);
      tbody.appendChild(tr);
    });
    var discPct = parseFloat($("inv-disc").value) || 0;
    var taxPct = parseFloat($("inv-tax").value) || 0;
    var disc = sub * discPct / 100, tax = (sub - disc) * taxPct / 100, total = sub - disc + tax;
    $("inv-p-sub").textContent = money(sub);
    $("inv-p-disc-row").style.display = discPct ? "" : "none";
    $("inv-p-disc-label").textContent = "Discount (" + discPct + "%)";
    $("inv-p-disc").textContent = "− " + money(disc);
    $("inv-p-tax-row").style.display = taxPct ? "" : "none";
    $("inv-p-tax-label").textContent = "Tax (" + taxPct + "%)";
    $("inv-p-tax").textContent = "+ " + money(tax);
    $("inv-p-total").textContent = money(total);
    var whole = Math.floor(total), frac = Math.round((total - whole) * 100);
    if (frac === 100) { whole += 1; frac = 0; }
    $("inv-p-words").textContent = invWords(whole) + " " + cur().name + (frac ? " and " + invWords(frac) + " " + cur().sub : "") + " Only";
    $("inv-p-from").textContent = $("inv-from").value.trim() || "Your Business Name";
    $("inv-p-to").textContent = $("inv-to").value.trim() || "Client Name";
    $("inv-p-no").textContent = $("inv-no").value.trim() || "-";
    $("inv-p-issue").textContent = prettyDate($("inv-issue").value);
    $("inv-p-due").textContent = prettyDate($("inv-due").value);
    var notes = $("inv-notes").value.trim();
    $("inv-p-notes-wrap").style.display = notes ? "" : "none";
    $("inv-p-notes").textContent = notes;
  }
  ["inv-from", "inv-to", "inv-no", "inv-cur", "inv-issue", "inv-due", "inv-disc", "inv-tax", "inv-notes"].forEach(function(id){
    $(id).addEventListener("input", update); $(id).addEventListener("change", update);
  });
  $("inv-add").addEventListener("click", function(){ addItem(); update(); });
  $("inv-print").addEventListener("click", function(){ window.print(); });
  addItem();
  update();
}

/* ============ 15. Email Signature Maker ============ */
function escHtml(s){ return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;"); }
function buildSignature(f){
  /* Returns the table-based HTML string for the signature. */
  var rows = "";
  if (f.phone) rows += '<tr><td style="color:#5a4632;font-size:13px;padding:1px 0;">&#9742; ' + escHtml(f.phone) + '</td></tr>';
  if (f.email) rows += '<tr><td style="font-size:13px;padding:1px 0;"><a href="mailto:' + escHtml(f.email) + '" style="color:#065e32;text-decoration:none;">' + escHtml(f.email) + '</a></td></tr>';
  if (f.web) rows += '<tr><td style="font-size:13px;padding:1px 0;"><a href="' + escHtml(f.webUrl) + '" style="color:#065e32;text-decoration:none;">' + escHtml(f.web) + '</a></td></tr>';
  var img = f.photo ? '<td style="padding-right:12px;vertical-align:middle;"><img src="' + escHtml(f.photo) + '" alt="Invoice photo" width="64" height="64" style="border-radius:50%;display:block;"></td>' : "";
  var name = escHtml(f.name || "Your Name");
  var role = escHtml([f.role, f.company].filter(Boolean).join(" · ") || "");
  return '<table cellpadding="0" cellspacing="0" style="font-family:Arial,sans-serif;"><tr>' + img +
    '<td style="border-left:3px solid #065e32;padding-left:12px;vertical-align:middle;">' +
    '<div style="font-size:16px;font-weight:bold;color:#1a1a1a;">' + name + '</div>' +
    (role ? '<div style="font-size:13px;color:#666666;">' + role + '</div>' : "") +
    '<table cellpadding="0" cellspacing="0" style="margin-top:6px;">' + rows + '</table>' +
    '</td></tr></table>';
}
function initEmailSig(){
  var nameEl = $("es-name"); if (!nameEl) return;
  function read(){
    var web = $("es-web").value.trim();
    return { name: $("es-name").value.trim(), role: $("es-role").value.trim(),
      company: $("es-company").value.trim(), phone: $("es-phone").value.trim(),
      email: $("es-email").value.trim(), web: web,
      webUrl: /^https?:\/\//i.test(web) ? web : (web ? "https://" + web : ""),
      photo: $("es-photo").value.trim() };
  }
  function update(){
    var html = buildSignature(read());
    $("es-preview").innerHTML = html;
    $("es-html").value = html;
    $("es-note").textContent = "";
  }
  ["es-name","es-role","es-company","es-phone","es-email","es-web","es-photo"].forEach(function(id){
    $(id).addEventListener("input", update);
  });
  $("es-copy").addEventListener("click", function(){
    var html = $("es-html").value, note = $("es-note");
    function done(){ note.textContent = "Signature HTML copied, paste it into your email app's signature settings."; }
    function fallback(){
      $("es-html").select();
      try { document.execCommand("copy"); done(); }
      catch (e) { note.textContent = "Copy did not work here, select the HTML box above and copy it by hand."; }
    }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(html).then(done, fallback);
    else fallback();
  });
  update();
}

/* ============ 16. Campaign Link Builder ============ */
function buildUtmLink(base, p){
  /* Pure function (node-testable): returns {ok:true, url} or {ok:false, error}. */
  var raw = (base || "").trim();
  if (!raw) return { ok: false, error: "Pehle apna link likhein." };
  var u;
  try { u = new URL(raw); } catch (e) { return { ok: false, error: "Ye link theek nahi lagta, poora link likhein, masalan https://example.com/page" }; }
  if (u.protocol !== "http:" && u.protocol !== "https:")
    return { ok: false, error: "Sirf http ya https wala link chalta hai." };
  if (!p.source) return { ok: false, error: "utm_source khali hai, batayein visit kahan se aayega (masalan facebook)." };
  if (!p.medium) return { ok: false, error: "utm_medium khali hai, channel batayein (masalan social)." };
  if (!p.campaign) return { ok: false, error: "utm_campaign khali hai, campaign ka naam likhein (masalan eid-offer)." };
  u.searchParams.set("utm_source", p.source);
  u.searchParams.set("utm_medium", p.medium);
  u.searchParams.set("utm_campaign", p.campaign);
  if (p.term) u.searchParams.set("utm_term", p.term);
  if (p.content) u.searchParams.set("utm_content", p.content);
  return { ok: true, url: u.toString() };
}
function initCampaignLink(){
  var baseEl = $("cb-base"); if (!baseEl) return;
  var lastUrl = "";
  $("cb-go").addEventListener("click", function(){
    var r = buildUtmLink(baseEl.value, {
      source: $("cb-source").value.trim(), medium: $("cb-medium").value.trim(),
      campaign: $("cb-campaign").value.trim(), term: $("cb-term").value.trim(),
      content: $("cb-content").value.trim() });
    var out = $("cb-result"), copyBtn = $("cb-copy"), note = $("cb-note");
    note.textContent = "";
    if (!r.ok){
      out.className = "result"; out.textContent = "";
      copyBtn.style.display = "none"; lastUrl = "";
      note.textContent = r.error;
      return;
    }
    lastUrl = r.url;
    out.className = "result show";
    out.textContent = "";
    out.appendChild(el("p", "Aap ka tagged link:"));
    var a = el("a", r.url); a.href = r.url; a.target = "_blank"; a.rel = "noopener";
    a.style.wordBreak = "break-all";
    out.appendChild(a);
    copyBtn.style.display = "";
  });
  $("cb-copy").addEventListener("click", function(){
    if (!lastUrl) return;
    var note = $("cb-note");
    function done(){ note.textContent = "Tagged link copied, share karein jahan chahen."; }
    function fallback(){
      var t = document.createElement("textarea");
      t.value = lastUrl; document.body.appendChild(t); t.select();
      try { document.execCommand("copy"); done(); }
      catch (e) { note.textContent = "Copy nahi ho saka, upar wala link lambi press karke copy karein."; }
      document.body.removeChild(t);
    }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(lastUrl).then(done, fallback);
    else fallback();
  });
}

/* ============ 17. Meeting Time Overlap ============ */
var MT_ZONES = [
  { id: "karachi", label: "Karachi", tz: "Asia/Karachi", def: true },
  { id: "london", label: "London", tz: "Europe/London", def: true },
  { id: "dubai", label: "Dubai", tz: "Asia/Dubai", def: true },
  { id: "riyadh", label: "Riyadh", tz: "Asia/Riyadh" },
  { id: "mumbai", label: "Mumbai", tz: "Asia/Kolkata" },
  { id: "singapore", label: "Singapore", tz: "Asia/Singapore" },
  { id: "berlin", label: "Berlin", tz: "Europe/Berlin" },
  { id: "newyork", label: "New York", tz: "America/New_York" },
  { id: "toronto", label: "Toronto", tz: "America/Toronto" },
  { id: "sydney", label: "Sydney", tz: "Australia/Sydney" }
];
function mtZoneOffsetMin(tz, utcMs){
  /* Offset of zone `tz` at instant utcMs, in minutes (local minus UTC). */
  var fmt = new Intl.DateTimeFormat("en-US", { timeZone: tz, hourCycle: "h23",
    year: "numeric", month: "2-digit", day: "2-digit",
    hour: "2-digit", minute: "2-digit", second: "2-digit" });
  var p = {};
  fmt.formatToParts(new Date(utcMs)).forEach(function(x){ p[x.type] = x.value; });
  var asUtc = Date.UTC(+p.year, +p.month - 1, +p.day, +p.hour, +p.minute, +p.second);
  return Math.round((asUtc - utcMs) / 60000);
}
function mtLocalToUtc(tz, y, mo, d, h, mi){
  /* UTC instant of local time h:mi on date y-mo-d in zone tz. One pass
     removes the offset; the second pass only corrects by the CHANGE in
     offset (DST boundaries), so a steady offset is subtracted once. */
  var guess = Date.UTC(y, mo - 1, d, h, mi);
  var o1 = mtZoneOffsetMin(tz, guess);
  guess -= o1 * 60000;
  var o2 = mtZoneOffsetMin(tz, guess);
  guess -= (o2 - o1) * 60000;
  return guess;
}
function mtFmtTime(utcMs, tz){
  return new Intl.DateTimeFormat("en-GB", { timeZone: tz, hour: "numeric", minute: "2-digit", hour12: true }).format(new Date(utcMs));
}
function mtCompute(zones, dateStr){
  /* Pure function (node-testable). zones: MT_ZONES subset. dateStr: YYYY-MM-DD.
     Returns {rows, overlap, note}: rows = 24 Karachi-hour rows; overlap = the
     shared 9:00-18:00 window in UTC ms, or null. */
  var p = (dateStr || "").split("-");
  var y = +p[0], mo = +p[1], d = +p[2];
  if (!y || !mo || !d) return { rows: [], overlap: null, note: "Tareekh chunein." };
  var starts = [], ends = [];
  zones.forEach(function(z){
    starts.push(mtLocalToUtc(z.tz, y, mo, d, 9, 0));
    ends.push(mtLocalToUtc(z.tz, y, mo, d, 18, 0));
  });
  var oStart = Math.max.apply(null, starts), oEnd = Math.min.apply(null, ends);
  var overlap = oEnd > oStart ? { start: oStart, end: oEnd } : null;
  var rows = [];
  for (var h = 0; h < 24; h++){
    var utc = mtLocalToUtc("Asia/Karachi", y, mo, d, h, 0);
    var cells = zones.map(function(z){
      var off = mtZoneOffsetMin(z.tz, utc);
      var local = new Date(utc + off * 60000);
      var lh = local.getUTCHours() + local.getUTCMinutes() / 60;
      return { label: z.label, time: mtFmtTime(utc, z.tz), inWork: lh >= 9 && lh < 18 };
    });
    var allWork = cells.every(function(c){ return c.inWork; });
    rows.push({ pktHour: h, cells: cells, allWork: allWork });
  }
  return { rows: rows, overlap: overlap, note: "" };
}
function initMeetingOverlap(){
  var dateEl = $("mt-date"); if (!dateEl) return;
  var box = $("mt-zones");
  MT_ZONES.forEach(function(z){
    var lab = document.createElement("label");
    lab.className = "wtoggle"; lab.style.display = "inline-block"; lab.style.marginRight = "14px";
    var inp = document.createElement("input");
    inp.type = "checkbox"; inp.className = "mt-zone"; inp.value = z.id;
    if (z.def) inp.checked = true;
    lab.appendChild(inp);
    lab.appendChild(document.createTextNode(" " + z.label));
    box.appendChild(lab);
  });
  if (!dateEl.value) dateEl.value = new Date().toISOString().slice(0, 10);
  $("mt-go").addEventListener("click", function(){
    var chosen = MT_ZONES.filter(function(z){
      var c = box.querySelector('input[value="' + z.id + '"]');
      return c && c.checked;
    });
    var out = $("mt-result");
    out.textContent = "";
    if (chosen.length < 2){
      out.className = "result show";
      out.appendChild(el("p", "Kam az kam do sheher chunein, overlap do ya zyada zones ke darmiyan nikalta hai."));
      return;
    }
    var r = mtCompute(chosen, dateEl.value);
    out.className = "result show";
    if (r.note){ out.appendChild(el("p", r.note)); return; }
    var head = el("h3", "Behtareen waqt");
    out.appendChild(head);
    if (r.overlap){
      var parts = chosen.map(function(z){
        return mtFmtTime(r.overlap.start, z.tz) + " – " + mtFmtTime(r.overlap.end, z.tz) + " (" + z.label + ")";
      });
      var s = el("p");
      s.appendChild(document.createTextNode("Sab ke kaam ke auqaat mein mushtarik waqt: "));
      s.appendChild(el("b", parts.join(" · ")));
      out.appendChild(s);
    } else {
      var none = el("p", "Is tareekh ko in shehron ke kaam ke auqaat (subah 9 – shaam 6) mein koi mushtarik waqt nahi hai. Neeche table mein har sheher ka kaam ka waqt Karachi ke waqt mein dekh kar sab se kam takleef wala waqt chunein.");
      out.appendChild(none);
      chosen.forEach(function(z){
        var ws = mtLocalToUtc(z.tz, +dateEl.value.split("-")[0], +dateEl.value.split("-")[1], +dateEl.value.split("-")[2], 9, 0);
        var we = mtLocalToUtc(z.tz, +dateEl.value.split("-")[0], +dateEl.value.split("-")[1], +dateEl.value.split("-")[2], 18, 0);
        var line = el("p", z.label + " ka kaam ka waqt: " + mtFmtTime(ws, "Asia/Karachi") + " – " + mtFmtTime(we, "Asia/Karachi") + " Karachi time");
        out.appendChild(line);
      });
    }
    var t = el("table"), tb = el("tbody");
    var hr = el("tr");
    hr.appendChild(el("th", "Karachi time"));
    chosen.forEach(function(z){ hr.appendChild(el("th", z.label)); });
    tb.appendChild(hr);
    r.rows.forEach(function(row){
      var tr = el("tr");
      if (row.allWork){ tr.style.background = "#e6f4ea"; tr.style.fontWeight = "bold"; }
      var h12 = row.pktHour % 12 === 0 ? 12 : row.pktHour % 12;
      var ap = row.pktHour < 12 ? "AM" : "PM";
      tr.appendChild(el("td", h12 + ":00 " + ap));
      row.cells.forEach(function(c){ tr.appendChild(el("td", c.time)); });
      tb.appendChild(tr);
    });
    t.appendChild(tb); out.appendChild(t);
    out.appendChild(el("p", "Sabz (highlighted) ghante woh hain jab chune hue tamam sheher subah 9 se shaam 6 ke darmiyan hain."));
  });
}

/* ============ 21. CV Maker ============ */
var cvPhotoPng = null; /* PNG bytes of the optional photo, converted on this device only */
var cvPhotoUrl = "";
function cvSafe(s){
  /* pdf-lib's Helvetica speaks WinAnsi; map common extras, drop the rest. */
  return String(s == null ? "" : s).replace(/[\u2018\u2019]/g, "'").replace(/[\u201C\u201D]/g, '"')
    .replace(/[\u2013\u2014]/g, "-").replace(/\u2026/g, "...").replace(/\u2022/g, "-")
    .replace(/[^\x20-\x7E\xA0-\xFF]/g, "");
}
function initCV(){
  var sheet = $("cv-sheet"); if (!sheet) return;
  var expBox = $("cv-exp-rows"), eduBox = $("cv-edu-rows");
  /* Two kinds of CV share this form. Pharma mode keeps the original
     fields and templates exactly as they were; General mode hides the
     pharma-only fields and offers its own two templates. */
  var cvMode = "pharma";
  var cvTplFor = { pharma: "classic", general: "simple" };
  var CV_PH = {
    pharma: { title: "e.g. Medical Representative",
      summary: "2-3 lines about yourself, e.g. Medical Representative with 3 years of experience in the Faisalabad territory, consistently achieving monthly sales targets.",
      skills: "e.g. Doctor calling, Product knowledge, MS Office",
      role: "Role, e.g. Medical Representative", co: "Company, e.g. ABC Pharmaceuticals", deg: "Degree, e.g. BSc, Pharm-D, MBA" },
    general: { title: "e.g. Accounts Officer",
      summary: "2-3 lines about yourself, e.g. Accounts Officer with 4 years of experience in bookkeeping and invoicing, careful with numbers and deadlines.",
      skills: "e.g. MS Excel, Bookkeeping, Data entry, Customer dealing",
      role: "Role, e.g. Accounts Assistant", co: "Company, e.g. Star Trading Company", deg: "Degree, e.g. B.Com, BBA, BA" }
  };
  function applyPlaceholders(){
    var P = CV_PH[cvMode];
    $("cv-title").placeholder = P.title;
    $("cv-summary").placeholder = P.summary;
    $("cv-skills").placeholder = P.skills;
    expBox.querySelectorAll(".cv-row").forEach(function(r){
      r.querySelector(".cv-exp-role").placeholder = P.role;
      r.querySelector(".cv-exp-co").placeholder = P.co;
    });
    eduBox.querySelectorAll(".cv-row").forEach(function(r){
      r.querySelector(".cv-edu-deg").placeholder = P.deg;
    });
  }
  function mkInput(cls, ph, val){
    var i = el("input"); i.type = "text"; i.className = cls; i.placeholder = ph;
    i.setAttribute("aria-label", ph); if (val) i.value = val;
    i.addEventListener("input", update); return i;
  }
  function addExp(v){
    v = v || {};
    var row = el("div"); row.className = "cv-row";
    row.appendChild(mkInput("cv-exp-role", CV_PH[cvMode].role, v.role));
    row.appendChild(mkInput("cv-exp-co", CV_PH[cvMode].co, v.co));
    row.appendChild(mkInput("cv-exp-dur", "Duration, e.g. Jan 2022 – Present", v.dur));
    row.appendChild(mkInput("cv-exp-det", "One line about the work (optional)", v.det));
    var del = el("button", "✕ Remove"); del.type = "button"; del.className = "cv-del";
    del.addEventListener("click", function(){ row.remove(); refreshDel(); update(); });
    row.appendChild(del); expBox.appendChild(row); refreshDel();
  }
  function addEdu(v){
    v = v || {};
    var row = el("div"); row.className = "cv-row";
    row.appendChild(mkInput("cv-edu-deg", CV_PH[cvMode].deg, v.deg));
    row.appendChild(mkInput("cv-edu-inst", "Institute, e.g. University of the Punjab", v.inst));
    row.appendChild(mkInput("cv-edu-year", "Year, e.g. 2021", v.year));
    var del = el("button", "✕ Remove"); del.type = "button"; del.className = "cv-del";
    del.addEventListener("click", function(){ row.remove(); refreshDel(); update(); });
    row.appendChild(del); eduBox.appendChild(row); refreshDel();
  }
  function refreshDel(){
    [expBox, eduBox].forEach(function(box){
      var rows = box.querySelectorAll(".cv-row");
      rows.forEach(function(r){ var b = r.querySelector(".cv-del"); if (b) b.style.display = rows.length > 1 ? "" : "none"; });
    });
  }
  function val(id){ var n = $(id); return n ? n.value.trim() : ""; }
  function q(r, sel){ var n = r.querySelector(sel); return n ? n.value.trim() : ""; }
  function splitList(s){ return s ? s.split(",").map(function(x){ return x.trim(); }).filter(Boolean) : []; }
  function data(){
    var d = { name: val("cv-name"), title: val("cv-title"), phone: val("cv-phone"), email: val("cv-email"),
      city: val("cv-city"), salary: val("cv-salary"), summary: val("cv-summary"),
      territories: cvMode === "pharma" ? val("cv-territories") : "", brands: cvMode === "pharma" ? val("cv-brands") : "",
      skills: splitList(val("cv-skills")), langs: splitList(val("cv-langs")),
      tpl: (document.querySelector("input[name='cv-tpl']:checked") || {}).value || "classic", exp: [], edu: [] };
    expBox.querySelectorAll(".cv-row").forEach(function(r){
      var e = { role: q(r, ".cv-exp-role"), co: q(r, ".cv-exp-co"), dur: q(r, ".cv-exp-dur"), det: q(r, ".cv-exp-det") };
      if (e.role || e.co || e.dur || e.det) d.exp.push(e);
    });
    eduBox.querySelectorAll(".cv-row").forEach(function(r){
      var e = { deg: q(r, ".cv-edu-deg"), inst: q(r, ".cv-edu-inst"), year: q(r, ".cv-edu-year") };
      if (e.deg || e.inst || e.year) d.edu.push(e);
    });
    return d;
  }
  /* ---------- live preview ---------- */
  function span(text, ph){
    var s = el("span", text || ph); if (!text) s.className = "cv-ph"; return s;
  }
  function sec(parent, title){
    var w = el("div"); w.className = "cv-sec";
    w.appendChild(el("h3", title));
    parent.appendChild(w); return w;
  }
  function entry(parent, head, right, det){
    var w = el("div"); w.className = "cv-entry";
    var h = el("div"); h.className = "cv-entry-head";
    h.appendChild(el("span", head));
    if (right){ var r = el("span", right); r.className = "cv-entry-dur"; h.appendChild(r); }
    w.appendChild(h);
    if (det){ var p = el("p", det); p.className = "cv-entry-det"; w.appendChild(p); }
    parent.appendChild(w);
  }
  function contactLine(d){
    var parts = [];
    parts.push(span(d.phone, "03xx xxxxxxx"));
    if (d.email || true) { parts.push(document.createTextNode("  ·  ")); parts.push(span(d.email, "your@email.com")); }
    parts.push(document.createTextNode("  ·  ")); parts.push(span(d.city, "Your City"));
    var p = el("p"); p.className = "cv-contact";
    parts.forEach(function(x){ p.appendChild(x); });
    return p;
  }
  function fillMain(main, d, modern){
    if (!modern && d.summary){ var s0 = sec(main, "Profile"); s0.appendChild(el("p", d.summary)); }
    if (modern && d.summary){ var sm = sec(main, "Profile"); sm.appendChild(el("p", d.summary)); }
    if (d.exp.length){
      var s1 = sec(main, "Experience");
      d.exp.forEach(function(e){ entry(s1, [e.role, e.co].filter(Boolean).join(", ") || "Role, Company", e.dur, e.det); });
    }
    if (d.edu.length){
      var s2 = sec(main, "Education");
      d.edu.forEach(function(e){ entry(s2, [e.deg, e.inst].filter(Boolean).join(", ") || "Degree, Institute", e.year, ""); });
    }
    if (!modern){
      if (d.skills.length){ var s3 = sec(main, "Skills"); s3.appendChild(el("p", d.skills.join("  ·  "))); }
      if (d.langs.length){ var s4 = sec(main, "Languages"); s4.appendChild(el("p", d.langs.join("  ·  "))); }
    }
    var extra = [];
    if (d.territories) extra.push(["Territories covered", d.territories]);
    if (d.brands) extra.push(["Brands / products handled", d.brands]);
    if (d.salary) extra.push(["Expected salary", d.salary]);
    if (extra.length){
      var s5 = sec(main, "Additional information");
      extra.forEach(function(pair){
        var p = el("p"); var b = el("strong", pair[0] + ": "); p.appendChild(b);
        p.appendChild(document.createTextNode(pair[1])); s5.appendChild(p);
      });
    }
    if (!d.exp.length && !d.edu.length){
      var hint = el("p", "Your experience and education will appear here as you add them.");
      hint.className = "cv-ph"; main.appendChild(hint);
    }
  }
  function update(){
    var d = data();
    sheet.textContent = "";
    sheet.className = "cv-sheet " + (d.tpl === "modern" ? "cv-modern" : d.tpl === "simple" ? "cv-simple" : d.tpl === "fresh" ? "cv-fresh" : "cv-classic");
    if (d.tpl === "modern"){
      var wrap = el("div"); wrap.className = "cv-mod";
      var side = el("aside"); side.className = "cv-side";
      if (cvPhotoUrl){ var im = el("img"); im.src = cvPhotoUrl; im.alt = "Your CV photo"; im.className = "cv-photo-m"; side.appendChild(im); }
      var sc = sec(side, "Contact");
      sc.appendChild(el("p", d.phone || "03xx xxxxxxx"));
      if (d.email) sc.appendChild(el("p", d.email));
      if (d.city) sc.appendChild(el("p", d.city));
      if (d.skills.length){ var ss = sec(side, "Skills"); d.skills.forEach(function(s){ ss.appendChild(el("p", "• " + s)); }); }
      if (d.langs.length){ var sl = sec(side, "Languages"); sl.appendChild(el("p", d.langs.join(", "))); }
      if (d.territories){ var st = sec(side, "Territories"); st.appendChild(el("p", d.territories)); }
      wrap.appendChild(side);
      var main = el("div"); main.className = "cv-main";
      var nm = el("div"); nm.className = "cv-name"; nm.appendChild(span(d.name, "Your Name")); main.appendChild(nm);
      var tt = el("div"); tt.className = "cv-title"; tt.appendChild(span(d.title, "Post you are applying for")); main.appendChild(tt);
      fillMain(main, d, true);
      wrap.appendChild(main); sheet.appendChild(wrap);
    } else if (d.tpl === "simple"){
      if (cvPhotoUrl){ var imS = el("img"); imS.src = cvPhotoUrl; imS.alt = "Your CV photo"; imS.className = "cv-photo-s"; sheet.appendChild(imS); }
      var nmS = el("div"); nmS.className = "cv-name"; nmS.appendChild(span(d.name, "Your Name")); sheet.appendChild(nmS);
      var ttS = el("div"); ttS.className = "cv-title"; ttS.appendChild(span(d.title, "Post you are applying for")); sheet.appendChild(ttS);
      sheet.appendChild(contactLine(d));
      fillMain(sheet, d, false);
    } else if (d.tpl === "fresh"){
      var band = el("div"); band.className = "cv-band";
      if (cvPhotoUrl){ var imF = el("img"); imF.src = cvPhotoUrl; imF.alt = "Your CV photo"; imF.className = "cv-photo-f"; band.appendChild(imF); }
      var nmF = el("div"); nmF.className = "cv-name"; nmF.appendChild(span(d.name, "Your Name")); band.appendChild(nmF);
      var ttF = el("div"); ttF.className = "cv-title"; ttF.appendChild(span(d.title, "Post you are applying for")); band.appendChild(ttF);
      band.appendChild(contactLine(d));
      sheet.appendChild(band);
      var fbody = el("div"); fbody.className = "cv-fresh-body";
      fillMain(fbody, d, false);
      sheet.appendChild(fbody);
    } else {
      if (cvPhotoUrl){ var im2 = el("img"); im2.src = cvPhotoUrl; im2.alt = "Your CV photo"; im2.className = "cv-photo-c"; sheet.appendChild(im2); }
      var nm2 = el("div"); nm2.className = "cv-name"; nm2.appendChild(span(d.name, "Your Name")); sheet.appendChild(nm2);
      var tt2 = el("div"); tt2.className = "cv-title"; tt2.appendChild(span(d.title, "Post you are applying for")); sheet.appendChild(tt2);
      sheet.appendChild(contactLine(d));
      fillMain(sheet, d, false);
    }
  }
  /* ---------- PDF ---------- */
  function wrapLines(text, font, size, width){
    var words = cvSafe(text).split(/\s+/).filter(Boolean), lines = [], cur = "";
    words.forEach(function(w){
      var t = cur ? cur + " " + w : w;
      if (font.widthOfTextAtSize(t, size) <= width || !cur) cur = t;
      else { lines.push(cur); cur = w; }
    });
    if (cur) lines.push(cur);
    return lines.length ? lines : [""];
  }
  async function makePdf(){
    var note = $("cv-note"), d = data();
    if (!d.name){ note.textContent = "Pehle apna naam likhein, CV par sab se pehle naam hi aata hai."; $("cv-name").focus(); return; }
    note.textContent = "PDF ban raha hai…";
    try {
      var PDFLib = await loadPdfLib();
      var doc = await PDFLib.PDFDocument.create();
      var F = await doc.embedFont(PDFLib.StandardFonts.Helvetica);
      var FB = await doc.embedFont(PDFLib.StandardFonts.HelveticaBold);
      var rgb = PDFLib.rgb;
      var INK = rgb(0.1, 0.1, 0.1), MUT = rgb(0.35, 0.35, 0.35), BLUE = rgb(0.078, 0.314, 0.478), WHITE = rgb(1, 1, 1), LGREY = rgb(0.85, 0.9, 0.94);
      var GREEN = rgb(0.043, 0.318, 0.212), GOLD = rgb(0.961, 0.659, 0), GOLDLT = rgb(1, 0.85, 0.54), RULE = rgb(0.8, 0.8, 0.8);
      var photo = null;
      if (cvPhotoPng){ try { photo = await doc.embedPng(cvPhotoPng); } catch (e) { photo = null; } }
      var W = 595, H = 842, page = doc.addPage([W, H]), y = H - 52;
      function draw(text, x, yy, font, size, color){ page.drawText(cvSafe(text), { x: x, y: yy, font: font, size: size, color: color || INK }); }
      function centered(text, font, size, color){
        var t = cvSafe(text); draw(t, (W - font.widthOfTextAtSize(t, size)) / 2, y, font, size, color);
      }
      if (d.tpl === "modern"){
        var SIDW = 178;
        function sideBand(p){ p.drawRectangle({ x: 0, y: 0, width: SIDW, height: H, color: BLUE }); }
        sideBand(page);
        /* sidebar content (first page) */
        var sy = H - 52;
        if (photo){ page.drawImage(photo, { x: 41, y: sy - 96, width: 96, height: 96 }); sy -= 118; }
        function sideSec(title, lines){
          draw(title.toUpperCase(), 18, sy, FB, 10, WHITE); sy -= 5;
          page.drawLine({ start: { x: 18, y: sy }, end: { x: SIDW - 18, y: sy }, thickness: 1, color: LGREY }); sy -= 14;
          lines.forEach(function(ln){ wrapLines(ln, F, 9, SIDW - 36).forEach(function(w){ draw(w, 18, sy, F, 9, WHITE); sy -= 12.5; }); });
          sy -= 10;
        }
        var cLines = []; if (d.phone) cLines.push(d.phone); if (d.email) cLines.push(d.email); if (d.city) cLines.push(d.city);
        if (cLines.length) sideSec("Contact", cLines);
        if (d.skills.length) sideSec("Skills", d.skills);
        if (d.langs.length) sideSec("Languages", [d.langs.join(", ")]);
        if (d.territories) sideSec("Territories", [d.territories]);
        var X = 200, MW = W - X - 38;
        function mNeed(n){ if (y - n < 50){ page = doc.addPage([W, H]); sideBand(page); y = H - 52; } }
        function mSec(title){
          mNeed(34); y -= 6;
          draw(title.toUpperCase(), X, y, FB, 11.5, BLUE); y -= 5;
          page.drawLine({ start: { x: X, y: y }, end: { x: W - 38, y: y }, thickness: 1.2, color: BLUE }); y -= 15;
        }
        function mPara(text, size){
          wrapLines(text, F, size || 10, MW).forEach(function(w){ mNeed(14); draw(w, X, y, F, size || 10); y -= 13.5; });
        }
        function mEntry(head, right, det){
          mNeed(det ? 52 : 40);
          var rt = cvSafe(right || "");
          var rw = rt ? F.widthOfTextAtSize(rt, 9.5) + 10 : 0;
          var lines = wrapLines(head, FB, 10.5, MW - rw);
          lines.forEach(function(w, i){
            draw(w, X, y, FB, 10.5);
            if (i === 0 && rt) draw(rt, W - 38 - F.widthOfTextAtSize(rt, 9.5), y, F, 9.5, MUT);
            y -= 13.5;
          });
          if (det) mPara(det, 9.8);
          y -= 4;
        }
        draw(d.name, X, y, FB, 21, BLUE); y -= 20;
        if (d.title){ draw(d.title, X, y, F, 12, MUT); y -= 12; }
        if (d.summary){ mSec("Profile"); mPara(d.summary); }
        if (d.exp.length){ mSec("Experience"); d.exp.forEach(function(e){ mEntry([e.role, e.co].filter(Boolean).join(" - ") || "Role - Company", e.dur, e.det); }); }
        if (d.edu.length){ mSec("Education"); d.edu.forEach(function(e){ mEntry([e.deg, e.inst].filter(Boolean).join(" - ") || "Degree - Institute", e.year, ""); }); }
        var mx = [];
        if (d.brands) mx.push(["Brands / products handled: ", d.brands]);
        if (d.salary) mx.push(["Expected salary: ", d.salary]);
        if (mx.length){ mSec("Additional information"); mx.forEach(function(p){ mPara(p[0] + p[1]); }); }
      } else if (d.tpl === "simple"){
        var SX = 48, SW = W - 96;
        function sNeed(n){ if (y - n < 50){ page = doc.addPage([W, H]); y = H - 52; } }
        function sSec(title){
          sNeed(34); y -= 8;
          draw(title.toUpperCase(), SX, y, FB, 11.5); y -= 5;
          page.drawLine({ start: { x: SX, y: y }, end: { x: W - SX, y: y }, thickness: 1, color: RULE }); y -= 15;
        }
        function sPara(text, size){
          wrapLines(text, F, size || 10, SW).forEach(function(w){ sNeed(14); draw(w, SX, y, F, size || 10); y -= 13.5; });
        }
        function sEntry(head, right, det){
          sNeed(det ? 52 : 40);
          var rt = cvSafe(right || "");
          var rw = rt ? F.widthOfTextAtSize(rt, 9.5) + 10 : 0;
          var lines = wrapLines(head, FB, 10.5, SW - rw);
          lines.forEach(function(w, i){
            draw(w, SX, y, FB, 10.5);
            if (i === 0 && rt) draw(rt, W - SX - F.widthOfTextAtSize(rt, 9.5), y, F, 9.5, MUT);
            y -= 13.5;
          });
          if (det) sPara(det, 9.8);
          y -= 4;
        }
        if (photo){ page.drawImage(photo, { x: W - SX - 80, y: y - 80, width: 80, height: 80 }); }
        draw(d.name, SX, y, FB, 22); y -= 19;
        if (d.title){ draw(d.title, SX, y, F, 12, MUT); y -= 15; }
        var sl = [d.phone, d.email, d.city].filter(Boolean).join("  |  ");
        if (sl){ draw(sl, SX, y, F, 9.5, MUT); y -= 8; }
        page.drawLine({ start: { x: SX, y: y }, end: { x: W - SX, y: y }, thickness: 1, color: RULE }); y -= 6;
        if (photo) y = Math.min(y, H - 52 - 96);
        if (d.summary){ sSec("Profile"); sPara(d.summary); }
        if (d.exp.length){ sSec("Experience"); d.exp.forEach(function(e){ sEntry([e.role, e.co].filter(Boolean).join(" - ") || "Role - Company", e.dur, e.det); }); }
        if (d.edu.length){ sSec("Education"); d.edu.forEach(function(e){ sEntry([e.deg, e.inst].filter(Boolean).join(" - ") || "Degree - Institute", e.year, ""); }); }
        if (d.skills.length){ sSec("Skills"); sPara(d.skills.join("  -  ")); }
        if (d.langs.length){ sSec("Languages"); sPara(d.langs.join(", ")); }
        var sx2 = [];
        if (d.salary) sx2.push(["Expected salary: ", d.salary]);
        if (sx2.length){ sSec("Additional information"); sx2.forEach(function(p){ sPara(p[0] + p[1]); }); }
      } else if (d.tpl === "fresh"){
        var FX = 48, FW = W - 96;
        page.drawRectangle({ x: 0, y: H - 118, width: W, height: 118, color: GREEN });
        if (photo){ page.drawImage(photo, { x: W - FX - 76, y: H - 96, width: 76, height: 76 }); }
        draw(d.name, FX, H - 54, FB, 21, WHITE);
        var fy = H - 76;
        if (d.title){ draw(d.title, FX, fy, F, 12, GOLDLT); fy -= 17; }
        var fl = [d.phone, d.email, d.city].filter(Boolean).join("  |  ");
        if (fl){ draw(fl, FX, fy, F, 9.5, WHITE); }
        y = H - 118 - 24;
        function fNeed(n){ if (y - n < 50){ page = doc.addPage([W, H]); y = H - 52; } }
        function fSec(title){
          fNeed(34); y -= 8;
          draw(title.toUpperCase(), FX, y, FB, 11.5, GREEN); y -= 5;
          page.drawLine({ start: { x: FX, y: y }, end: { x: W - FX, y: y }, thickness: 2.2, color: GOLD }); y -= 15;
        }
        function fPara(text, size){
          wrapLines(text, F, size || 10, FW).forEach(function(w){ fNeed(14); draw(w, FX, y, F, size || 10); y -= 13.5; });
        }
        function fEntry(head, right, det){
          fNeed(det ? 52 : 40);
          var rt = cvSafe(right || "");
          var rw = rt ? F.widthOfTextAtSize(rt, 9.5) + 10 : 0;
          var lines = wrapLines(head, FB, 10.5, FW - rw);
          lines.forEach(function(w, i){
            draw(w, FX, y, FB, 10.5);
            if (i === 0 && rt) draw(rt, W - FX - F.widthOfTextAtSize(rt, 9.5), y, F, 9.5, MUT);
            y -= 13.5;
          });
          if (det) fPara(det, 9.8);
          y -= 4;
        }
        if (d.summary){ fSec("Profile"); fPara(d.summary); }
        if (d.exp.length){ fSec("Experience"); d.exp.forEach(function(e){ fEntry([e.role, e.co].filter(Boolean).join(" - ") || "Role - Company", e.dur, e.det); }); }
        if (d.edu.length){ fSec("Education"); d.edu.forEach(function(e){ fEntry([e.deg, e.inst].filter(Boolean).join(" - ") || "Degree - Institute", e.year, ""); }); }
        if (d.skills.length){ fSec("Skills"); fPara(d.skills.join("  -  ")); }
        if (d.langs.length){ fSec("Languages"); fPara(d.langs.join(", ")); }
        var fx2 = [];
        if (d.salary) fx2.push(["Expected salary: ", d.salary]);
        if (fx2.length){ fSec("Additional information"); fx2.forEach(function(p){ fPara(p[0] + p[1]); }); }
      } else {
        var MX = 48, MW2 = W - 96;
        function cNeed(n){ if (y - n < 50){ page = doc.addPage([W, H]); y = H - 52; } }
        function cSec(title){
          cNeed(34); y -= 8;
          draw(title.toUpperCase(), MX, y, FB, 11.5); y -= 5;
          page.drawLine({ start: { x: MX, y: y }, end: { x: W - MX, y: y }, thickness: 1.4, color: INK }); y -= 15;
        }
        function cPara(text, size){
          wrapLines(text, F, size || 10, MW2).forEach(function(w){ cNeed(14); draw(w, MX, y, F, size || 10); y -= 13.5; });
        }
        function cEntry(head, right, det){
          cNeed(det ? 52 : 40);
          var rt = cvSafe(right || "");
          var rw = rt ? F.widthOfTextAtSize(rt, 9.5) + 10 : 0;
          var lines = wrapLines(head, FB, 10.5, MW2 - rw);
          lines.forEach(function(w, i){
            draw(w, MX, y, FB, 10.5);
            if (i === 0 && rt) draw(rt, W - MX - F.widthOfTextAtSize(rt, 9.5), y, F, 9.5, MUT);
            y -= 13.5;
          });
          if (det) cPara(det, 9.8);
          y -= 4;
        }
        if (photo){ page.drawImage(photo, { x: W / 2 - 40, y: y - 80, width: 80, height: 80 }); y -= 96; }
        centered(d.name, FB, 22); y -= 19;
        if (d.title){ centered(d.title, F, 12, MUT); y -= 15; }
        var cl = [d.phone, d.email, d.city].filter(Boolean).join("  |  ");
        if (cl){ centered(cl, F, 9.5, MUT); y -= 8; }
        page.drawLine({ start: { x: MX, y: y }, end: { x: W - MX, y: y }, thickness: 1.6, color: INK }); y -= 6;
        if (d.summary){ cSec("Profile"); cPara(d.summary); }
        if (d.exp.length){ cSec("Experience"); d.exp.forEach(function(e){ cEntry([e.role, e.co].filter(Boolean).join(" - ") || "Role - Company", e.dur, e.det); }); }
        if (d.edu.length){ cSec("Education"); d.edu.forEach(function(e){ cEntry([e.deg, e.inst].filter(Boolean).join(" - ") || "Degree - Institute", e.year, ""); }); }
        if (d.skills.length){ cSec("Skills"); cPara(d.skills.join("  -  ")); }
        if (d.langs.length){ cSec("Languages"); cPara(d.langs.join(", ")); }
        var cx = [];
        if (d.territories) cx.push(["Territories covered: ", d.territories]);
        if (d.brands) cx.push(["Brands / products handled: ", d.brands]);
        if (d.salary) cx.push(["Expected salary: ", d.salary]);
        if (cx.length){ cSec("Additional information"); cx.forEach(function(p){ cPara(p[0] + p[1]); }); }
      }
      var bytes = await doc.save();
      var blob = new Blob([bytes], { type: "application/pdf" });
      var a = el("a"); a.href = URL.createObjectURL(blob);
      a.download = (d.name || "CV").replace(/[^\w\- ]+/g, "").trim().replace(/\s+/g, "-") + "-CV.pdf";
      document.body.appendChild(a); a.click(); a.remove();
      note.textContent = "Your CV PDF is downloading. Send it with your application, and see today's jobs on MrJobs (link below the form).";
      subscribeNl(d, note);
    } catch (e) {
      note.textContent = "PDF nahi ban saka, apna internet check karke dobara koshish karein (the PDF library loads online the first time).";
    }
  }
  function subscribeNl(d, note){
    if (!$("cv-newsletter") || !$("cv-newsletter").checked) return;
    if (!d.email){ note.textContent += " Newsletter ke liye email bhi likhna tha, is dafa sirf CV download hua hai."; return; }
    fetch("https://formsubmit.co/ajax/mrjobs.top@gmail.com", {
      method: "POST", headers: { "Content-Type": "application/json", "Accept": "application/json" },
      body: JSON.stringify({ name: d.name, email: d.email, area: d.city || "-", _subject: "New MrJobs Weekly subscriber", _template: "table" })
    }).then(function(r){
      note.textContent += r.ok ? " Aap MrJobs Weekly mein subscribe bhi ho gaye hain, har haftay nayi jobs email par milengi." : " (Newsletter subscribe nahi ho saka, mrjobs.top par ja kar subscribe kar lein.)";
    }).catch(function(){
      note.textContent += " (Newsletter subscribe nahi ho saka, mrjobs.top par ja kar subscribe kar lein.)";
    });
  }
  /* ---------- wiring ---------- */
  ["cv-name", "cv-title", "cv-phone", "cv-email", "cv-city", "cv-salary", "cv-summary", "cv-territories", "cv-brands", "cv-skills", "cv-langs"].forEach(function(id){
    $(id).addEventListener("input", update); $(id).addEventListener("change", update);
  });
  document.querySelectorAll("input[name='cv-tpl']").forEach(function(r){
    r.addEventListener("change", function(){ cvTplFor[cvMode] = r.value; update(); });
  });
  document.querySelectorAll("input[name='cv-mode']").forEach(function(r){
    r.addEventListener("change", function(){
      var old = cvMode; cvMode = r.value;
      var cur = (document.querySelector("input[name='cv-tpl']:checked") || {}).value;
      if (cur) cvTplFor[old] = cur;
      var want = document.querySelector("input[name='cv-tpl'][value='" + cvTplFor[cvMode] + "']");
      if (want) want.checked = true;
      var pf = $("cv-pharma-fields"); if (pf) pf.style.display = cvMode === "pharma" ? "" : "none";
      document.querySelectorAll(".cv-tpl[data-tpl-mode]").forEach(function(l){
        l.style.display = l.getAttribute("data-tpl-mode") === cvMode ? "" : "none";
      });
      applyPlaceholders();
      update();
    });
  });
  $("cv-exp-add").addEventListener("click", function(){ addExp(); update(); });
  $("cv-edu-add").addEventListener("click", function(){ addEdu(); update(); });
  $("cv-photo").addEventListener("change", function(){
    var f = this.files && this.files[0];
    if (!f){ cvPhotoPng = null; cvPhotoUrl = ""; update(); return; }
    fileToImage(f).then(function(img){
      var side = Math.min(img.width, img.height);
      var c = document.createElement("canvas"); c.width = 300; c.height = 300;
      c.getContext("2d").drawImage(img, (img.width - side) / 2, (img.height - side) / 2, side, side, 0, 0, 300, 300);
      cvPhotoUrl = c.toDataURL("image/jpeg", 0.85);
      c.toBlob(function(b){ if (b) b.arrayBuffer().then(function(ab){ cvPhotoPng = ab; }); }, "image/png");
      update();
    }).catch(function(){});
  });
  $("cv-download").addEventListener("click", makePdf);
  $("cv-sample").addEventListener("click", function(){
    if (cvMode === "general"){
      $("cv-name").value = "Bilal Ahmed";
      $("cv-title").value = "Accounts Officer";
      $("cv-phone").value = "0301 2345678";
      $("cv-email").value = "bilal.ahmed@gmail.com";
      $("cv-city").value = "Lahore";
      $("cv-salary").value = "Rs 90,000 per month";
      $("cv-summary").value = "Accounts Officer with 4 years of experience in bookkeeping, invoicing and bank reconciliation. Careful with numbers, comfortable with deadlines, and used to dealing with customers and suppliers politely.";
      $("cv-skills").value = "MS Excel, Bookkeeping, Data entry, Customer dealing, Urdu typing";
      $("cv-langs").value = "Urdu, English, Punjabi";
      expBox.textContent = ""; eduBox.textContent = "";
      addExp({ role: "Accounts Assistant", co: "Star Trading Company", dur: "Mar 2022 – Present", det: "Maintained daily sales and purchase records, prepared monthly salary sheets and reconciled bank statements." });
      addExp({ role: "Sales Executive", co: "City Electronics", dur: "Jun 2020 – Feb 2022", det: "Handled walk-in customers, prepared quotations and followed up payments." });
      addEdu({ deg: "B.Com", inst: "University of the Punjab", year: "2020" });
      addEdu({ deg: "Diploma in Computer Applications", inst: "Virtual University", year: "2021" });
      update();
      $("cv-note").textContent = "Yeh aik sample hai, apni maloomat se badal lein, CV khud update hota jayega.";
      return;
    }
    $("cv-name").value = "Ahmed Khan";
    $("cv-title").value = "Medical Representative";
    $("cv-phone").value = "0300 1234567";
    $("cv-email").value = "ahmed.khan@gmail.com";
    $("cv-city").value = "Faisalabad";
    $("cv-salary").value = "Rs 80,000 per month";
    $("cv-summary").value = "Medical Representative with 3 years of experience in the Faisalabad territory. Consistent target achiever with strong doctor relationships across GP, gynae and paediatric segments.";
    $("cv-territories").value = "Faisalabad, Jhang, Toba Tek Singh";
    $("cv-brands").value = "Antibiotics, multivitamins, gastro range";
    $("cv-skills").value = "Doctor calling, Product knowledge, Territory management, MS Office";
    $("cv-langs").value = "Urdu, English, Punjabi";
    expBox.textContent = ""; eduBox.textContent = "";
    addExp({ role: "Medical Representative", co: "ABC Pharmaceuticals", dur: "Jan 2022 – Present", det: "Covering 120+ doctors and 40 pharmacies; achieved 102% of annual target in 2025." });
    addExp({ role: "Trainee Medical Representative", co: "XYZ Labs", dur: "Jun 2021 – Dec 2021", det: "Completed product and selling-skills training; supported senior team in Faisalabad city." });
    addEdu({ deg: "BSc (Zoology, Botany, Chemistry)", inst: "Government College University, Faisalabad", year: "2021" });
    update();
    $("cv-note").textContent = "Yeh aik sample hai, apni maloomat se badal lein, CV khud update hota jayega.";
  });
  addExp(); addEdu(); update();
}

/* ============ 22. IBAN Generator + Validator ============ */
/* Ported from Mazeen's Ibangen project (2026-12-08), with three bank-code
   corrections verified against SBP/SWIFT sources the same day: UBL is UNIL
   (not UBLB), Allied Bank is ABPA (not ABPL), NBP is NBPA (not NBPK).
   Check digits use the standard formula (98 - mod 97); the original's
   (98 - r) % 97 produced 01 instead of 98 whenever the remainder was 0. */
var IBAN_BANKS = [
  ["ABPA", "Allied Bank"], ["AIIN", "Al Baraka Bank"], ["ASCM", "Askari Bank"],
  ["BAHL", "Bank AL Habib"], ["ALFH", "Bank Alfalah"], ["BKIP", "BankIslami"],
  ["SUMB", "Bank Makramah (formerly Summit Bank)"], ["KHYB", "Bank of Khyber"],
  ["BPUN", "Bank of Punjab"], ["DUIB", "Dubai Islamic Bank"], ["TMFB", "Easypaisa Bank"],
  ["FAYS", "Faysal Bank"], ["HABB", "Habib Bank (HBL)"], ["MPBL", "Habib Metropolitan Bank"],
  ["JSBL", "JS Bank"], ["MUCB", "MCB Bank"], ["MCIB", "MCB Islamic Bank"],
  ["MEZN", "Meezan Bank"], ["NBPA", "National Bank of Pakistan"], ["SAMB", "Samba Bank"],
  ["SAUD", "Silkbank"], ["SIND", "Sindh Bank"], ["SONE", "Soneri Bank"],
  ["SCBL", "Standard Chartered Bank"], ["UNIL", "United Bank (UBL)"]
];
var IBAN_EXTRA_BANKS = {
  "JCMA": "Mobilink Microfinance Bank (JazzCash)", "WMBL": "Mobilink Microfinance Bank (JazzCash)",
  "CITI": "Citibank", "DEUT": "Deutsche Bank", "BKCH": "Bank of China", "ICBK": "ICBC Pakistan",
  "ZTBL": "Zarai Taraqiati Bank", "NRSP": "NRSP Bank", "KHBL": "Khushhali Microfinance Bank",
  "FMFB": "HBL Microfinance Bank", "SADA": "SadaPay", "FWOM": "First Women Bank"
};
function ibanBankName(code){
  for (var i = 0; i < IBAN_BANKS.length; i++) if (IBAN_BANKS[i][0] === code) return IBAN_BANKS[i][1];
  return IBAN_EXTRA_BANKS[code] || null;
}
function ibanNumeric(s){
  var out = "";
  for (var i = 0; i < s.length; i++){
    var c = s.charAt(i);
    out += (c >= "A" && c <= "Z") ? String(c.charCodeAt(0) - 55) : c;
  }
  return out;
}
function ibanMod97(numStr){
  var r = 0;
  for (var i = 0; i < numStr.length; i++) r = (r * 10 + (numStr.charCodeAt(i) - 48)) % 97;
  return r;
}
function ibanFormat(iban){
  var parts = [];
  for (var i = 0; i < iban.length; i += 4) parts.push(iban.substr(i, 4));
  return parts.join(" ");
}
function ibanGenerate(code, account){
  var bban = code + ("0000000000000000" + account).slice(-16);
  var check = 98 - ibanMod97(ibanNumeric(bban + "PK00"));
  return "PK" + (check < 10 ? "0" + check : String(check)) + bban;
}
function ibanValidate(raw){
  var iban = String(raw || "").toUpperCase().replace(/[^A-Z0-9]/g, "");
  if (!iban) return { ok: false, msg: "Please paste an IBAN first." };
  if (iban.substr(0, 2) !== "PK") return { ok: false, msg: "This validator checks Pakistani IBANs, which start with PK." };
  if (iban.length !== 24) return { ok: false, msg: "A Pakistani IBAN has 24 characters. This one has " + iban.length + "." };
  if (!/^[0-9]{2}$/.test(iban.substr(2, 2)) || !/^[A-Z]{4}$/.test(iban.substr(4, 4)) || !/^[0-9]{16}$/.test(iban.substr(8))) {
    return { ok: false, msg: "The format is not a Pakistani IBAN: PK, 2 check digits, a 4-letter bank code and a 16-digit account number." };
  }
  var checkNum = parseInt(iban.substr(2, 2), 10);
  if (checkNum < 2 || checkNum > 98) {
    return { ok: false, msg: "The check digits after PK are outside the valid range (02 to 98), so this IBAN is not valid." };
  }
  if (ibanMod97(ibanNumeric(iban.substr(4) + iban.substr(0, 4))) !== 1) {
    return { ok: false, msg: "The check digits do not match, so this IBAN is not valid. A digit or letter is wrong somewhere." };
  }
  var code = iban.substr(4, 4);
  return { ok: true, iban: iban, bank: ibanBankName(code), code: code, account: iban.substr(8) };
}
function initIBAN(){
  var sel = $("ib-bank"); if (!sel) return;
  IBAN_BANKS.forEach(function(b){
    var o = el("option", b[1]); o.value = b[0]; sel.appendChild(o);
  });
  var acct = $("ib-account"), out = $("ib-result");
  acct.addEventListener("input", function(){
    var v = acct.value.replace(/\D/g, "");
    if (v !== acct.value) acct.value = v;
  });
  function showError(msg){ out.className = "result show"; out.textContent = ""; out.appendChild(el("p", msg)); }
  $("ib-go").addEventListener("click", function(){
    var code = sel.value, a = acct.value.trim();
    if (!code) { showError("Please select your bank first."); return; }
    if (!a) { showError("Please enter your account number."); return; }
    if (a.length > 16) { showError("Account numbers here can be up to 16 digits. This one has " + a.length + "."); return; }
    var iban = ibanGenerate(code, a);
    out.className = "result show"; out.textContent = "";
    out.appendChild(el("p", "Your IBAN (" + ibanBankName(code) + "):"));
    var p2 = el("p"); p2.appendChild(el("strong", ibanFormat(iban))); out.appendChild(p2);
    var copyBtn = el("button", "Copy IBAN"); copyBtn.type = "button"; copyBtn.className = "btn";
    copyBtn.addEventListener("click", function(){
      function done(){ copyBtn.textContent = "Copied"; setTimeout(function(){ copyBtn.textContent = "Copy IBAN"; }, 2000); }
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(iban).then(done, function(){ copyBtn.textContent = "Copy failed, select the IBAN above and copy it"; });
      else copyBtn.textContent = "Copy is not available here, select the IBAN above and copy it";
    });
    out.appendChild(copyBtn);
  });
  $("ib-clear").addEventListener("click", function(){
    sel.value = ""; acct.value = ""; out.className = "result"; out.textContent = "";
  });
  var vin = $("ib-check-input"), vout = $("ib-check-result");
  $("ib-check-go").addEventListener("click", function(){
    var r = ibanValidate(vin.value);
    vout.className = "result show"; vout.textContent = "";
    if (!r.ok) { vout.appendChild(el("p", r.msg)); return; }
    vout.appendChild(el("p", "Valid IBAN"));
    var p = el("p"); p.appendChild(el("strong", ibanFormat(r.iban))); vout.appendChild(p);
    vout.appendChild(el("p", r.bank ? ("Bank: " + r.bank + " (" + r.code + ")") : ("Bank code " + r.code + " is not in our list, but the IBAN itself is valid.")));
    vout.appendChild(el("p", "Account number: " + r.account));
  });
}

/* ============ 23. Background Remover ============ */
/* The passport maker's tested AI engine (removeBgSmart: BiRefNet with the
   imgly fallback) as a standalone tool, added 2026-12-08 on Mazeen's word:
   cutout at the photo's own proportions, transparent PNG or white/blue JPG. */
function initBgRemover(){
  if (!$("bg-go")) return;
  var preEl = $("bg-preload"), fileEl = $("bg-file"), modeEl = $("bg-mode");
  var status = $("bg-status"), out = $("bg-result");
  var lastCutout = null;
  function warm(){
    if (!preEl || smartCutout) return;
    if (!fileEl.files || !fileEl.files.length) return;
    preEl.style.display = "";
    if (!birefWarmPromise) preEl.textContent = "The AI is getting ready, the model is downloading in the background; pick your new background below meanwhile…";
    warmBiref(function(got, total){
      if (total > 1 && !smartCutout) preEl.textContent = "The AI is getting ready, model download: " + Math.round(100 * got / total) + "% (first time only)";
    });
    birefWarmPromise.then(function(){ if (!smartCutout) preEl.textContent = "AI is ready, your photo will now process right away."; });
  }
  fileEl.addEventListener("change", function(){ lastCutout = null; out.textContent = ""; warm(); });
  function renderResult(){
    if (!lastCutout) return;
    var mode = modeEl.value;
    var final = lastCutout;
    if (mode !== "transparent"){
      final = document.createElement("canvas");
      final.width = lastCutout.width; final.height = lastCutout.height;
      var fx = final.getContext("2d");
      fx.fillStyle = mode === "blue" ? PASSPORT_BLUE : "#ffffff";
      fx.fillRect(0, 0, final.width, final.height);
      fx.drawImage(lastCutout, 0, 0);
    }
    final.className = "preview";
    if (mode === "transparent") final.style.background = "repeating-conic-gradient(#d8d8d8 0% 25%, #ffffff 0% 50%) 0 0 / 18px 18px";
    out.textContent = "";
    out.appendChild(final);
    var isPng = mode === "transparent";
    canvasBlob(final, isPng ? "image/png" : "image/jpeg", 0.95).then(function(b){
      out.appendChild(el("p", final.width + " × " + final.height + " px, " + (isPng ? "transparent PNG" : (mode === "blue" ? "blue" : "white") + " background JPG")));
      out.appendChild(download(URL.createObjectURL(b), isPng ? "background-removed.png" : "background-removed.jpg"));
    });
  }
  if (modeEl) modeEl.addEventListener("change", renderResult);
  $("bg-go").addEventListener("click", async function(){
    var f = fileEl.files[0];
    out.textContent = ""; status.textContent = "";
    if (!f) { status.textContent = "Please choose a photo first."; return; }
    status.textContent = "Photo: " + f.name;
    try {
      var img = await fileToImage(f);
      status.textContent = "Removing the background with AI, the first time, the model downloads once (about 190 MB, Wi-Fi recommended), then every photo is instant…";
      try {
        lastCutout = await removeBgSmart(img, f.name + ":" + f.size + ":" + f.lastModified, status);
      } catch(e) {
        status.textContent = "Background removal could not run. It needs internet once, for the model download; please check your connection and try again.";
        return;
      }
      status.textContent = "";
      renderResult();
    } catch(e){ status.textContent = "That file could not be read as an image."; }
  });
}

/* Ctrl+K search (Phase 1, 2026-12-05): build-time index at /assets/search-index.json */
var SEARCH_INDEX = null, SEARCH_SEL = -1;
function sEsc(s){ return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
function searchRank(q, idx) {
  q = (q || "").toLowerCase().replace(/[^a-z0-9 ]/g, " ").replace(/\s+/g, " ").trim();
  if (!q) return [];
  var words = q.split(" "), out = [];
  for (var i = 0; i < idx.length; i++) {
    var it = idx[i], hay = (it.t + " " + it.d + " " + it.k).toLowerCase(), score = 0, ok = true;
    for (var w = 0; w < words.length; w++) {
      if (hay.indexOf(words[w]) < 0) { ok = false; break; }
      if (it.t.toLowerCase().indexOf(words[w]) === 0) score += 30;
      else if (it.t.toLowerCase().indexOf(words[w]) > 0) score += 20;
      else if (it.k.toLowerCase().indexOf(words[w]) >= 0) score += 12;
      else score += 6;
    }
    if (ok) out.push({ it: it, score: score });
  }
  out.sort(function(a, b){ return b.score - a.score; });
  return out.slice(0, 8).map(function(x){ return x.it; });
}
function initSearch() {
  var pal = $("search-palette"), input = $("search-input"), box = $("search-results");
  if (!pal || !input || !box) return;
  window.PTSearch = { rank: searchRank };
  function loadIndex(cb) {
    if (SEARCH_INDEX) { cb(); return; }
    fetch("/assets/search-index.json").then(function(r){ return r.json(); }).then(function(j){
      SEARCH_INDEX = j; cb();
    }).catch(function(){ box.innerHTML = '<p class="search-none">Search is unavailable right now. Try the homepage list instead.</p>'; });
  }
  function render() {
    if (!SEARCH_INDEX) { box.innerHTML = '<p class="search-none">Loading search...</p>'; return; }
    var res = searchRank(input.value, SEARCH_INDEX);
    SEARCH_SEL = res.length ? 0 : -1;
    if (!input.value.trim()) { box.innerHTML = '<p class="search-none">Type a tool name, try "passport", "zakat" or "pdf".</p>'; return; }
    if (!res.length) { box.innerHTML = '<p class="search-none">No tool matches that. Try a shorter word.</p>'; return; }
    box.innerHTML = res.map(function(it, i){
      return '<a class="search-hit' + (i === SEARCH_SEL ? ' sel' : '') + '" href="' + it.u + '"><span class="search-hit-t">' + sEsc(it.t) + '</span><span class="search-hit-d">' + sEsc(it.d) + '</span></a>';
    }).join("");
  }
  function openPal(){ pal.hidden = false; input.value = ""; render(); loadIndex(render); setTimeout(function(){ input.focus(); }, 0); }
  function closePal(){ pal.hidden = true; }
  document.addEventListener("keydown", function(e){
    if ((e.ctrlKey || e.metaKey) && (e.key === "k" || e.key === "K")) { e.preventDefault(); pal.hidden ? openPal() : closePal(); return; }
    if (pal.hidden) return;
    if (e.key === "Escape") { e.preventDefault(); closePal(); return; }
    if (e.key === "ArrowDown" || e.key === "ArrowUp") {
      e.preventDefault();
      var hits = box.querySelectorAll(".search-hit");
      if (!hits.length) return;
      SEARCH_SEL = e.key === "ArrowDown" ? (SEARCH_SEL + 1) % hits.length : (SEARCH_SEL - 1 + hits.length) % hits.length;
      for (var i = 0; i < hits.length; i++) hits[i].classList.toggle("sel", i === SEARCH_SEL);
      return;
    }
    if (e.key === "Enter") {
      var hits2 = box.querySelectorAll(".search-hit");
      if (hits2.length) { e.preventDefault(); window.location.href = hits2[Math.max(0, SEARCH_SEL)].getAttribute("href"); }
    }
  });
  input.addEventListener("input", render);
  pal.addEventListener("click", function(e){ if (e.target === pal) closePal(); });
  var triggers = document.querySelectorAll("[data-open-search]");
  for (var t = 0; t < triggers.length; t++) {
    triggers[t].addEventListener("click", function(e){ e.preventDefault(); openPal(); });
  }
}

document.addEventListener("DOMContentLoaded", function(){
  initBijli(); initArea(); initTax(); initMdcat(); initZakat();
  initCompress(); initPassport(); initConvert();
  initMerge(); initSplit(); initJpgPdf(); initPdfEditor(); initAge(); initPetrolStrip(); initPetrol();
  initWhatsapp(); initInvoice(); initEmailSig(); initCampaignLink(); initMeetingOverlap(); initCV(); initSearch(); initIBAN(); initBgRemover(); initGazette();
  if (window.initWedding) initWedding();
  if (window.initRamadan) initRamadan();
  if (window.initEid) initEid();
});





/* ---------- 24. Gazette Searcher ---------- */
var GZ_RELAY = "https://gazette-relay.sufyanbarret.workers.dev/?url=";
var GZ_BOARDS = [
  { board: "BISE Lahore", items: [
    { label: "SSC (Matric), 2nd Annual 2026", url: "https://result-data.biselahore.com/__Result_S26_10/gazette.pdf", size: "12.3 MB" }
  ] },
  { board: "BISE Faisalabad", items: [] },
  { board: "BISE Rawalpindi", items: [] },
  { board: "BISE Multan", items: [] },
  { board: "BISE Gujranwala", items: [] },
  { board: "BISE Bahawalpur", items: [] },
  { board: "BISE Sargodha", items: [] },
  { board: "BISE Sahiwal", items: [] },
  { board: "BISE Dera Ghazi Khan", items: [] }
];
var GZ = { records: [], loading: false, ready: false, title: "" };
var GZ_VARIANTS = { MOHAMMAD: "MUHAMMAD", MOHAMMED: "MUHAMMAD", MUHAMMED: "MUHAMMAD", MOHAMED: "MUHAMMAD", MUHAMAD: "MUHAMMAD", AHMED: "AHMAD", HUSAIN: "HUSSAIN", SAYED: "SYED", FATMA: "FATIMA", ZEHRA: "ZAHRA" };
function gzNorm(s) { return (s || "").toUpperCase().replace(/[^A-Z0-9 ]/g, " ").replace(/\s+/g, " ").trim(); }
function gzCanonTok(t) { return GZ_VARIANTS[t] || t; }
function gzTokens(s) { var n = gzNorm(s); return n ? n.split(" ").map(gzCanonTok) : []; }
function gzTokMatch(q, t) { return t === q || (q.length >= 3 && t.indexOf(q) === 0); }
function gzAllMatch(qtoks, rtoks) {
  for (var i = 0; i < qtoks.length; i++) {
    var ok = false;
    for (var j = 0; j < rtoks.length; j++) { if (gzTokMatch(qtoks[i], rtoks[j])) { ok = true; break; } }
    if (!ok) return false;
  }
  return true;
}
var GZ_SUBJ = { PHYI: 1, PHYII: 1, CHMI: 1, CHMII: 1, BIOI: 1, BIOII: 1, MATHI: 1, MATHII: 1, ENGI: 1, ENGII: 1, URDI: 1, URDII: 1, ISLI: 1, ISLII: 1, PSI: 1, PSII: 1 };
function gzIsResultStart(tok, seenName) {
  if (tok === "PASS" || tok === "FAIL" || tok === "ABSENT" || tok === "CANCELLED" || tok === "RL" || tok === "UMC") return true;
  if (seenName && /^\d{3,4}$/.test(tok)) return true;
  if (GZ_SUBJ[tok]) return true;
  return false;
}
function gzMakeRecord(roll, lines) {
  var toks = lines[0].split(/\s+/).slice(1);
  var nameToks = [], resultToks = [], dob = "", i, t;
  for (i = 0; i < toks.length; i++) {
    t = toks[i];
    if (/^\d{1,2}\/\d{1,2}\/\d{2,4}$/.test(t)) { dob = t; resultToks = toks.slice(i + 1); break; }
    if (gzIsResultStart(t, nameToks.length > 0)) { resultToks = toks.slice(i); break; }
    nameToks.push(t);
  }
  var name = nameToks.join(" ");
  var restLines = lines.slice(1);
  if (!name && restLines.length) { name = restLines[0]; restLines = restLines.slice(1); }
  var result = (resultToks.join(" ") + " " + restLines.join(" ")).replace(/\s+/g, " ").trim();
  var hay = (name + " " + (lines[1] || "")).trim();
  return { roll: roll, name: name, dob: dob, result: result, ntoks: gzTokens(name), htoks: gzTokens(hay) };
}
function gzParsePage(items, state) {
  var anchors = [];
  items.forEach(function (it) { if (/^ROLL\s*NO$/i.test(it.str.trim()) || /^ROLL$/i.test(it.str.trim())) anchors.push(it.x); });
  anchors.sort(function (a, b) { return a - b; });
  var cols = [];
  anchors.forEach(function (x) { if (!cols.length || x - cols[cols.length - 1] > 20) cols.push(x); });
  if (cols.length) state.cols = cols;
  if (!state.cols || !state.cols.length) return;
  state.cols.forEach(function (anchorX, ci) {
    var colItems = items.filter(function (it) {
      var c = 0;
      for (var k = 0; k < state.cols.length; k++) { if (it.x >= state.cols[k] - 5) c = k; }
      return c === ci;
    });
    var linesMap = {};
    colItems.forEach(function (it) { var k = Math.round(it.y / 3); (linesMap[k] = linesMap[k] || []).push(it); });
    var keys = Object.keys(linesMap).map(Number).sort(function (a, b) { return b - a; });
    var lines = keys.map(function (k) {
      return linesMap[k].sort(function (p, q) { return p.x - q.x; }).map(function (it) { return it.str; }).join(" ").replace(/\s+/g, " ").trim();
    }).filter(function (ln) { return ln && !/^Page \d+$/i.test(ln); });
    var cur = null;
    lines.forEach(function (ln) {
      var m = ln.match(/^(\d{5,7})\s+(.*)$/) || ln.match(/^(\d{5,7})$/);
      if (m && !/^\d{5,7}$/.test((m[2] || "").split(/\s+/)[0] || "")) {
        if (cur) state.records.push(gzMakeRecord(cur.roll, cur.lines));
        cur = { roll: m[1], lines: [ln] };
      }
      else if (cur) { cur.lines.push(ln); }
    });
    if (cur) state.records.push(gzMakeRecord(cur.roll, cur.lines));
  });
}
function gzSetBar(bar, pct) { if (bar) bar.style.width = Math.max(0, Math.min(100, pct)) + "%"; }
function gzStatus(msg) { var s = $("gz-status"); if (s) s.textContent = msg; }
function gzFetchBuffer(url, label, timeoutMs) {
  var ctrl = null, timer = null, opts = {};
  if (timeoutMs && typeof AbortController !== "undefined") {
    ctrl = new AbortController(); opts.signal = ctrl.signal;
    timer = setTimeout(function () { ctrl.abort(); }, timeoutMs);
  }
  var p = fetch(url, opts).then(function (res) {
    if (!res.ok) throw new Error("board server " + res.status);
    var total = parseInt(res.headers.get("Content-Length") || "0", 10);
    if (!res.body || typeof res.body.getReader !== "function") return res.arrayBuffer();
    var reader = res.body.getReader();
    var chunks = [], got = 0;
    function pump() {
      return reader.read().then(function (r) {
        if (r.done) {
          var buf = new Uint8Array(got), off = 0;
          chunks.forEach(function (ch) { buf.set(ch, off); off += ch.length; });
          return buf.buffer;
        }
        chunks.push(r.value); got += r.value.length;
        var b1el = $("gz-bar1"); if (b1el && b1el.className) b1el.className = "";
        var l1 = $("gz-loadlabel");
        if (l1) l1.textContent = "Downloading " + label + ": " + (got / 1048576).toFixed(1) + " MB" + (total ? " of " + (total / 1048576).toFixed(1) + " MB (" + Math.round(got * 100 / total) + "%)" : "");
        gzSetBar($("gz-bar1"), total ? got * 100 / total : 0);
        return pump();
      });
    }
    return pump();
  });
  if (timer) { var clearT = function () { clearTimeout(timer); }; p.then(clearT, clearT); }
  return p;
}
function gzReadBuffer(buf) {
  return loadPdfJs().then(function (pdfjs) {
    return pdfjs.getDocument({ data: buf }).promise.then(function (pdf) {
      var state = { cols: null, records: [] };
      var n = pdf.numPages, p = 1;
      var l2 = $("gz-loadlabel2");
      function step() {
        if (p > n) return state.records;
        return pdf.getPage(p).then(function (page) {
          return page.getTextContent().then(function (tc) {
            var items = tc.items.map(function (it) { return { str: it.str, x: it.transform[4], y: it.transform[5] }; });
            gzParsePage(items, state);
            if (l2) l2.textContent = "Reading the gazette: page " + p + " of " + n;
            gzSetBar($("gz-bar2"), p * 100 / n);
            p++;
            if (p % 20 === 0) return new Promise(function (res) { setTimeout(function () { res(step()); }, 0); });
            return step();
          });
        });
      }
      return step();
    });
  });
}
function gzFinish(records, label) {
  GZ.records = records; GZ.ready = true; GZ.loading = false; GZ.title = label;
  gzResetButtons();
  var fb1 = $("gz-bar1"); if (fb1) fb1.className = "";
  gzSetBar($("gz-bar1"), 100); gzSetBar($("gz-bar2"), 100);
  gzStatus("Gazette ready: " + records.length.toLocaleString("en-US") + " students found. Type a name or a roll number to search.");
  var sb = $("gz-searchbox"); if (sb) sb.hidden = false;
  gzSearch();
}
function gzResetButtons() {
  var btns = document.querySelectorAll(".gz-live-btn");
  for (var i = 0; i < btns.length; i++) {
    btns[i].disabled = false;
    if (btns[i].getAttribute("data-label")) btns[i].textContent = btns[i].getAttribute("data-label");
  }
}
function gzShowFallback(item, board) {
  var box = $("gz-fallback"); if (!box) return;
  var t = $("gz-fallback-text");
  if (t) t.textContent = GZ_RELAY
    ? "The gazette could not be loaded just now. Please tap the button again to retry."
    : "One-tap loading for " + board + " is being switched on and will be ready very soon.";
  box.hidden = false;
  if (box.scrollIntoView) box.scrollIntoView({ behavior: "smooth", block: "start" });
}
function gzStartLoad() {
  GZ.loading = true; GZ.ready = false;
  var lb = $("gz-loadbox");
  if (lb) { lb.hidden = false; if (lb.scrollIntoView) lb.scrollIntoView({ behavior: "smooth", block: "start" }); }
  gzSetBar($("gz-bar1"), 0); gzSetBar($("gz-bar2"), 0);
  var fb = $("gz-fallback"); if (fb) fb.hidden = true;
}
function gzLoadUrl(item, board) {
  if (GZ.loading) return;
  var label = board + ", " + item.label;
  gzStartLoad();
  var l1 = $("gz-loadlabel"); if (l1) l1.textContent = "Downloading " + label + "...";
  gzStatus("Contacting the board server...");
  var b1 = $("gz-bar1"); if (b1) b1.className = "gz-ind";
  var attempt = GZ_RELAY
    ? gzFetchBuffer(GZ_RELAY + encodeURIComponent(item.url), label, 0)
    : gzFetchBuffer(item.url, label, 12000);
  attempt
    .then(function (buf) { return gzReadBuffer(buf); })
    .then(function (recs) { gzFinish(recs, label); })
    .catch(function () {
      GZ.loading = false; gzResetButtons();
      var bb = $("gz-bar1"); if (bb) { bb.className = ""; gzSetBar(bb, 0); }
      gzStatus(GZ_RELAY ? "The gazette could not be loaded." : "One-tap loading for this gazette is being switched on.");
      gzShowFallback(item, board);
    });
}
function gzLoadFile(file) {
  if (GZ.loading) return;
  gzStartLoad();
  var l1 = $("gz-loadlabel");
  if (l1) l1.textContent = "File selected: " + file.name + " (" + (file.size / 1048576).toFixed(1) + " MB)";
  gzSetBar($("gz-bar1"), 100);
  file.arrayBuffer()
    .then(function (buf) { return gzReadBuffer(buf); })
    .then(function (recs) { gzFinish(recs, file.name); })
    .catch(function () { GZ.loading = false; gzResetButtons(); gzStatus("That file could not be read as a PDF gazette. Please pick the official gazette PDF."); });
}
function gzSearch() {
  var box = $("gz-results"); if (!box) return;
  box.textContent = "";
  if (!GZ.ready) return;
  var nameQ = gzTokens($("gz-name").value);
  var fatherQ = gzTokens($("gz-father").value);
  var rollQ = ($("gz-roll").value || "").replace(/\D/g, "");
  if (!nameQ.length && !rollQ) { box.appendChild(el("p", "Type a name or a roll number above.")); return; }
  var hits = [], total = 0;
  for (var i = 0; i < GZ.records.length; i++) {
    var r = GZ.records[i];
    if (rollQ && r.roll.indexOf(rollQ) !== 0) continue;
    if (nameQ.length && !gzAllMatch(nameQ, r.ntoks)) continue;
    if (fatherQ.length && !gzAllMatch(fatherQ, r.htoks)) continue;
    total++;
    if (hits.length < 60) hits.push(r);
  }
  box.appendChild(el("p", total === 0 ? "No match found. Check the spelling, or try again without the father's name." : total + (total === 1 ? " student" : " students") + " found" + (total > 60 ? ", showing the first 60" : "") + ":"));
  hits.forEach(function (r) {
    var d = el("div");
    d.style.cssText = "border:2px solid var(--ink);background:#fff;padding:10px 12px;margin:8px 0";
    var s = document.createElement("strong"); s.textContent = "Roll No " + r.roll;
    d.appendChild(s);
    if (r.name) { d.appendChild(document.createElement("br")); d.appendChild(document.createTextNode(r.name)); }
    if (r.dob) { d.appendChild(document.createElement("br")); d.appendChild(document.createTextNode("Date of birth: " + r.dob)); }
    if (r.result) { d.appendChild(document.createElement("br")); d.appendChild(document.createTextNode(r.result)); }
    box.appendChild(d);
  });
}
function initGazette() {
  var boardsBox = $("gz-boards"); if (!boardsBox) return;
  var pendingBox = $("gz-pending");
  GZ_BOARDS.forEach(function (b) {
    if (!b.items.length) {
      if (pendingBox) {
        var row = el("div");
        row.className = "gz-pending-row";
        var st = document.createElement("strong"); st.textContent = b.board;
        row.appendChild(st);
        row.appendChild(document.createTextNode(" · The gazette will be added here when the board publishes it in the next result wave."));
        pendingBox.appendChild(row);
      }
      return;
    }
    b.items.forEach(function (item) {
      var label = "Load: " + b.board + " · " + item.label + (item.size ? " (" + item.size + ")" : "");
      var btn = el("button", label);
      btn.type = "button"; btn.className = "gz-live-btn";
      btn.setAttribute("data-label", label);
      btn.addEventListener("click", function () {
        if (GZ.loading) return;
        var btns = document.querySelectorAll(".gz-live-btn");
        for (var i = 0; i < btns.length; i++) btns[i].disabled = true;
        btn.textContent = "Loading, please wait...";
        gzLoadUrl(item, b.board);
      });
      boardsBox.appendChild(btn);
    });
  });
  ["gz-file"].forEach(function (fid) {
    var f = $(fid);
    if (f) f.addEventListener("change", function () { if (f.files && f.files[0]) gzLoadFile(f.files[0]); });
  });
  ["gz-name", "gz-father", "gz-roll"].forEach(function (id) {
    var inp = $(id); if (!inp) return;
    var t;
    inp.addEventListener("input", function () { clearTimeout(t); t = setTimeout(gzSearch, 180); });
  });
}
