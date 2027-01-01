#!/usr/bin/env python3
"""PakToolkit static site generator.
Reads seo-meta.csv (verbatim titles/meta/H1/schema per URL) + content.py,
renders all 22 launch pages into dist/. Run: python3 build.py
Source files live alongside this script; dist/ is pure output."""
import csv, json, os, re, shutil, html

HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(HERE, "dist")
BASE = "https://paktoolkit.top"
import sys
sys.path.insert(0, HERE)
from content import CATEGORIES, TOOLS, HOME_FAQS, TRUST

# --- CSS/JS minification (audit fix 4, 2026-11-20) -------------------------
# Vendored single-file minifiers (rjsmin / rcssmin, pure Python) live in
# vendor/ so the Netlify build needs no pip installs. Any failure falls
# back to copying the file unminified, minification must never break
# the build or the site.
sys.path.insert(0, os.path.join(HERE, "vendor"))
try:
    import rjsmin as _rjsmin, rcssmin as _rcssmin
    def _min_js(text): return _rjsmin.jsmin(text)
    def _min_css(text): return _rcssmin.cssmin(text)
except Exception:
    def _min_js(text): return text
    def _min_css(text): return text

def copy_asset(src, dst):
    """Copy a CSS/JS asset into dist, minified; raw copy on any error."""
    try:
        with open(src, encoding="utf-8") as f:
            text = f.read()
        out = _min_css(text) if src.endswith(".css") else _min_js(text)
    except Exception:
        shutil.copy(src, dst)
        return
    with open(dst, "w", encoding="utf-8") as f:
        f.write(out)

PRIORITY = {"/": "1.0"}

def load_meta():
    rows = {}
    with open(os.path.join(HERE, "seo-meta.csv"), newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if "[BATCH 2]" in row["primary_keyword"]:
                continue  # Batch 2 pages are not part of the launch build
            url = row["url"]
            path = url[len(BASE):] or "/"
            rows[path] = row
    return rows

META = load_meta()

def esc(s): return html.escape(s, quote=True)

def ld(obj):
    return '<script type="application/ld+json">\n' + json.dumps(obj, indent=2, ensure_ascii=False) + "\n</script>"

def schema_for(path, row, extra=None):
    types = [t.strip() for t in row["schema_types"].split(",")]
    out = []
    url = row["url"]
    if "WebSite" in types:
        out.append(ld({"@context": "https://schema.org", "@type": "WebSite", "name": "PakToolkit", "url": BASE + "/"}))
        out.append(ld({"@context": "https://schema.org", "@type": "Organization", "name": "PakToolkit",
                       "url": BASE + "/", "logo": BASE + "/assets/icon-192.png",
                       "description": "Free online tools for Pakistan, calculators, image and PDF tools that run in your browser."}))
    if "WebApplication" in types:
        slug = path.strip("/")
        tool = TOOLS[slug]
        out.append(ld({"@context": "https://schema.org", "@type": "WebApplication", "name": row["h1"], "url": url,
                       "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any, browser",
                       "browserRequirements": "Requires JavaScript", "inLanguage": "en",
                       "isAccessibleForFree": True,
                       "offers": {"@type": "Offer", "price": 0, "priceCurrency": "PKR"},
                       "description": row["meta_description"]}))
        crumbs = [{"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
                  {"@type": "ListItem", "position": 2, "name": CATEGORIES[tool["cat"]]["name"], "item": BASE + "/" + tool["cat"] + "/"},
                  {"@type": "ListItem", "position": 3, "name": tool["name"], "item": url}]
        out.append(ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": crumbs}))
        if "FAQPage" in types:
            faqs = tool["faqs"]
            out.append(ld({"@context": "https://schema.org", "@type": "FAQPage",
                           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}))
        if tool.get("steps"):
            out.append(ld({"@context": "https://schema.org", "@type": "HowTo", "name": "How to use " + tool["name"],
                           "step": [{"@type": "HowToStep", "position": i + 1, "text": s} for i, s in enumerate(tool["steps"])]}))
    if "ItemList" in types:
        if path == "/tools/":
            # Directory page: the ItemList is every tool, category by category.
            items = []
            pos = 1
            for _cslug, _cat in CATEGORIES.items():
                for _slug in _cat["tools"]:
                    items.append({"@type": "ListItem", "position": pos, "name": TOOLS[_slug]["name"], "url": BASE + "/" + _slug + "/"})
                    pos += 1
            out.append(ld({"@context": "https://schema.org", "@type": "ItemList", "name": row["h1"], "itemListElement": items}))
        else:
            cat = CATEGORIES[path.strip("/")]
            items = []
            for i, slug in enumerate(cat["tools"], 1):
                items.append({"@type": "ListItem", "position": i, "name": TOOLS[slug]["name"], "url": BASE + "/" + slug + "/"})
            out.append(ld({"@context": "https://schema.org", "@type": "ItemList", "name": row["h1"], "itemListElement": items}))
    if "FAQPage" in types and "WebApplication" not in types:
        if path == "/":
            faqs = HOME_FAQS
        else:
            faqs = CATEGORIES.get(path.strip("/"), {}).get("faqs", [])
        if faqs:
            out.append(ld({"@context": "https://schema.org", "@type": "FAQPage",
                           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}))
    if "BreadcrumbList" in types and "WebApplication" not in types:
        name = row["h1"]
        out.append(ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": name, "item": url}]}))
    return "\n".join(out)

def head(row, path):
    title, desc, url = row["title"], row["meta_description"], row["url"]
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<!-- Google Analytics loads only after cookie Accept (see consent bar in footer) -->
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{esc(url)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="PakToolkit">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{esc(url)}">
<meta property="og:image" content="{BASE}/assets/og-image.jpg">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{BASE}/assets/og-image.jpg">
<meta name="theme-color" content="#0B5136">
<meta name="p:domain_verify" content="7ae647abf07bf072976110be1bf1a763"/>
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="192x192" href="/assets/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="stylesheet" href="/assets/style.css">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@700;800;900&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
{schema_for(path, row)}
</head>"""

HEADER = """<header class="site"><div class="wrap header-in">
<a class="logo" href="/"><img class="logo-mark" src="/assets/logo-mark.png" alt="PakToolkit logo" width="38" height="38"><span class="logo-text">Pak<span>Toolkit</span></span></a>
<nav class="mainnav">
<a href="/pakistan-calculators/">Pakistan Calculators</a>
<a href="/image-tools/">Image Tools</a>
<a href="/pdf-tools/">PDF Tools</a>
<a href="/everyday-calculators/">Work Tools</a>
<a href="/urdu-ai-tools/">Urdu AI Tools</a>
<a href="/about/">About</a>
<a href="/tools/">All Tools</a>
<button class="nav-search" type="button" data-open-search aria-label="Search tools">🔍 Search <span class="search-kbd">Ctrl K</span></button>
</nav></div></header>"""

TABS = [("home", "/", "🏠", "Home"), ("calc", "/pakistan-calculators/", "🧮", "Calc"),
        ("image", "/image-tools/", "🖼️", "Image"), ("pdf", "/pdf-tools/", "📄", "PDF"),
        ("about", "/about/", "👤", "About"), ("search", "#search", "🔍", "Search")]
TAB_FOR_CAT = {"pakistan-calculators": "calc", "everyday-calculators": "calc",
               "image-tools": "image", "pdf-tools": "pdf", "cards-invitations": "",
               "urdu-ai-tools": "", "ai-prompts": ""}

def tabbar(active):
    parts = []
    for key, href, icon, label in TABS:
        if key == "search":
            parts.append(f'<a href="#search" data-open-search><span class="ic">{icon}</span>{label}</a>')
        else:
            parts.append(f'<a href="{href}"{" class=\"on\"" if key == active else ""}><span class="ic">{icon}</span>{label}</a>')
    return f'<nav class="tabbar">{"".join(parts)}</nav>'

def footer(active="", extra=""):
    return """<footer class="site"><div class="wrap">
<p><strong>PakToolkit</strong>, free online tools for Pakistan. Tools run in your browser and your files are not uploaded to PakToolkit; see our <a href="/privacy-policy/">Privacy Policy</a> for the few exceptions.</p>
<p><a href="/about/">About</a> <a href="/contact/">Contact</a> <a href="/privacy-policy/">Privacy Policy</a> <a href="/cookie-policy/">Cookie Policy</a> <a href="/terms/">Terms of Use</a> <a href="/disclaimer/">Disclaimer</a> <button type="button" class="cookie-settings" id="cookieSettings">Cookie settings</button></p>
<p>Our other projects: <a href="https://mrjobs.top/">MrJobs, Jobs in Pakistan</a> · <a href="https://kitaabcha.blogspot.com/">Kitaabcha, Urdu Film Reviews</a></p>
<p><a href="/pakistan-calculators/">Pakistan Calculators</a> <a href="/image-tools/">Image Tools</a> <a href="/pdf-tools/">PDF Tools</a> <a href="/everyday-calculators/">Work &amp; Business Tools</a> <a href="/cards-invitations/">Cards &amp; Invitations</a> <a href="/urdu-ai-tools/">Urdu AI Tools</a> <a href="/ai-prompts/">AI Prompts</a></p>
</div></footer>
""" + tabbar(active) + """
<script src="/assets/tools.js" defer></script>
""" + extra + """
<div id="cookiebar" class="cookiebar" role="dialog" aria-label="Cookie consent" hidden><p>We use Google Analytics cookies to count visits. Accept to allow them, or reject and only essential storage will be used. <a href="/privacy-policy/">Privacy Policy</a></p><div class="cookie-btns"><button id="cookieReject" type="button">Reject</button><button id="cookieAccept" type="button">Accept</button></div></div>
<script>(function(){
var KEY="pt-cookie-consent",GA_ID="G-DLES5DCSJN",loaded=false;
var bar=document.getElementById("cookiebar");
function loadGA(){
  if(loaded)return;loaded=true;
  window["ga-disable-"+GA_ID]=false;
  window.dataLayer=window.dataLayer||[];
  window.gtag=window.gtag||function(){window.dataLayer.push(arguments);};
  var sc=document.createElement("script");sc.async=true;
  sc.src="https://www.googletagmanager.com/gtag/js?id="+GA_ID;
  document.head.appendChild(sc);
  window.gtag("js",new Date());window.gtag("config",GA_ID);
}
function clearGA(){
  window["ga-disable-"+GA_ID]=true;
  document.cookie.split(";").forEach(function(c){
    var name=c.split("=")[0].trim();
    if(name.indexOf("_ga")===0){
      document.cookie=name+"=; Max-Age=0; path=/";
      document.cookie=name+"=; Max-Age=0; path=/; domain="+location.hostname;
      document.cookie=name+"=; Max-Age=0; path=/; domain=."+location.hostname;
    }
  });
}
function apply(choice){
  if(choice==="accepted"){loadGA();}else{clearGA();}
  if(bar)bar.hidden=true;
}
function save(choice){try{localStorage.setItem(KEY,choice);}catch(e){}apply(choice);}
var a=document.getElementById("cookieAccept"),r=document.getElementById("cookieReject"),set=document.getElementById("cookieSettings");
if(a)a.addEventListener("click",function(){save("accepted");});
if(r)r.addEventListener("click",function(){save("rejected");});
if(set)set.addEventListener("click",function(){if(bar){bar.hidden=false;}});
var saved=null;try{saved=localStorage.getItem(KEY);}catch(e){}
if(saved==="accepted"||saved==="rejected"){apply(saved);}else if(bar){bar.hidden=false;}
})();</script>
<div class="search-palette" id="search-palette" hidden role="dialog" aria-label="Search tools">
<div class="search-box">
<input id="search-input" type="search" placeholder="Search tools, try 'passport' or 'zakat'" aria-label="Search tools" autocomplete="off">
<div id="search-results" role="listbox" aria-label="Results"></div>
<p class="search-hint">Up and down to move, Enter to open, Esc to close</p>
</div>
</div>
</body></html>"""

def card(slug, level=3):
    t = TOOLS[slug]
    search = esc(t["name"] + " " + t["blurb"])
    return f'<a class="card tool-card" data-search="{search}" href="/{slug}/"><h{level}>{esc(t["name"])}</h{level}><p>{esc(t["blurb"])}</p></a>'

def faq_html(faqs):
    parts = []
    for q, a in faqs:
        parts.append(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>")
    return "\n".join(parts)

TOPICAL = {
    "pdf-editor": ["merge-pdf", "jpg-to-pdf", "split-pdf", "image-compressor-to-kb"],
    "image-compressor-to-kb": ["passport-size-photo-maker", "merge-pdf", "jpg-to-pdf"],
    "merge-pdf": ["pdf-editor", "jpg-to-pdf", "split-pdf", "image-compressor-to-kb"],
    "jpg-to-pdf": ["pdf-editor", "merge-pdf", "split-pdf", "image-compressor-to-kb"],
    "split-pdf": ["merge-pdf", "jpg-to-pdf"],
    "passport-size-photo-maker": ["image-compressor-to-kb", "cv-maker", "image-converter"],
    "cv-maker": ["passport-size-photo-maker", "image-compressor-to-kb"],
}

def related(slug):
    tool = TOOLS[slug]
    order = list(TOOLS)
    k = order.index(slug)
    rot = order[k + 1:] + order[:k]
    picked = [s for s in TOPICAL.get(slug, []) if s in TOOLS and s != slug]
    same = [s for s in rot if TOOLS[s]["cat"] == tool["cat"] and s not in picked]
    rest = [s for s in rot if TOOLS[s]["cat"] != tool["cat"] and s not in picked]
    return (picked + same + rest)[:6]

UPDATED_NOTES = {
    "bijli-bill-calculator": '<p class="note">Last updated: 2026. Tariff source: DISCO tariff under S.R.O. 279(I)/2026 (NEPRA). Rates are editable on the page, and your DISCO bill is always final.</p>',
    "salary-tax-calculator-pakistan": '<p class="note">Last updated: November 2026. Source: FBR Circular No. 02 of 2026-27, salaried income tax slabs under the Finance Act 2026.</p>',
    "mdcat-aggregate-calculator": '<p class="note">Last updated: 2026. Formula source: the standard MDCAT aggregate weightage, Matric 10%, FSc 40%, MDCAT 50%.</p>',
    "marla-kanal-converter": '<p class="note">Last updated: 2026. Units: standard Punjab land measurement, 1 Marla = 272.25 sq ft; 1 Kanal = 20 Marla = 5,445 sq ft.</p>',
    "zakat-calculator": '<p class="note">Last updated: January 2027. Nisab source: Ministry of Poverty Alleviation and Social Safety notification for 1447 AH, Rs 503,529, the value of 52.5 tola silver. The 1448 AH nisab for Ramadan 2027 will be added when it is notified.</p>',
}

INT_NOTES = {
    "cv-maker": '<p class="note">Need a photo for your CV? Make a correct <a href="/passport-size-photo-maker/">passport size photo</a> free with our photo maker, then add it here.</p>',
    "image-converter": '<p class="note">Converting a photo for an application form? If it also has to be passport size, make the <a href="/passport-size-photo-maker/">passport size photo</a> first, then convert it here.</p>',
}

CROSS_NOTES = {
    "passport-size-photo-maker": '<p class="note">Applying for a job? A correct-size photo is only step one, see today\'s vacancies across Pakistan on <a href="https://mrjobs.top/">MrJobs</a>, our sister project for job seekers.</p>',
    "image-compressor-to-kb": '<p class="note">Making a photo or document small enough for an online job application? If the form also needs the photo itself in passport size, start with our <a href="/passport-size-photo-maker/">passport size photo maker</a>. When everything is ready, see today\'s vacancies across Pakistan on <a href="https://mrjobs.top/">MrJobs</a>, our sister project for job seekers.</p>',
}

# Body links from the internal-link naqsha (Hissa 2, PakToolkit, 2026-12-05).
# Each note sits in the tool page body, after "How it works", with the exact
# anchors from the naqsha. Hub pages get their links from HUB_LINKS.
BODY_LINKS = {
    # Item 1: AI cluster children -> urdu-ai-tools hub
    "urdu-voice-typing": '<p class="note">Prefer speaking to typing? This is one of our <a href="/urdu-ai-tools/">Urdu AI tools</a>, alongside AI prompt packs for cards and photos.</p>',
    "80s-lollywood-photo-prompt": '<p class="note">Love this look? See all our <a href="/urdu-ai-tools/">Urdu AI tools</a> for more photo and card prompts.</p>',
    "90s-lollywood-poster-prompt": '<p class="note">More retro looks live in our <a href="/urdu-ai-tools/">Urdu AI tools</a> collection, photo and card prompts included.</p>',
    "70s-studio-portrait-prompt": '<p class="note">See the full <a href="/urdu-ai-tools/">Urdu AI tools</a> collection for more studio and film-style prompts.</p>',
    "vhs-photo-prompt": '<p class="note">More retro photo prompts are in our <a href="/urdu-ai-tools/">Urdu AI tools</a> collection.</p>',
    "classic-film-scene-prompt": '<p class="note">Browse all our <a href="/urdu-ai-tools/">Urdu AI tools</a> for more film and photo prompts.</p>',
    "baraat-card-prompt": '<p class="note">This prompt is part of our <a href="/urdu-ai-tools/">Urdu AI tools</a>. See the full collection for more wedding card prompts.</p>',
    "walima-card-prompt": '<p class="note">This prompt is part of our <a href="/urdu-ai-tools/">Urdu AI tools</a>. See the full collection for more wedding card prompts.</p>',
    "save-the-date-card-prompt": '<p class="note">This prompt is part of our <a href="/urdu-ai-tools/">Urdu AI tools</a>. See the full collection for more wedding card prompts.</p>',
    # Items 2-4: image triangle
    "passport-size-photo-maker": '<p class="note">Need it smaller for an upload? <a href="/image-compressor-to-kb/">Compress your photo to 20 KB</a> for online forms, or <a href="/image-converter/">convert your photo to JPG or PNG</a> first. Just need the background removed, without the passport crop? Use the <a href="/background-remover/">background remover</a>.</p>',
    "background-remover": '<p class="note">Making a passport or CNIC photo? The <a href="/passport-size-photo-maker/">passport size photo maker</a> uses this same AI, then crops to the official 35 × 45 mm size and can make a print sheet.</p>',
    "image-compressor-to-kb": '<p class="note">Need the photo itself in passport size? <a href="/passport-size-photo-maker/">Make a passport size photo online</a> first, then compress it here.</p>',
    "image-converter": '<p class="note">Need it in passport size? Use our <a href="/passport-size-photo-maker/">passport size photo maker</a> first, then convert it here.</p>',
    # Items 5-8: money cluster
    "bijli-bill-calculator": "<p class=\"note\">Fuel is the other monthly bill: check <a href=\"/petrol-prices/\">today's petrol price in Pakistan</a> alongside your bijli estimate.</p>",
    "salary-tax-calculator-pakistan": "<p class=\"note\">Planning the month? Check the <a href=\"/petrol-prices/\">petrol price in Pakistan today</a>, and <a href=\"/zakat-calculator/\">calculate your zakat</a> if the year has turned. Need the IBAN of your salary account? <a href=\"/iban-generator/\">Generate your Pakistani IBAN</a> from the account number.</p>",
    "zakat-calculator": '<p class="note">Zakat done? Check your <a href="/salary-tax-calculator-pakistan/">salary tax calculator 2026-27</a> to see what the year costs in tax too.</p>',
    "petrol-prices": '<p class="note">Fuel is only one monthly cost: <a href="/bijli-bill-calculator/">estimate your bijli bill</a> for the same month.</p>',
    # Items 10, 12: seasonal cluster
    "eid-card-maker": '<p class="note">Before Eid, plan the month with our <a href="/ramadan-calendar-maker/">Ramadan calendar with sehri and iftar times</a>.</p>',
    "ramadan-calendar-maker": '<p class="note">When Ramadan ends, <a href="/eid-card-maker/">make an Eid card with your name</a> to share with family.</p>',
    "wedding-invitation-maker": '<p class="note">Making cards for the whole wedding? Try our <a href="/nikah-card-prompt/">Nikah card</a> and <a href="/mehndi-card-prompt/">Mehndi card</a> prompts to design matching cards with AI.</p>',
    "nikah-card-prompt": '<p class="note">This prompt is part of our <a href="/urdu-ai-tools/">Urdu AI tools</a>. Turn the card into a full invitation with our <a href="/wedding-invitation-maker/">wedding invitation maker</a>.</p>',
    "mehndi-card-prompt": '<p class="note">This prompt is part of our <a href="/urdu-ai-tools/">Urdu AI tools</a>. Turn the card into a full invitation with our <a href="/wedding-invitation-maker/">wedding invitation maker</a>.</p>',
    # Item 13: PDF cluster, every page links the other three
    "merge-pdf": '<p class="note">Also need to <a href="/split-pdf/">split a PDF</a>, <a href="/jpg-to-pdf/">convert JPG to PDF</a> or <a href="/pdf-editor/">edit PDF text online</a>? All of them run in your browser, free.</p>',
    "split-pdf": '<p class="note">Also need to <a href="/merge-pdf/">merge PDF files</a>, <a href="/jpg-to-pdf/">convert JPG to PDF</a> or <a href="/pdf-editor/">edit PDF text online</a>? All of them run in your browser, free.</p>',
    "jpg-to-pdf": '<p class="note">Also need to <a href="/merge-pdf/">merge PDF files</a>, <a href="/split-pdf/">split a PDF</a> or <a href="/pdf-editor/">edit PDF text online</a>? All of them run in your browser, free.</p>',
    "pdf-editor": '<p class="note">Also need to <a href="/merge-pdf/">merge PDF files</a>, <a href="/split-pdf/">split a PDF</a> or <a href="/jpg-to-pdf/">convert JPG to PDF</a>? All of them run in your browser, free.</p>',
    # Items 14-15: job cluster
    "cv-maker": '<p class="note">Finish the application with a <a href="/email-signature-maker/">professional email signature</a> to match your CV.</p>',
    "email-signature-maker": '<p class="note">Sending the CV with it? <a href="/cv-maker/">Make a professional CV</a> first, then add this signature.</p>',
    "invoice-maker": '<p class="note">Freelancing? Keep a <a href="/cv-maker/">free CV maker</a> ready for the next client or job application.</p>',
}

HUB_LINKS = {
    "image-tools": '<p class="note">Applying for a job? Start with the <a href="/passport-size-photo-maker/">passport size photo maker</a>, then <a href="/image-compressor-to-kb/">compress the photo to the KB limit</a> your form asks for.</p>',
    "urdu-ai-tools": '<p class="note">Want tested AI looks as well? Browse our <a href="/ai-prompts/">AI prompts for Lollywood photos and shadi cards</a>, each one actually run before publishing.</p>', 
    # Item 11: cards-invitations hub -> ramadan + eid
    "cards-invitations": '<p class="note">Planning for Ramadan? Make a <a href="/ramadan-calendar-maker/">Ramadan calendar with sehri and iftar times</a> for your city. For Eid, <a href="/eid-card-maker/">make an Eid card with your name</a> and share it on WhatsApp.</p>',
    # Item 1 fallback: ai-prompts hub -> urdu-ai-tools hub
    "ai-prompts": '<p class="note">These prompts are part of our <a href="/urdu-ai-tools/">Urdu AI tools</a> collection, which also includes Urdu voice typing: speak in Urdu and get text, free, in your browser.</p>',
}

def tool_page(path, row):
    slug = path.strip("/")
    t = TOOLS[slug]
    cat = CATEGORIES[t["cat"]]
    steps = "\n".join(f"<li>{esc(s)}</li>" for s in t["steps"])
    example = t["example"][9:] if t["example"].startswith("Example: ") else t["example"]
    steps_ur_html = ""
    if t.get("steps_ur"):
        items_ur = "\n".join(f"<li>{esc(s)}</li>" for s in t["steps_ur"])
        steps_ur_html = ("<h2 dir=\"rtl\" lang=\"ur\" style=\"font-family:'Noto Nastaliq Urdu','Jameel Noori Nastaleeq',serif;text-align:right\">استعمال کا طریقہ</h2>\n"
                         f"<ol dir=\"rtl\" lang=\"ur\" style=\"font-family:'Noto Nastaliq Urdu','Jameel Noori Nastaleeq',serif;line-height:2.4;text-align:right\">{items_ur}</ol>")
    rel_cards = "\n".join(card(s) for s in related(slug))
    disclaimer = '<p class="note">Disclaimer: figures from this calculator are estimates based on published rates. The official figure, from your DISCO bill, FBR or the relevant authority, is always final. See our <a href="/disclaimer/">Disclaimer</a>.</p>' if t["disclaimer"] else ""
    ui_html = re.sub(r"<h4(?=[\s>])", "<h3", t["ui"]).replace("</h4>", "</h3>")
    ui_html = re.sub(r"<h3(?=[\s>])", '<h2 class="tool-sub"', ui_html).replace("</h3>", "</h2>")
    if slug == "petrol-prices" and PETROL:
        ui_html = petrol_dynamic(ui_html)
        _p = PETROL["prices"]["petrol"]
        example = re.sub(r"at Rs [\d,.]+ per litre costs Rs [\d,.]+",
                         f"at {_rs(_p)} per litre costs Rs {12 * _p:,.0f}", example)
    privacy = '<p class="privacy">🔒 Your files are not uploaded to PakToolkit, they are processed on your device.</p>' if t["cat"] in ("image-tools", "pdf-tools") else ('<p class="privacy">🔒 Voice typing uses your browser\'s speech service to convert speech; your written text stays on your device and is not uploaded to PakToolkit.</p>' if t["cat"] == "urdu-ai-tools" else ('<p class="privacy">🔒 These prompts are plain text to copy; PakToolkit does not receive your photo.</p>' if t["cat"] == "ai-prompts" else '<p class="privacy">🔒 Your numbers are not uploaded to PakToolkit, everything is calculated in your browser.</p>'))
    body = f"""{head(row, path)}
<body>
{HEADER}
<main class="wrap">
<nav class="breadcrumb"><a href="/">Home</a> › <a href="/{t['cat']}/">{esc(cat['name'])}</a> › {esc(t['name'])}</nav>
<h1>{esc(row['h1'])}</h1>
<p>{esc(t['intro'])}</p>
<section class="toolbox">
{privacy}
{ui_html}
</section>
<h2>How to use</h2>
<ol>{steps}</ol>
{steps_ur_html}
<h2>How it works</h2>
<p>{esc(t['works'])}</p>
<p><strong>Worked example:</strong> {esc(example)}</p>
{CROSS_NOTES.get(slug, '')}
{INT_NOTES.get(slug, '')}
{BODY_LINKS.get(slug, '')}
{t['extra']}
<h2>Frequently asked questions</h2>
{faq_html(t['faqs'])}
<h2>Related tools</h2>
<div class="grid">{rel_cards}</div>
{UPDATED_NOTES.get(slug, '')}
{disclaimer}
</main>
{footer(TAB_FOR_CAT[t['cat']], '<script src="/assets/shotdata-maroon.js" defer></script><script src="/assets/shotdata-green.js" defer></script><script src="/assets/shotdata-royal.js" defer></script><script src="/assets/fabricdata.js" defer></script><script src="/assets/floraldata.js" defer></script><script src="/assets/floralalphadata.js" defer></script><script src="/assets/lifafadata.js" defer></script><script src="/assets/premiumdata.js" defer></script><script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js" integrity="sha384-g4NTh/Iv5PPU4xPyhEWqPcwtNXOvdaDI8LLnyYfyNZOjKJeYQyjzQ9X5275eBjpt" crossorigin="anonymous" referrerpolicy="no-referrer" defer></script><script src="/assets/designcardsdata.js" defer></script><script src="/assets/wedding.js?v=24" defer></script><script src="/assets/lifafa.js?v=3" defer></script><script src="/assets/premium.js?v=1" defer></script>' if slug == "wedding-invitation-maker" else ('<script src="/assets/ramadan.js?v=7" defer></script>' if slug == "ramadan-calendar-maker" else ('<script src="/assets/eid.js?v=9" defer></script>' if slug == "eid-card-maker" else "")))}"""
    return body

def category_page(path, row):
    slug = path.strip("/")
    cat = CATEGORIES[slug]
    cards = "\n".join(card(s, level=2) for s in cat["tools"])
    body_html = ""
    if cat.get("body"):
        body_html = "\n" + "\n".join(f"<p>{esc(p)}</p>" for p in cat["body"])
        if cat.get("faqs"):
            body_html += "\n<h2>Frequently asked questions</h2>\n" + faq_html(cat["faqs"])
    return f"""{head(row, path)}
<body>
{HEADER}
<main class="wrap">
<nav class="breadcrumb"><a href="/">Home</a> › {esc(cat['name'])}</nav>
<h1>{esc(row['h1'])}</h1>
<p>{esc(cat['intro'])}</p>
<div class="grid">{cards}</div>
<p class="small">Every tool on PakToolkit is free, needs no sign-up, and runs in your browser, your files never leave your device.</p>
{body_html}
{HUB_LINKS.get(slug, '')}
</main>
{footer(TAB_FOR_CAT[slug])}"""

STAR_TOOLS = ["passport-size-photo-maker", "ramadan-calendar-maker", "wedding-invitation-maker", "eid-card-maker"]  # Mazeen's star tools, always on top of the homepage.

# "Featured Tools" (shown as "Most Used" until 18 Dec 2026, renamed because
# the label implied current usage data): originally GA4-verified
# top tool pages, last 30 days (5 Nov - 4 Dec 2026, 75 views). Homepage (42),
# About (4) and the PARKed PDF Editor (5) were excluded, only tool pages kept.
# Order is Mazeen's: CV Maker, PDF Tools, Urdu Voice Typing, AI Prompts,
# Image Tools, Petrol Prices. Update monthly from GA4, never from guesses.
MOST_USED = [
    ("cv-maker", "CV Maker", "Fill a simple form and download a clean, ready-to-send CV as a PDF, free, in about 3 minutes."),
    ("pdf-tools", "PDF Tools", "Edit, merge, split and convert PDFs without uploading them anywhere."),
    ("urdu-voice-typing", "Urdu Voice Typing", "Speak Urdu and get written Urdu text, free, in your browser."),
    ("ai-prompts", "AI Prompts", "Tested AI prompts, each one actually run on Gemini before publishing."),
    ("image-tools", "Image Tools", "Compress images, make passport-size photos and convert JPG, PNG and WebP, free, in your browser."),
    ("petrol-prices", "Petrol Prices", "Today's petrol, diesel, kerosene and light diesel prices in Pakistan, with a fuel cost calculator."),
]

# Petrol prices: petrol.json is the single source of truth (the bot updates
# it after two-source verification). The baked HTML below is generated from
# it at build time, so crawlers see the same current prices as visitors.
try:
    with open(os.path.join(HERE, "petrol.json"), encoding="utf-8") as _pf:
        PETROL = json.load(_pf)
except Exception:
    PETROL = None

def _rs(v):
    return f"Rs {v:,.2f}"

def _dstr(iso):
    import datetime as _dt
    y, m, d = (int(x) for x in iso.split("-"))
    return _dt.date(y, m, d).strftime("%d %b %Y").lstrip("0")

def _fp_diff(key):
    if not PETROL or not PETROL.get("prev"):
        return '<div class="fp-diff"></div>'
    prev = PETROL["prev"].get(key)
    if prev is None:
        return '<div class="fp-diff"></div>'
    diff = round(PETROL["prices"][key] - prev, 2)
    if diff == 0:
        return '<div class="fp-diff">No change</div>'
    if diff > 0:
        return f'<div class="fp-diff fp-up">+ {_rs(diff)}</div>'
    return f'<div class="fp-diff fp-down">- {_rs(-diff)}</div>'

def petrol_dynamic(ui):
    if not PETROL:
        return ui
    names = [("petrol", "Petrol"), ("hsd", "Diesel (HSD)"), ("sko", "Kerosene (SKO)"), ("ldo", "Light Diesel (LDO)")]
    sko_ldo_date = PETROL.get("skoLdoEffective") or PETROL["effective"]
    partial = sko_ldo_date != PETROL["effective"]
    def _card(k, n):
        diff = (f'<div class="fp-diff">Last confirmed {_dstr(sko_ldo_date)}</div>'
                if partial and k in ("sko", "ldo") else _fp_diff(k))
        return f'<div class="fp-card"><div class="fp-name">{n}</div><div class="fp-price">{_rs(PETROL["prices"][k])}</div>{diff}</div>'
    cards = "\n".join(_card(k, n) for k, n in names)
    ui = re.sub(r'(<div id="fp-cards" class="fp-cards">)[\s\S]*?(</div>\s*<p id="fp-meta")',
                lambda m: m.group(1) + "\n" + cards + "\n" + m.group(2), ui)
    meta = (f'Petrol and Diesel effective {_dstr(PETROL["effective"])} · Kerosene and Light Diesel last confirmed {_dstr(sko_ldo_date)} · Source: OGRA (Oil and Gas Regulatory Authority) · Prices per litre'
            if partial else
            f'Effective {_dstr(PETROL["effective"])} · Source: OGRA (Oil and Gas Regulatory Authority) · Prices per litre')
    ui = re.sub(r'(<p id="fp-meta"[^>]*>)[^<]*',
                lambda m: m.group(1) + meta, ui)
    rows = "".join(
        f'<tr><td>{_dstr(h["date"])}{" *" if h.get("partial") else ""}</td><td>{h["petrol"]:.2f}</td><td>{h["hsd"]:.2f}</td><td>{h["sko"]:.2f}</td><td>{h["ldo"]:.2f}</td></tr>'
        for h in PETROL.get("history", []))
    note = ('<p class="small">* Petrol and Diesel updated on this date. Kerosene and Light Diesel are the last confirmed rates from an earlier date.</p>'
            if any(h.get("partial") for h in PETROL.get("history", [])) else "")
    ui = re.sub(r'(<div id="fp-history">)<table[\s\S]*?</table>',
                lambda m: m.group(1) + '<table class="reqtable"><tr><th>Date</th><th>Petrol</th><th>HSD</th><th>SKO</th><th>LDO</th></tr>' + rows + '</table>' + note, ui)
    return ui

def dir_card(path):
    # Directory card: same wording as the search index (h1 + meta description),
    # so the palette and the directory never disagree.
    r = META[path]
    return f'<a class="card tool-card" data-search="{esc(r["h1"] + " " + r["meta_description"])}" href="{path}"><h3>{esc(r["h1"])}</h3><p>{esc(r["meta_description"])}</p></a>'

def directory_page(path, row):
    # Every page except this one, grouped by its real category. A new tool
    # joins automatically: it is in META and in its category's tool list.
    seen = set()
    sections = []
    for cslug, cat in CATEGORIES.items():
        cards = "\n".join(dir_card("/" + s + "/") for s in cat["tools"])
        seen.update("/" + s + "/" for s in cat["tools"])
        seen.add("/" + cslug + "/")
        sections.append(f'<section class="cat-section"><h2><a href="/{cslug}/">{esc(cat["name"])}</a> ({len(cat["tools"])})</h2><div class="grid">{cards}</div></section>')
    more = ["/"] + ["/" + k + "/" for k in TRUST]
    more_cards = "\n".join(dir_card(p) for p in more)
    seen.update(more)
    sections.append(f'<section class="cat-section"><h2>More Pages ({len(more)})</h2><div class="grid">{more_cards}</div></section>')
    missing = set(META.keys()) - seen - {"/tools/"}
    extra = seen - set(META.keys())
    if missing or extra:
        raise SystemExit(f"Directory incomplete: missing={sorted(missing)} extra={sorted(extra)}")
    total = len(seen)
    return f"""{head(row, path)}
<body>
{HEADER}
<main class="wrap">
<div class="hero">
<h1>{esc(row['h1'])}</h1>
<p>Every PakToolkit tool in one list. Search by name or pick a category.</p>
<p>All {total} pages on PakToolkit, grouped by category. New tools join this list automatically.</p>
<button class="btn-primary" type="button" data-open-search>Search tools (Ctrl+K)</button>
</div>
{''.join(sections)}
</main>
{footer('tools')}"""

def home_page(path, row):
    if PETROL:
        strip = (f'<a class="petrol-strip" id="petrol-strip" href="/petrol-prices/">Petrol {_rs(PETROL["prices"]["petrol"])}'
                 f' · Diesel (HSD) {_rs(PETROL["prices"]["hsd"])} · Updated {_dstr(PETROL["effective"])} · See all fuel prices</a>')
    else:
        strip = '<a class="petrol-strip" id="petrol-strip" href="/petrol-prices/">See today\'s fuel prices</a>'
    star_cards = "\n".join(card(s) for s in STAR_TOOLS if s in TOOLS and s != "wedding-invitation-maker")  # wedding gets the teal feature panel below
    most_cards = "\n".join(
        f'<a class="card tool-card" data-search="{esc(n + " " + b)}" href="/{s}/"><h3>{esc(n)}</h3><p>{esc(b)}</p></a>'
        for s, n, b in MOST_USED)
    most_section = f'<section class="cat-section"><h2>Featured Tools</h2><div class="grid">{most_cards}</div></section>'
    sections = [f'<section class="cat-section star-section"><h2>Star Tools</h2><div class="grid">{star_cards}</div></section>']
    for cslug, cat in CATEGORIES.items():
        cards = "\n".join(card(s) for s in cat["tools"])
        sections.append(f'<section class="cat-section"><h2><a href="/{cslug}/">{esc(cat["name"])}</a></h2><div class="grid">{cards}</div></section>')
    return f"""{head(row, path)}
<body>
{HEADER}
<main class="wrap">
{strip}
<div class="hero">
<h1>{esc(row['h1'])}</h1>
<p>Free online tools made for Pakistan, bijli bill, salary tax, MDCAT aggregate and zakat calculators, plus image and PDF tools such as our <a href="/passport-size-photo-maker/">passport size photo maker</a>. No sign-up, works on mobile, and your files stay on your device.</p>
<input class="searchbox" id="toolSearch" type="search" placeholder="Search tools… try “bijli”, “pdf” or “zakat”" aria-label="Search tools">
<p><a href="/tools/">Browse all tools</a></p>
</div>
{most_section}
<section class="cv-panel"><h2 class="cv-title">{esc(TOOLS["cv-maker"]["name"])}</h2><p class="cv-desc">{esc(TOOLS["cv-maker"]["blurb"])}</p><a class="btn-primary" href="/cv-maker/">{esc(TOOLS["cv-maker"]["name"])}</a></section>
<section class="wedding-panel"><h2 class="wedding-title">{esc(TOOLS["wedding-invitation-maker"]["name"])}</h2><p>{esc(TOOLS["wedding-invitation-maker"]["blurb"])}</p><a class="wedding-link" href="/wedding-invitation-maker/">{esc(TOOLS["wedding-invitation-maker"]["name"])}</a></section>
<section class="ramadan-panel"><h2 class="ramadan-title">Ramadan Calendar 1448 AH</h2><p>Ramadan 1448 AH arrives in February 2027. Make your printable Ramadan calendar now with sehri and iftar times for your city, plus your own name band.</p><a class="ramadan-link" href="/ramadan-calendar-maker/">Make your Ramadan calendar</a></section>
{''.join(sections)}
<section class="panel-block">
<h2>Why PakToolkit</h2>
<p><strong>Pakistan first:</strong> global tool sites do not have Pakistani tariff slabs, the MDCAT 10/40/50 formula or a Marla/Kanal converter. We do.</p>
<p><strong>Private by design:</strong> tools run inside your browser and your images, PDFs and numbers are not uploaded to PakToolkit. The few exceptions, such as voice typing using your browser's speech service, are listed in our Privacy Policy.</p>
<p><strong>Free, no sign-up:</strong> open a tool and use it. No accounts, no watermarks, no “premium” lock on basic tools.</p>
<h2>Frequently asked questions</h2>
{faq_html(HOME_FAQS)}
</section>
</main>
{footer('home')}"""

def not_found_page():
    row = {"title": "Page Not Found | PakToolkit",
           "meta_description": "This page does not exist on PakToolkit. Go back to the homepage to find free online tools for Pakistan.",
           "url": BASE + "/404.html", "h1": "Page Not Found", "schema_types": ""}
    h = head(row, "/404.html")
    h = h.replace(f'<link rel="canonical" href="{BASE}/404.html">', '<meta name="robots" content="noindex">')
    h = h.replace(f'<meta property="og:url" content="{BASE}/404.html">', '')
    cards = "\n".join(
        f'<a class="card tool-card" data-search="{esc(n + " " + b)}" href="/{s}/"><h3>{esc(n)}</h3><p>{esc(b)}</p></a>'
        for s, n, b in MOST_USED)
    return f"""{h}
<body>
{HEADER}
<main class="wrap">
<div class="hero">
<img src="/assets/tool-bag-404.webp" alt="Tool bag with spilled tools" width="1040" height="693" style="display:block;width:100%;max-width:520px;height:auto;margin:0 auto 14px;border:3px solid var(--ink);background:#fff">
<h1>404</h1>
<p style="font-size:1.3rem;font-weight:700">Looks like this page fell out of the bag.</p>
<p>The tool or page you are looking for is not here. Try one of the tools below, or head back home.</p>
<a class="btn-primary" href="/">Back to Tools</a>
</div>
<section class="cat-section"><h2>Featured Tools</h2><div class="grid">{cards}</div></section>
</main>
{footer('home')}"""

def trust_page(path, row):
    slug = path.strip("/")
    title, sections = TRUST[slug]
    parts = []
    for h, p in sections:
        parts.append(f"<h2>{esc(h)}</h2><p>{esc(p)}</p>")
    mail = '<p>Email: <a href="mailto:hello@paktoolkit.top">hello@paktoolkit.top</a></p>' if slug == "contact" else ""
    if slug == "cookie-policy":
        mail = '<p>See also: <a href="/privacy-policy/">Privacy Policy</a></p>'
    elif slug == "privacy-policy":
        mail = '<p>See also: <a href="/cookie-policy/">Cookie Policy</a></p>'
    return f"""{head(row, path)}
<body>
{HEADER}
<main class="wrap">
<nav class="breadcrumb"><a href="/">Home</a> › {esc(title)}</nav>
<h1>{esc(row['h1'])}</h1>
{''.join(parts)}
{mail}
</main>
{footer('about')}"""

def sitemap(urls):
    prio = {"/": "1.0", "/pakistan-calculators/": "0.9", "/image-tools/": "0.9", "/pdf-tools/": "0.9",
            "/everyday-calculators/": "0.8", "/about/": "0.5", "/contact/": "0.5",
            "/privacy-policy/": "0.4", "/cookie-policy/": "0.4", "/terms/": "0.4", "/disclaimer/": "0.4"}
    # lastmod comes from the seo-meta.csv lastmod column, the date that page
    # last really changed. Update that cell when a page changes; never stamp
    # the build date. The petrol page follows petrol.json instead, which the
    # price bot updates only when prices actually change.
    petrol_lastmod = ""
    try:
        with open(os.path.join(HERE, "petrol.json"), encoding="utf-8") as fh:
            petrol_lastmod = str(json.load(fh).get("updated", "")).strip()
    except Exception:
        petrol_lastmod = ""
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        p = u[len(BASE):] or "/"
        lastmod = petrol_lastmod if p == "/petrol-prices/" else str(META.get(p, {}).get("lastmod", "")).strip()
        lm = f"<lastmod>{lastmod}</lastmod>" if re.fullmatch(r"\d{4}-\d{2}-\d{2}", lastmod) else ""
        lines.append(f'  <url><loc>{u}</loc>{lm}<priority>{prio.get(p, "0.8")}</priority></url>')
    lines.append("</urlset>")
    return "\n".join(lines) + "\n"

def main():
    if os.path.exists(DIST):
        shutil.rmtree(DIST)
    os.makedirs(os.path.join(DIST, "assets"))
    built = []
    for path, row in META.items():
        if path == "/":
            content, out = home_page(path, row), os.path.join(DIST, "index.html")
        elif path.strip("/") in CATEGORIES:
            content, out = category_page(path, row), os.path.join(DIST, path.strip("/"), "index.html")
        elif path.strip("/") in TOOLS:
            content, out = tool_page(path, row), os.path.join(DIST, path.strip("/"), "index.html")
        elif path.strip("/") in TRUST:
            content, out = trust_page(path, row), os.path.join(DIST, path.strip("/"), "index.html")
        elif path == "/tools/":
            content, out = directory_page(path, row), os.path.join(DIST, "tools", "index.html")
        else:
            raise SystemExit("No renderer for " + path)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(content)
        built.append(row["url"])
    # Ctrl+K search index (Phase 1): one entry per built page, title + one-line
    # description, so a new page joins search automatically at build time.
    _index = []
    for _path, _row in META.items():
        _index.append({
            "u": _path,
            "t": _row["h1"],
            "d": _row["meta_description"],
            "k": _row["title"].replace(" | PakToolkit", "") + " " + _path.strip("/").replace("-", " "),
        })
    with open(os.path.join(DIST, "assets", "search-index.json"), "w", encoding="utf-8") as _f:
        json.dump(_index, _f, ensure_ascii=False)
    print(f"Search index: {len(_index)} pages")
    if len(_index) != len(built):
        raise SystemExit(f"Search index mismatch: {len(_index)} entries vs {len(built)} pages")
    copy_asset(os.path.join(HERE, "style.css"), os.path.join(DIST, "assets", "style.css"))
    copy_asset(os.path.join(HERE, "tools.js"), os.path.join(DIST, "assets", "tools.js"))
    copy_asset(os.path.join(HERE, "petrol.json"), os.path.join(DIST, "assets", "petrol.json"))
    copy_asset(os.path.join(HERE, "zuban.js"), os.path.join(DIST, "assets", "zuban.js"))
    copy_asset(os.path.join(HERE, "wedding.js"), os.path.join(DIST, "assets", "wedding.js"))
    copy_asset(os.path.join(HERE, "lifafa.js"), os.path.join(DIST, "assets", "lifafa.js"))
    copy_asset(os.path.join(HERE, "premium.js"), os.path.join(DIST, "assets", "premium.js"))
    copy_asset(os.path.join(HERE, "premiumdata.js"), os.path.join(DIST, "assets", "premiumdata.js"))
    copy_asset(os.path.join(HERE, "designcardsdata.js"), os.path.join(DIST, "assets", "designcardsdata.js"))
    copy_asset(os.path.join(HERE, "ramadan.js"), os.path.join(DIST, "assets", "ramadan.js"))
    copy_asset(os.path.join(HERE, "eid.js"), os.path.join(DIST, "assets", "eid.js"))
    for _sn in ("maroon", "green", "royal"):
        _sp = os.path.join(HERE, "shotdata-" + _sn + ".js")
        if os.path.exists(_sp):
            copy_asset(_sp, os.path.join(DIST, "assets", "shotdata-" + _sn + ".js"))
    for _an in ("fabricdata", "floraldata", "floralalphadata", "lifafadata"):
        _ap = os.path.join(HERE, _an + ".js")
        if os.path.exists(_ap):
            copy_asset(_ap, os.path.join(DIST, "assets", _an + ".js"))
    # Brand binaries live in the repo as base64 JSON (text-pushable); decode them into dist.
    import base64 as _b64
    _brandmap = {"favicon.ico": os.path.join(DIST, "favicon.ico"),
                 "apple-touch-icon.png": os.path.join(DIST, "apple-touch-icon.png"),
                 "icon-192.png": os.path.join(DIST, "assets", "icon-192.png"),
                 "logo-mark.png": os.path.join(DIST, "assets", "logo-mark.png"),
                 "og-image.jpg": os.path.join(DIST, "assets", "og-image.jpg"),
                 "tool-bag-404.webp": os.path.join(DIST, "assets", "tool-bag-404.webp"),
                 "tehreeri.woff2": os.path.join(DIST, "assets", "fonts", "tehreeri.woff2")}
    _b64dir = os.path.join(HERE, "assets-src", "brand-b64")
    for _jf in sorted(os.listdir(_b64dir)):
        if _jf.endswith(".json"):
            with open(os.path.join(_b64dir, _jf), encoding="utf-8") as _fh:
                for _name, _data in json.load(_fh).items():
                    os.makedirs(os.path.dirname(_brandmap[_name]), exist_ok=True)
                    with open(_brandmap[_name], "wb") as _out:
                        _out.write(_b64.b64decode(_data))
    _pj = os.path.join(HERE, "assets-src", "prompts-b64", "prompts.json")
    if os.path.exists(_pj):
        with open(_pj, encoding="utf-8") as _fh:
            for _name, _data in json.load(_fh).items():
                _out = os.path.join(DIST, "assets", "prompts", _name)
                os.makedirs(os.path.dirname(_out), exist_ok=True)
                with open(_out, "wb") as _of:
                    _of.write(_b64.b64decode(_data))
    # Web app manifest (25 Dec audit: missing). Icons are the existing brand
    # icons only; no new artwork. Theme/background match the site palette.
    _manifest = {
        "name": "PakToolkit",
        "short_name": "PakToolkit",
        "description": "Free online tools for Pakistan: calculators, image and PDF tools that run in your browser.",
        "lang": "en",
        "start_url": "/",
        "scope": "/",
        "display": "standalone",
        "background_color": "#FDFBF7",
        "theme_color": "#0B5136",
        "icons": [
            {"src": "/assets/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
            {"src": "/apple-touch-icon.png", "sizes": "180x180", "type": "image/png", "purpose": "any"},
        ],
    }
    with open(os.path.join(DIST, "manifest.webmanifest"), "w", encoding="utf-8") as _mf:
        json.dump(_manifest, _mf, ensure_ascii=False, indent=2)
        _mf.write("\n")
    with open(os.path.join(DIST, "_headers"), "w", encoding="utf-8") as _hf:
        _hf.write("/manifest.webmanifest\n  Content-Type: application/manifest+json\n")
    shutil.copy(os.path.join(HERE, "robots.txt"), os.path.join(DIST, "robots.txt"))
    shutil.copy(os.path.join(HERE, "llms.txt"), os.path.join(DIST, "llms.txt"))
    # engine-test.html and imgly-test.html stay in the repo as dormant diagnostics (not copied to dist).
    # Engine comparison concluded 2026-11-09: BiRefNet-lite 512 (WASM + fp32) won and is integrated in tools.js.
    with open(os.path.join(DIST, "404.html"), "w", encoding="utf-8") as f:
        f.write(not_found_page())
    with open(os.path.join(DIST, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap(built))
    print(f"Built {len(built)} pages into dist/")

if __name__ == "__main__":
    main()
