# -*- coding: utf-8 -*-
"""PakToolkit page content: tools, categories, trust pages.
Titles / meta / H1 come from seo-meta.csv in build.py, not repeated here."""

CATEGORIES = {
    "pakistan-calculators": {
        "name": "Pakistan Calculators",
        "icon": "🧮",
        "intro": "These calculators are built only for Pakistan: the daily petrol prices with OGRA rates, the bijli bill calculator Pakistan users search for every month, salary tax for 2026-27, the MDCAT aggregate formula, zakat with the government-notified nisab, and the Marla/Kanal land converter. Every figure is calculated on your own phone or computer, nothing is sent anywhere.",
        "tools": ["petrol-prices", "bijli-bill-calculator", "marla-kanal-converter", "salary-tax-calculator-pakistan", "mdcat-aggregate-calculator", "zakat-calculator", "iban-generator", "gazette-searcher"],
    },
    "image-tools": {
        "name": "Image Tools",
        "icon": "🖼️",
        "intro": "Free image tools that run entirely in your browser: compress an image to an exact KB size for online forms, make a correct passport-size photo, remove a photo background with AI, or convert between JPG, PNG and WebP. Your images are never uploaded, the work happens on your device.",
        "tools": ["image-compressor-to-kb", "passport-size-photo-maker", "image-converter", "background-remover"],
        "body": [
            "Which image tool do you need? Use the Image Compressor to KB when a job application, admission form or government portal rejects your photo for being too big: set the exact KB limit the form asks for and download a JPG that fits. Use the Passport Size Photo Maker when the photo itself must be the correct 35 x 45 mm size with a white or blue background, for a passport, CNIC related form or visa. Use the Image Converter when the format is wrong, for example a PNG screenshot that a portal wants as JPG, or a photo you need as WebP for a website. Use the Background Remover when you only need the background gone, a transparent PNG for a design, listing or profile, without the passport crop.",
            "The common mistake is doing these jobs in the wrong order. Make the photo the right size and background first, convert the format second, and compress to the KB limit last, because compressing first and then cropping or converting can push the file back over the limit or soften the face. Another mistake is compressing far below the limit the form allows: if a form accepts 200 KB, a 20 KB photo only loses detail for no reason.",
            "Every image tool here runs inside your browser. Your photo is not uploaded to PakToolkit, which matters for CNIC scans, passport photos and family pictures. The background AI model downloads once to your device and then works offline in the page; close the tab and your images are gone with it.",
        ],
        "faqs": [
            ("Are my photos uploaded to PakToolkit?", "No. Compressing, converting, cropping and background removal all happen in your browser on your own device. Your images are never sent to our server."),
            ("A form rejected my photo. Which tool fixes it?", "If the message is about file size, use the Image Compressor to KB and set the limit the form states. If it is about dimensions or background colour, use the Passport Size Photo Maker. If it is about format, use the Image Converter."),
            ("Can I use these image tools on my phone?", "Yes. Pick the photo from your gallery, set the size or format, and download the result. No app and no sign-up."),
        ],
    },
    "pdf-tools": {
        "name": "PDF Tools",
        "icon": "📄",
        "intro": "These free online PDF tools let you edit, merge, split and convert PDFs without uploading them anywhere. Most PDF websites send your documents to their servers; PakToolkit processes every PDF inside your browser, so private documents stay private.",
        "tools": ["pdf-editor", "merge-pdf", "split-pdf", "jpg-to-pdf"],
        "body": [
            "Your documents never leave your device. Most PDF websites work by uploading your file to their server, doing the job there and sending the result back, which means a copy of your document sits on a stranger's computer. PakToolkit is built the other way round: the PDF libraries (pdf-lib and pdf.js) load into your browser and do all the work on your own phone or computer. A bank statement, a CNIC scan, a degree or a signed contract is never transmitted to us, never stored anywhere, and cannot be seen by anyone else. Close the tab and everything is gone.",
            "Which tool do you need? Use the PDF Editor when the words themselves need changing, fix a name, a date or an amount in a text PDF without re-making the whole document. Use Merge PDF when a job portal, university or embassy asks for one single file, combine your CNIC, degrees and experience letters into a single upload instead of fighting with separate attachments. Use Split PDF when you only need a few pages out of a long document, two pages of a bank statement, or one certificate out of a combined scan. Use JPG to PDF when your documents exist as photos: photograph each page with your phone, turn the pictures into one clean PDF, and send or upload that instead of loose images.",
            "All of these tools are free, with no sign-up, no watermark and no page-count limit. The only limit is your device's memory: ordinary application documents of a few megabytes merge, split and convert in seconds, even on an older phone.",
        ],
        "faqs": [
            ("Are my PDF files uploaded to your server?", "No. There is no upload at all, the tools run as JavaScript inside your browser, on your device. Your PDFs are never sent to PakToolkit or anywhere else."),
            ("Why do portals ask for one merged PDF?", "Most application systems accept a single attachment per field. Merging your documents into one PDF, in the right order, is the standard way to submit a complete application."),
            ("Can I use these PDF tools on my phone?", "Yes. The tools are made for phones first: pick the files from your gallery or file manager, press the button, and download the result, no app to install."),
        ],
    },
    "everyday-calculators": {
        "name": "Work & Business Tools",
        "icon": "🔢",
        "intro": "Small tools for everyday questions, an exact age and date difference calculator, a WhatsApp click-to-chat link maker with a QR code, a simple invoice maker in PKR, USD, GBP and AED, an email signature maker, a campaign link builder with UTM tags, a meeting time overlap finder for Karachi, London, Dubai and more, and a CV maker that turns a simple form into a ready-to-send PDF for job seekers. Everything runs in your browser and your inputs are not uploaded to PakToolkit. The one exception here is the optional MrJobs Weekly tick-box on the CV Maker, which sends your name, email and city only if you tick it yourself.",
        "tools": ["age-calculator", "whatsapp-link-maker", "invoice-maker", "email-signature-maker", "campaign-link-builder", "meeting-time-overlap", "cv-maker"],
    },
    "cards-invitations": {
        "name": "Cards & Invitations",
        "icon": "💌",
        "intro": "Beautiful digital cards and invitations that you make in your browser and share on WhatsApp, a full wedding invitation maker with opening curtains, music, a live countdown and RSVP, and a Ramadan calendar maker in the local printing-press style with your own name band. Free, no sign-up, and everything is created on your own device.",
        "tools": ["ramadan-calendar-maker", "wedding-invitation-maker", "eid-card-maker"],
        "body": [
            "Which card do you need? Use the Wedding Invitation Maker for a full digital dawwat-nama: opening curtains, music, a live countdown and WhatsApp RSVP, made to be shared with family and guests. Use the Ramadan Calendar Maker before Ramadan for a printable calendar with sehri and iftar times for your city and your own name band, in the local printing-press style. Use the Eid Card Maker on Eid for a retro style card with shayari and your name, ready to send on WhatsApp in seconds.",
            "The common mistake is sharing before checking the details. Read the names, date, venue and phone number once on the preview, and send the card to yourself first to see how it opens on a phone. For the Ramadan calendar, pick your own city before downloading, because sehri and iftar times change from city to city.",
            "All three makers run in your browser and need no sign-up. Your photos and names stay on your device; the finished card or calendar is a file you download and share yourself.",
        ],
        "faqs": [
            ("Are these cards free to make?", "Yes. Making and downloading cards is free and needs no sign-up. A few premium Ramadan calendar designs are priced on that page, and the free designs stay free."),
            ("How do I share a card on WhatsApp?", "Download the finished card or invitation, then attach it in WhatsApp like any photo or link. Sending it to yourself first is a good check."),
            ("Are my photos uploaded anywhere?", "No. The makers run in your browser, so your photos and names stay on your device."),
        ],
    },
}

def _tool(slug, cat, name, icon, blurb, intro, ui, steps, works, example, faqs, disclaimer, extra="", steps_ur=None):
    return dict(slug=slug, cat=cat, name=name, icon=icon, blurb=blurb, intro=intro, ui=ui,
                steps=steps, works=works, example=example, faqs=faqs, disclaimer=disclaimer, extra=extra,
                steps_ur=steps_ur)

TOOLS = {}

TOOLS["petrol-prices"] = _tool(
    "petrol-prices", "pakistan-calculators", "Petrol Prices", "\u26fd",
    "Today's petrol, diesel, kerosene and light diesel prices in Pakistan, with a fuel cost calculator.",
    "Petrol price in Pakistan today: the cards below show the latest OGRA rates for petrol, high speed diesel (HSD), kerosene (SKO) and light diesel oil (LDO), with the change from the previous price and the date they took effect. OGRA now revises petroleum prices on working days, so this page is checked and updated daily. Below the prices you will find a fuel cost calculator and a monthly fuel estimate for your daily travel.",
    """
<div id="fp-cards" class="fp-cards">
<div class="fp-card"><div class="fp-name">Petrol</div><div class="fp-price">Rs 312.00</div><div class="fp-diff fp-up">+ Rs 2.00</div></div>
<div class="fp-card"><div class="fp-name">Diesel (HSD)</div><div class="fp-price">Rs 340.00</div><div class="fp-diff">No change</div></div>
<div class="fp-card"><div class="fp-name">Kerosene (SKO)</div><div class="fp-price">Rs 257.67</div><div class="fp-diff"></div></div>
<div class="fp-card"><div class="fp-name">Light Diesel (LDO)</div><div class="fp-price">Rs 207.27</div><div class="fp-diff"></div></div>
</div>
<p id="fp-meta" class="small">Effective 3 Dec 2026 · Source: OGRA (Oil and Gas Regulatory Authority) · Prices per litre</p>
<h3>Fuel cost calculator</h3>
<label for="fp-type">Fuel type</label>
<select id="fp-type"><option value="petrol">Petrol</option><option value="hsd">Diesel (HSD)</option><option value="sko">Kerosene (SKO)</option><option value="ldo">Light Diesel (LDO)</option></select>
<label for="fp-litres">Litres</label>
<input id="fp-litres" type="number" value="10" min="0" step="any" inputmode="decimal">
<button class="btn" id="fp-go" type="button">Calculate cost</button>
<div id="fp-cost" class="result"></div>
<h3>Monthly fuel estimate</h3>
<label for="fp-km">Daily distance (km)</label>
<input id="fp-km" type="number" value="30" min="0" step="any" inputmode="decimal">
<label for="fp-avg">Vehicle average (km per litre)</label>
<input id="fp-avg" type="number" value="12" min="0" step="any" inputmode="decimal">
<label for="fp-days">Travel days per month</label>
<input id="fp-days" type="number" value="26" min="0" max="31">
<button class="btn" id="fp-mgo" type="button">Estimate monthly cost</button>
<div id="fp-month" class="result"></div>
<h3>Price history</h3>
<div id="fp-history"><table class="reqtable"><tr><th>Date</th><th>Petrol</th><th>HSD</th><th>SKO</th><th>LDO</th></tr><tr><td>3 Dec 2026</td><td>312.00</td><td>340.00</td><td>257.67</td><td>207.27</td></tr></table></div>
""",
    ["Check the four price cards at the top: they always show the latest verified OGRA rates with their effective date.",
     "Use the fuel cost calculator to see what any number of litres will cost at today's rate.",
     "Use the monthly estimate to budget your fuel: enter your daily distance, your vehicle's average and your travel days."],
    "Petroleum prices in Pakistan are determined by OGRA (the Oil and Gas Regulatory Authority) and, under the current system, revised on working days. This page follows a strict rule before any price is changed: the new rates must agree across two independent, reputable sources. If they do not agree, the page keeps the last verified prices with their date rather than risk showing a wrong number. An older price with its date is always better than a fresh guess.",
    "Example: filling 12 litres of petrol at Rs 312.00 per litre costs Rs 3,744.",
    [("What is the petrol price in Pakistan today?", "The cards at the top of this page show it, along with diesel, kerosene and light diesel rates. The effective date under the cards tells you exactly which day the prices belong to."),
     ("Who sets fuel prices in Pakistan?", "OGRA (the Oil and Gas Regulatory Authority) works out petroleum prices, and the government notifies them. Prices are currently revised on working days and take effect from midnight."),
     ("Why does this page sometimes show an earlier date?", "Because a new price is only published here after two reputable sources agree on it. If they disagree, or the announcement has not been verified yet, the last verified prices stay up with their date. We never guess a fuel price."),
     ("How is the monthly fuel estimate calculated?", "Your daily distance multiplied by your travel days gives the monthly distance. Dividing by your vehicle's average (km per litre) gives the litres needed, and multiplying by today's price gives the estimated monthly cost.")],
    "Prices are per litre and apply at the pump across Pakistan, apart from small freight differences some remote areas may add. Always confirm the rate displayed at the pump.",
)

TOOLS["bijli-bill-calculator"] = _tool(
    "bijli-bill-calculator", "pakistan-calculators", "Bijli Bill Calculator", "💡",
    "Estimate your electricity bill from units, with the fixed charge and GST.",
    "Use this bijli bill calculator Pakistan households rely on to estimate a monthly electricity bill from the units on your meter. Pick your consumer category, enter the units, and this electricity bill calculator shows the full breakdown before the real bill arrives.",
    """
<label for="b-units">Units consumed (kWh)</label>
<input id="b-units" type="number" inputmode="numeric" enterkeyhint="done" min="0" value="350">
<label for="b-cat">Consumer category</label>
<select id="b-cat">
  <option value="nonprotected" selected>Non-protected</option>
  <option value="protected">Protected (up to 200 units)</option>
  <option value="lifeline">Lifeline (up to 100 units)</option>
</select>
<label for="b-kw">Sanctioned load (kW), printed on your bill</label>
<input id="b-kw" type="number" inputmode="decimal" enterkeyhint="done" step="0.5" min="0" value="1">
<p class="small">The fixed charge is charged per kW of sanctioned load, so a 3 kW connection pays three times the per-kW figure in the table below. Lifeline consumers pay no fixed charge.</p>
<div class="row2">
<div><label for="b-gst">GST % (editable)</label><input id="b-gst" type="number" inputmode="decimal" enterkeyhint="done" step="0.1" value="18"></div>
<div><label for="b-extra">FPA / extra charges per unit, Rs (editable)</label><input id="b-extra" type="number" inputmode="decimal" enterkeyhint="done" step="0.01" value="0"></div>
</div>
<p class="small">FPA is charged <strong>per unit</strong>, copy the small per-unit FPA rate from your bill, not the total FPA amount printed on it.</p>
<h3>Slab rates (Rs/unit, editable)</h3>
<p class="small">Base tariff and fixed charges per S.R.O. 279(I)/2026 (notified 12 February 2026), verified December 2026. Both are editable in case a future notification changes them.</p>
<div id="b-rates"></div>
<button class="btn" id="b-calc" type="button">Calculate my bill</button>
<div class="result" id="b-result" role="status" aria-live="polite"></div>
""",
    ["Read the units consumed from your meter or last bill and type them in.",
     "Select your consumer category, Non-protected, Protected or Lifeline, type your sanctioned load from your bill, and adjust GST or FPA only if you know your latest figures.",
     "Press Calculate to see the breakdown and the estimated total."],
    "Domestic billing in Pakistan is not slab by slab for most homes. A non-protected consumer pays one rate on every unit: the rate of the slab the month's total reaches, so at 350 units all 350 units are charged at the 301 to 400 slab rate. Only protected consumers get the benefit of one previous slab, which keeps their first 100 units at the lower rate. Lifeline consumers pay one flat lifeline rate and no fixed charge. On top of the energy charge there is a fixed charge per kW of sanctioned load, which rises with the slab, and then FPA and GST are added. This calculator uses the base tariff per S.R.O. 279(I)/2026, verified in December 2026, so it is an estimate only and your DISCO bill (LESCO, IESCO, K-Electric and others) is final. Protected status needs 200 units or less in each of the last six months; above 200 units in a month the non-protected tariff applies, and lifeline rates stop applying above 100 units. The calculator applies those rules automatically and tells you when it does.",
    "Example: 350 units, Non-protected, 1 kW sanctioned load = all 350 units at the 301 to 400 slab rate of Rs 36.46 = Rs 12,761 energy charge; plus fixed charge Rs 400 per kW × 1 kW = Rs 400; plus 18% GST on Rs 13,161 = Rs 2,368.98; estimated total about Rs 15,530.",
    [("How is a bijli bill calculated in Pakistan?", "For non-protected consumers, every unit is charged at the single rate of the slab the month's total reaches. Protected consumers keep the lower rate on their first 100 units. The fixed charge for that slab, per kW of sanctioned load, is added, then FPA and other adjustments, and 18% GST is applied on the total."),
     ("What is the difference between protected and non-protected consumers?", "Protected consumers have used 200 units or less in each of the last six months. They pay Rs 10.54 per unit for the first 100 units and Rs 13.01 for the next 100, the benefit of one previous slab, plus a fixed charge of Rs 200 to 300 per kW. Non-protected consumers pay one slab rate on every unit, from Rs 22.44 up to Rs 47.20, plus a fixed charge of Rs 275 to 675 per kW. One month above 200 units ends protected status."),
     ("What is the fixed charge on my electricity bill?", "Since February 2026 the tariff includes a monthly fixed charge for every kW of sanctioned load, from Rs 200 per kW for protected consumers up to Rs 675 per kW in the highest slabs. Your sanctioned load is printed on your bill. Lifeline consumers pay no fixed charge."),
     ("What is FPA in an electricity bill?", "FPA is Fuel Price Adjustment, a monthly per-unit charge (sometimes a refund) that passes fuel cost changes to consumers. It changes month to month, so it is an editable field here and defaults to zero."),
     ("Why is my real bill different from this estimate?", "The real bill can include FPA, quarterly tariff adjustments, the financing cost surcharge, meter rent and arrears, which vary by month and DISCO. This tool estimates from the base tariff and fixed charges per S.R.O. 279(I)/2026 only."),
     ("Does this work for LESCO, IESCO and K-Electric?", "Yes, the same notified national tariff applies across DISCOs and K-Electric, and the rates and fixed charges on this page are editable in case a future notification changes them.")],
    True)

TOOLS["marla-kanal-converter"] = _tool(
    "marla-kanal-converter", "pakistan-calculators", "Marla / Kanal Converter", "🏠",
    "Convert Marla, Kanal, square feet, square yards, metres and acres instantly.",
    "This marla to kanal converter handles every land unit used in Pakistan property dealing. Enter any value, choose its unit, and get Marla, Kanal, square feet, square yards (gaj), square metres and acres in one table.",
    """
<label for="a-value">Area value</label>
<input id="a-value" type="number" inputmode="numeric" enterkeyhint="done" min="0" value="1">
<label for="a-from">From unit</label>
<select id="a-from">
  <option value="kanal" selected>Kanal</option><option value="marla">Marla</option>
  <option value="sqft">Square Feet</option><option value="sqyard">Square Yard (Gaj)</option>
  <option value="sqm">Square Metre</option><option value="acre">Acre</option>
</select>
<button class="btn" id="a-calc" type="button">Convert</button>
<div class="result" id="a-result" role="status" aria-live="polite"></div>
""",
    ["Type the area you know, for example 10 in Marla.",
     "Choose the unit of that value from the list.",
     "Press Convert and read every other unit in the result table."],
    "All conversions go through square feet: 1 Marla = 272.25 sq ft, 1 Kanal = 20 Marla (5,445 sq ft), 1 Acre = 8 Kanal, 1 square yard = 9 sq ft and 1 square metre = 10.7639 sq ft. Note: in a few areas a smaller Marla of 225 sq ft is used locally, if your documents use that standard, confirm with your local records.",
    "Example: 1 Kanal = 20 Marla = 5,445 square feet = 605 square yards = about 505.86 square metres.",
    [("How many Marla are in one Kanal?", "There are exactly 20 Marla in 1 Kanal, using the standard Marla of 272.25 square feet."),
     ("How many square feet are in one Marla?", "One standard Marla is 272.25 square feet (16.5 × 16.5 feet). Some localities historically use a 225 sq ft Marla, so check your property documents."),
     ("How many Kanal are in one Acre?", "One acre equals 8 Kanal, which is 160 Marla or 43,560 square feet."),
     ("What is a Gaj in land measurement?", "Gaj is the local name for a square yard. One square yard equals 9 square feet, so 1 Marla is 30.25 Gaj."),
     ("Is 5 Marla a common plot size?", "Yes, 5 Marla (1,361.25 sq ft), 10 Marla and 1 Kanal are the most common residential plot sizes in Pakistan.")],
    False,
    """<h3>Quick conversion table</h3>
<table><tr><th>Unit</th><th>Marla</th><th>Square Feet</th></tr>
<tr><td>1 Marla</td><td>1</td><td>272.25</td></tr>
<tr><td>5 Marla</td><td>5</td><td>1,361.25</td></tr>
<tr><td>10 Marla</td><td>10</td><td>2,722.5</td></tr>
<tr><td>1 Kanal</td><td>20</td><td>5,445</td></tr>
<tr><td>1 Acre</td><td>160</td><td>43,560</td></tr></table>""")

TOOLS["iban-generator"] = _tool(
    "iban-generator", "pakistan-calculators", "IBAN Generator", "🏦",
    "Generate a Pakistani IBAN from your bank account number, and validate any PK IBAN, free, in your browser.",
    "This IBAN generator Pakistan bank customers can use builds the full 24-character IBAN from your account number: pick your bank, type the account number, and get the IBAN with its check digits worked out for you. On the same page there is an IBAN validator: paste any Pakistani IBAN and it tells you whether the IBAN is genuinely valid and which bank it belongs to. Your account number never leaves your device, everything is calculated in your browser and nothing is sent or saved anywhere.",
    """
<label for="ib-bank">Select your bank</label>
<select id="ib-bank"><option value="">Select your bank</option></select>
<label for="ib-account">Account number</label>
<input id="ib-account" type="text" inputmode="numeric" autocomplete="off" placeholder="Your account number (up to 16 digits)">
<p class="small">Type the full account number exactly as your bank shows it, including any branch code at the start. Shorter numbers are padded with zeros at the start automatically, the way IBANs are built.</p>
<button class="btn" id="ib-go" type="button">Generate IBAN</button>
<button class="btn" id="ib-clear" type="button">Clear</button>
<div class="result" id="ib-result" role="status" aria-live="polite"></div>
<h3>IBAN validator: check an IBAN</h3>
<label for="ib-check-input">IBAN to check</label>
<input id="ib-check-input" type="text" autocomplete="off" placeholder="PK36 .... .... .... .... .... ....">
<button class="btn" id="ib-check-go" type="button">Validate IBAN</button>
<div class="result" id="ib-check-result" role="status" aria-live="polite"></div>
""",
    ["Pick your bank from the list and type your full account number, then press Generate IBAN.",
     "Copy the IBAN and use it wherever a bank, employer or payment service asks for your IBAN.",
     "To check an IBAN someone sent you, paste it in the validator on this page and press Validate IBAN."],
    "A Pakistani IBAN has 24 characters: PK for Pakistan, 2 check digits, a 4-letter bank code (the first four letters of the bank's SWIFT code) and a 16-digit account number. The check digits come from the MOD-97 calculation in the State Bank of Pakistan's IBAN standard: the bank code and the padded account number are converted to a long number, and the check digits are chosen so that the whole IBAN, rearranged, divides by 97 with remainder 1. The validator runs that same MOD-97 test, which is why a single wrong digit anywhere makes an IBAN fail. One caution: a few banks build the 16 digits from a branch code plus a shorter account number in their own way, so if your bank prints your IBAN in its app or on your statement, prefer that one. This generator follows the standard rule, and the disclaimer below applies.",
    "Example: a Meezan Bank account number 12345678901234 becomes the IBAN PK02 MEZN 0012 3456 7890 1234.",
    [("What is an IBAN?", "IBAN is the International Bank Account Number, a standard format for a bank account used for transfers in Pakistan and abroad. In Pakistan it is always 24 characters and starts with PK."),
     ("Is it safe to type my account number here?", "Yes. The calculation runs entirely in your browser, on your own device. Your account number is never sent to PakToolkit or anywhere else, and nothing you type is saved. Close the tab and it is gone."),
     ("Which banks does the generator cover?", "25 Pakistani banks and wallets, including Meezan, HBL, UBL, MCB, Allied, Bank Alfalah, National Bank, BankIslami, Dubai Islamic and Easypaisa Bank. The validator checks any Pakistani IBAN, not just these, and names the bank for every bank code we know."),
     ("My generated IBAN looks different from the one in my bank app. Why?", "Some banks build the 16 digits from a branch code plus your account number in their own format, which can differ from the standard padding this generator uses. Always prefer the IBAN your bank itself gives you for important payments, and use this tool as a quick check."),
     ("What does the validator actually check?", "It checks the length and format, runs the MOD-97 check-digit test that every real IBAN must pass, and reads the 4-letter bank code to name the bank and show the account number inside the IBAN.")],
    False,
    """<h3>Disclaimer</h3>
<p class="note">This is an independent tool and is not affiliated with any bank. IBANs are generated with the standard State Bank of Pakistan format and the MOD-97 check, but always verify the IBAN with your bank, or in your bank's own app, before relying on it for an important payment.</p>""")

TOOLS["gazette-searcher"] = _tool(
    "gazette-searcher", "pakistan-calculators", "Result Gazette Searcher", "🎓",
    "Check any board result by name: search the official result gazette by name, father's name or roll number, free and private, inside your browser.",
    "Check any board result by name, free and private. Pick your board below, the official gazette is read right here on your device, and you can search by name, father's name or roll number. Nothing is uploaded and nothing is stored.",
    """
<style>
.gz-live-btn{display:block;width:100%;text-align:left;background:var(--green);color:#fff;border:3px solid var(--ink);padding:16px 14px;font-size:1.05rem;font-weight:700;cursor:pointer;margin:10px 0;min-height:58px;font-family:inherit}
.gz-live-btn:active{filter:brightness(.85);transform:translateY(2px)}
.gz-live-btn[disabled]{opacity:.65;cursor:wait}
.gz-pending-row{border:2px dashed var(--muted);color:var(--muted);padding:10px 12px;margin:6px 0;background:var(--card)}
@keyframes gzpulse{from{width:6%}to{width:38%}}
.gz-ind{animation:gzpulse 1.1s ease-in-out infinite alternate}
</style>
<h3>Gazette library: pick your board</h3>
<div id="gz-boards"></div>
<div id="gz-loadbox" hidden>
<p class="small" id="gz-loadlabel">Preparing...</p>
<div style="border:2px solid var(--ink);height:18px;background:#fff"><div id="gz-bar1" style="height:100%;width:0%;background:var(--green)"></div></div>
<p class="small" id="gz-loadlabel2"></p>
<div style="border:2px solid var(--ink);height:18px;background:#fff"><div id="gz-bar2" style="height:100%;width:0%;background:var(--marigold)"></div></div>
<p class="small" id="gz-status" role="status" aria-live="polite"></p>
</div>
<div id="gz-fallback" hidden>
<p class="note" id="gz-fallback-text"></p>
</div>
<h3>More boards</h3>
<div id="gz-pending"></div>
<div id="gz-searchbox" hidden>
<h3>Search the gazette</h3>
<label for="gz-name">Student name</label>
<input id="gz-name" type="text" autocomplete="off" placeholder="e.g. Ayesha Batool">
<label for="gz-father">Father's name (optional)</label>
<input id="gz-father" type="text" autocomplete="off" placeholder="Optional, makes the match exact">
<p class="small">If a search with the father's name finds nothing, clear that box and search by name only.</p>
<label for="gz-roll">Roll number</label>
<input id="gz-roll" type="text" inputmode="numeric" autocomplete="off" placeholder="e.g. 100473">
<div class="result" id="gz-results" role="status" aria-live="polite"></div>
</div>
""",
    ["Pick your board above, wait while the gazette is read, then search by name or roll number."],
    "Every board publishes its full result as a gazette: one PDF listing every candidate roll number wise, with names and results. This tool loads that PDF with pdf.js, a free library that runs in your browser, and reads it page by page, keeping only the text of each student's entry. Because the reading happens on your device, the gazette file is never uploaded to PakToolkit and never stored anywhere. Name matching is forgiving about spellings: Muhammad, Mohammad and Muhammed are treated as the same name, and a name can be typed in part. Boards change their gazette links every season, so the library above is checked and refreshed each result wave, and only official board files are listed. On result days the board websites are often slow or down under traffic; once a gazette is loaded here, searching it needs no board website at all.",
    "Example: in the BISE Lahore SSC 2nd Annual 2026 gazette, typing the name Ayesha Batool finds roll number 100473 with the result PASS 835 B.",
    [("How can I check a board result by name?", "Load your board's gazette above, then type the student's name in the search box. Boards do not offer name search on their own websites, so the gazette is the official way to find a result by name."),
     ("Is anything uploaded or saved?", "No. The gazette is read inside your browser, on your own phone or computer. PakToolkit receives nothing, stores nothing, and the search results never leave your device."),
     ("Why is my board missing from the library?", "Boards publish gazette files on their own websites and the links change every season. Each board is added as soon as its official gazette file for the latest result is live and verified. Until then, the board is shown above as coming in the next result wave."),
     ("The search shows many students with the same name. What should I do?", "Add the father's name in its box to narrow the match, or search by roll number if you have it. The gazette entry itself is always shown in full, so you can confirm the right student."),
     ("Does the father's name search work for every gazette?", "Only where the gazette prints father's names. Some boards print names and roll numbers only. If a search with the father's name finds nothing, clear that box and search by name alone."),
     ("Is this the official result?", "The gazette itself is the board's own published record, and this tool only searches it. For admissions and official use, the result card issued by your board is the final document.")],
    False,
    """<h3>Disclaimer</h3>
<p class="note">This is an independent tool and is not affiliated with any board of intermediate and secondary education. Gazettes are published by the boards as a notice only, with errors and omissions excepted. Always confirm an important result with your board's official result card.</p>""")

TOOLS["salary-tax-calculator-pakistan"] = _tool(
    "salary-tax-calculator-pakistan", "pakistan-calculators", "Salary Tax Calculator 2026-27", "🧾",
    "Income tax on your salary with the 2026-27 slabs (Finance Act 2026). No surcharge for salaried individuals.",
    "This salary tax calculator Pakistan employees can trust uses the Finance Act 2026 slabs for tax year 2026-27. Enter your monthly or annual salary and see the tax and your take-home pay. The Section 4AB surcharge no longer applies to salaried individuals.",
    """
<label for="t-monthly">Monthly salary (Rs)</label>
<input id="t-monthly" type="number" inputmode="numeric" enterkeyhint="done" min="0" value="100000">
<label for="t-annual">OR annual salary (Rs), leave monthly if you prefer</label>
<input id="t-annual" type="number" inputmode="numeric" enterkeyhint="done" min="0" placeholder="Optional, overrides monthly × 12">
<button class="btn" id="t-calc" type="button">Calculate tax</button>
<div class="result" id="t-result" role="status" aria-live="polite"></div>
""",
    ["Enter your gross monthly salary, or your annual salary in the second box.",
     "Press Calculate tax.",
     "Read your annual and monthly tax and your take-home salary."],
    "Salaried tax for 2026-27 is slab-based: no tax up to Rs 600,000 a year; 1% on the part between Rs 600,000 and Rs 1,200,000; then fixed amounts plus 11%, 20%, 25%, 29%, 32% and 35% on the parts in the higher slabs. The Section 4AB surcharge of 9% of the tax no longer applies to salaried individuals from tax year 2026-27, the calculator adds no surcharge at any income. These are the 2026-27 slabs under the Finance Act 2026; tax is normally withheld monthly by your employer.",
    "Example: a monthly salary of Rs 100,000 is Rs 1,200,000 a year. Tax = 1% of the Rs 600,000 above the exempt slab = Rs 6,000 per year, just Rs 500 a month; take-home is Rs 99,500 a month.",
    [("What is the tax-free salary limit in Pakistan for 2026-27?", "Salaried income up to Rs 600,000 per year (Rs 50,000 per month) is exempt from income tax in tax year 2026-27."),
     ("How much tax is deducted on a Rs 100,000 monthly salary?", "Rs 100,000 a month is Rs 1,200,000 a year, which gives a tax of Rs 6,000 per year, Rs 500 per month."),
     ("What is the Section 4AB surcharge?", "From tax year 2026-27 the Section 4AB surcharge of 9% no longer applies to salaried individuals, it was abolished for them under the Finance Act 2026. This calculator therefore adds no surcharge at any income level."),
     ("Are salaried and non-salaried tax slabs the same?", "No. Salaried individuals have their own slab table, which is more favourable at lower incomes. This calculator uses the salaried table only."),
     ("Is this the final tax I will pay?", "It is an accurate estimate on salary alone. Other income, tax credits, deductible allowances and adjustments by your employer or in your annual return can change the final figure.")],
    True)

TOOLS["mdcat-aggregate-calculator"] = _tool(
    "mdcat-aggregate-calculator", "pakistan-calculators", "MDCAT Aggregate Calculator", "🩺",
    "Your MDCAT aggregate from Matric, FSc and MDCAT marks, 10/40/50 formula.",
    "This MDCAT aggregate calculator works out your merit aggregate exactly the way admissions do: 10% Matric, 40% FSc and 50% MDCAT. Enter obtained and total marks for each and see your aggregate percentage instantly.",
    """
<div class="row2"><div><label for="m-mat-o">Matric, obtained marks</label><input id="m-mat-o" type="number" inputmode="numeric" enterkeyhint="done" min="0" value="900"></div>
<div><label for="m-mat-t">Matric, total marks</label><input id="m-mat-t" type="number" inputmode="numeric" enterkeyhint="done" min="1" value="1100"></div></div>
<div class="row2"><div><label for="m-fsc-o">FSc, obtained marks</label><input id="m-fsc-o" type="number" inputmode="numeric" enterkeyhint="done" min="0" value="950"></div>
<div><label for="m-fsc-t">FSc, total marks</label><input id="m-fsc-t" type="number" inputmode="numeric" enterkeyhint="done" min="1" value="1100"></div></div>
<div class="row2"><div><label for="m-md-o">MDCAT, obtained marks</label><input id="m-md-o" type="number" inputmode="numeric" enterkeyhint="done" min="0" value="170"></div>
<div><label for="m-md-t">MDCAT, total marks</label><input id="m-md-t" type="number" inputmode="numeric" enterkeyhint="done" min="1" value="200"></div></div>
<button class="btn" id="m-calc" type="button">Calculate aggregate</button>
<div class="result" id="m-result" role="status" aria-live="polite"></div>
""",
    ["Enter your Matric obtained and total marks.",
     "Enter your FSc obtained and total marks, then your MDCAT marks.",
     "Press Calculate aggregate to see your merit percentage and each part's contribution."],
    "Aggregate = (Matric % × 10%) + (FSc % × 40%) + (MDCAT % × 50%). Each exam is first converted to a percentage, then weighted. Because MDCAT carries half the total weight, a small MDCAT improvement moves the aggregate more than the same improvement in Matric.",
    "Example: Matric 900/1100 (81.82%), FSc 950/1100 (86.36%), MDCAT 170/200 (85%) gives 8.18 + 34.55 + 42.50 = 85.23% aggregate.",
    [("What is the MDCAT aggregate formula?", "Matric counts 10%, FSc counts 40% and MDCAT counts 50%. Each is taken as a percentage of its total marks before weighting."),
     ("How much MDCAT score do I need for a good aggregate?", "It depends on your Matric and FSc marks, but because MDCAT is 50% of the aggregate, most students need 85% or above in MDCAT to stay competitive for public-sector colleges."),
     ("Does this calculator work for all provinces?", "The 10/40/50 weighting is the standard formula used for MDCAT admissions across Pakistan. Always confirm the current year's policy with the admitting university."),
     ("Can I use marks from improvement exams?", "Yes, enter whichever final marks appear on your result cards; the formula is the same.")],
    False)

TOOLS["zakat-calculator"] = _tool(
    "zakat-calculator", "pakistan-calculators", "Zakat Calculator", "🌙",
    "Zakat at 2.5% on cash, gold, silver and savings, checked against the notified nisab.",
    "Use this zakat calculator Pakistan Muslims rely on before Ramadan 2027 or on their yearly Zakat date: it adds up your cash, gold, silver and other assets, deducts liabilities, checks the total against the nisab, and calculates 2.5% Zakat if nisab is reached.",
    """
<label for="z-cash">Cash in hand + bank balances (Rs)</label><input id="z-cash" type="number" inputmode="numeric" enterkeyhint="done" min="0" value="0">
<label for="z-gold">Value of gold owned (Rs)</label><input id="z-gold" type="number" inputmode="numeric" enterkeyhint="done" min="0" value="0">
<label for="z-silver">Value of silver owned (Rs)</label><input id="z-silver" type="number" inputmode="numeric" enterkeyhint="done" min="0" value="0">
<p class="small">Gold and silver are entered as rupee values, if you know the weight instead, value = weight in tola × the current price per tola.</p>
<label for="z-other">Other zakatable assets, savings, business stock, money owed to you (Rs)</label><input id="z-other" type="number" inputmode="numeric" enterkeyhint="done" min="0" value="0">
<label for="z-liab">Liabilities, debts you must repay (Rs)</label><input id="z-liab" type="number" inputmode="numeric" enterkeyhint="done" min="0" value="0">
<label for="z-nisab">Nisab (Rs, editable)</label><input id="z-nisab" type="number" inputmode="numeric" enterkeyhint="done" min="0">
<p class="small">Prefilled with the last Government-notified nisab, for 1447 AH (Ramadan 2026): Rs 503,529, based on 52.5 tola silver. The 1448 AH nisab for Ramadan 2027 is notified before Ramadan and will be updated here when announced; the field stays editable meanwhile.</p>
<button class="btn" id="z-calc" type="button">Calculate Zakat</button>
<div class="result" id="z-result" role="status" aria-live="polite"></div>
""",
    ["Add up your cash, bank balances, and the current value of gold and silver you own.",
     "Add other zakatable assets, subtract debts you must repay, and check the nisab figure.",
     "Press Calculate Zakat, if your net assets reach nisab, Zakat is 2.5% of the net amount."],
    "Zakat is 2.5% (one-fortieth) of net zakatable wealth held for a full lunar year, payable when that wealth reaches the nisab, the value of 52.5 tola silver (or 7.5 tola gold). Personal items such as your home, car and household goods are not zakatable. The nisab field is prefilled with the last Government-notified nisab, for 1447 AH (Ramadan 2026): Rs 503,529, based on 52.5 tola silver. The 1448 AH nisab for Ramadan 2027 will replace it here when the Government notifies it before Ramadan, and the field stays editable if you follow a different figure.",
    "Example: net assets of Rs 1,000,000 are above the Rs 503,529 nisab, so Zakat due = 2.5% × 1,000,000 = Rs 25,000.",
    [("What is the nisab for Zakat in 2027?", "The Government notifies the nisab for 1448 AH (Ramadan 2027) before Ramadan begins, based on the value of 52.5 tola silver. Until that figure is announced, this calculator is prefilled with the last notified nisab, for 1447 AH (Ramadan 2026): Rs 503,529, and the field is editable. This page will be updated as soon as the 1448 AH figure is notified. If your net zakatable assets are below the nisab, Zakat is not due."),
     ("How much Zakat is charged on cash and savings?", "2.5% of the total net amount, once it reaches nisab and a lunar year has passed over it."),
     ("Is Zakat due on the house I live in and my car?", "No. Your residence, personal car and household items are not zakatable. Zakat applies to cash, gold, silver, savings and trade goods beyond personal use."),
     ("Should I deduct my debts?", "Yes, money you genuinely owe and must repay is deducted before checking nisab and calculating the 2.5%."),
     ("When should Zakat be paid?", "Many people choose a fixed date in Ramadan each year. What matters is that a full lunar year (hawl) has passed over the wealth.")],
    True)

TOOLS["image-compressor-to-kb"] = _tool(
    "image-compressor-to-kb", "image-tools", "Image Compressor to KB", "🗜️",
    "Shrink a JPG or PNG to an exact KB size for online forms, without uploading it.",
    "Need to reduce photo size for a job application, admission form or portal that rejects big files? Choose your photo, set the target size in KB, and this tool recompresses it on your own device until it fits. This image compressor shrinks JPG and PNG photos to the exact KB limit your form asks for, free and with no sign-up.",
    """
<label for="c-file">Choose an image (JPG / PNG)</label><input id="c-file" type="file" accept="image/*">
<label for="c-target">Target size (KB)</label><input id="c-target" type="number" inputmode="numeric" enterkeyhint="done" min="10" value="200">
<button class="btn" id="c-go" type="button">Compress image</button>
<p id="c-status" role="status" aria-live="polite"></p>
<div class="result" id="c-result" role="status" aria-live="polite"></div>
""",
    ["Choose the image from your phone or computer.",
     "Type the target size in KB, for example 200, the limit on many Pakistani online forms.",
     "Press Compress and download the smaller JPG when it is ready."],
    "The tool first lowers the JPEG quality step by step; if the target is still not reached, it gradually reduces the image dimensions as well. Everything runs in your browser with the Canvas API, the image is never uploaded to any server.",
    "Example: a 3 MB phone photo usually compresses to under 200 KB at good readable quality, small enough for NADRA-style and university admission portals.",
    [("Why do online forms ask for images under 200 KB or 100 KB?", "Portals limit file sizes to keep uploads fast and storage small. Photos straight from a phone camera are often 2 to 5 MB, so they must be compressed first."),
     ("Will compressing reduce my photo quality?", "A little, but at typical form sizes (200 KB) the result stays clear. Documents and ID photos remain readable; very small targets like 20 KB will look softer."),
     ("Is my image uploaded to your server?", "No. Compression happens inside your browser on your device. Your files never leave your device."),
     ("Which formats can I compress?", "Any image your browser can open, JPG, PNG, WebP and most phone formats. The output is always a JPG, which gives the smallest size.")],
    False)

TOOLS["passport-size-photo-maker"] = _tool(
    "passport-size-photo-maker", "image-tools", "Passport Size Photo Maker", "🪪",
    "Make a passport size photo online free, correct 35 × 45 mm size, ready to print or upload.",
    "Use this free passport size photo maker online to create a passport size photo from any picture: it crops your photo to the official 35 × 45 mm size and exports it at 413 × 531 pixels (300 DPI), the size used for Pakistani passports, CNIC-related forms and most visa applications. It can also remove the background of your photo and replace it with plain white or blue, and make a 4-copy print sheet for the studio.",
    """
<p class="note">📸 For the best result, choose a clear, front-facing photo in good light. The tool uses a photo-grade AI model to remove the background, even a busy background, and replace it with white or blue (pick below), keeping hair edges clean. The first time you use it, the AI model downloads once (about 190 MB, so use Wi-Fi if you can); after that it stays cached, runs right on your device, and your photo is never uploaded. Tip: take earphones and loose wires off before the photo, thin wires can confuse the AI.</p>
<label for="p-file">Choose your photo</label><input id="p-file" type="file" accept="image/*">
<label for="p-zoom">Zoom (1 = auto face crop, higher = closer, lower = wider)</label>
<input id="p-zoom" type="range" min="0.7" max="2" step="0.05" value="1">
<label for="p-bg">Background</label>
<select id="p-bg">
<option value="white" selected>White, remove my background</option>
<option value="blue">Blue, remove my background</option>
<option value="keep">Keep the original background</option>
</select>
<p id="p-preload" class="note" style="display:none"></p>
<button class="btn" id="p-go" type="button">Make passport photo</button>
<button class="btn secondary" id="p-sheet" type="button">Make print sheet (4 copies, 4 × 6 inch)</button>
<p id="p-status" role="status" aria-live="polite"></p>
<div id="p-result"></div>
""",
    ["Choose a clear front-facing photo, a plain wall behind you gives the cleanest background removal.",
     "The tool finds your face and frames it automatically at the official head size. Use the zoom slider only if you want it closer or wider, and pick White, Blue or Keep original as the background.",
     "Press Make passport photo and download the 413 × 531 px JPG. For the studio, also make the print sheet, 4 copies on one 4 × 6 inch page."],
    "The standard passport photo size is 35 mm wide and 45 mm high, that is 3.5 × 4.5 cm, or 1.38 × 1.77 inches. As a digital image at print quality (300 DPI), the passport size image size is 413 × 531 pixels. The tool finds your face on your device and crops to the 35:45 ratio so your head sits at the official size, 29 to 34 mm of the 45 mm height, then exports it at exactly that size. If no face is found, it falls back to a centre crop and the zoom slider lets you frame it yourself. If you pick White or Blue, its on-device AI first removes your photo's original background and replaces it cleanly; with Keep, your original background stays as it is.",
    "Example: a waist-up photo taken at home is framed automatically, head and shoulders at the official size, with no zoom adjustment needed.",
    [("What is the passport size photo size in mm, cm, inches and pixels?", "The passport photo size is 35 × 45 mm, which is 3.5 × 4.5 cm or 1.38 × 1.77 inches. As a digital image at 300 DPI it is 413 × 531 pixels, exactly the size this tool makes. This is the size used in Pakistan for passports and CNIC-related forms."),
     ("How can I make a passport size photo online for free?", "Upload any clear front-facing photo above, the tool finds your face and frames it automatically, choose a white or blue background and press Make passport photo. The finished JPG downloads straight away, free, with no sign-up and no watermark."),
     ("Can I take my passport photo with a phone?", "Yes. A normal phone selfie, or a photo someone takes of you against a wall, both work, the tool crops the picture to the passport ratio and can replace the background with plain white or blue using its on-device AI model."),
     ("Can I use this photo for online forms?", "Yes, the JPG is sized for both printing and uploading. If a form also has a KB limit, run the result through our Image Compressor to KB tool."),
     ("What background should a passport photo have?", "A plain white background is the standard requirement (some forms ask for blue). This tool removes your photo's background with a photo-grade AI matting model, it works on busy backgrounds too, not just plain walls, and keeps hair edges clean, and replaces it with white or blue. The AI model downloads once (about 190 MB) and then runs entirely on your device; your photo is never uploaded."),
     ("Is my photo uploaded anywhere?", "No. The crop is made in your browser; your files never leave your device.")],
    False,
    """
<h2>Pakistan passport photo requirements</h2>
<table class="reqtable">
<tr><th>Photo size (print)</th><td>35 × 45 mm (3.5 × 4.5 cm, or 1.38 × 1.77 inches)</td></tr>
<tr><th>This tool's output</th><td>413 × 531 pixels at 300 DPI, exactly the print size above</td></tr>
<tr><th>Head size</th><td>29 to 34 mm from chin to the top of the head, about 64 to 76% of the photo's height</td></tr>
<tr><th>Background</th><td>Plain white</td></tr>
<tr><th>Online upload (DGIP e-Services Portal)</th><td>JPG or PNG, and the file must not exceed 20 KB</td></tr>
<tr><th>Photo age</th><td>Taken within the last 6 months</td></tr>
</table>
<p class="small">Requirements as published on the Directorate General of Immigration &amp; Passports (DGIP) photo requirements page, checked December 2026. Portals can change their rules, so confirm on the portal before you submit, and if your file must fit a KB limit, shrink it free with our <a href="/image-compressor-to-kb/">Image Compressor to KB</a>.</p>
""")

TOOLS["background-remover"] = _tool(
    "background-remover", "image-tools", "Background Remover", "✂️",
    "Remove the background from any photo with AI, free in your browser. Transparent PNG, or a white or blue background.",
    "Remove the background from any photo with this free AI background remover: portraits, product photos, pictures for forms and listings. You get a clean transparent PNG, or the photo on a plain white or blue background, in one click. The AI runs entirely in your browser, so your photo never leaves your device.",
    """
<p class="note">This tool uses the same photo-grade AI model as our passport photo maker: it removes even a busy background and keeps hair edges clean. The first time you use it, the AI model downloads once (about 190 MB, so use Wi-Fi if you can); after that it stays cached, runs right on your device, and your photo is never uploaded. Tip: take earphones and loose wires off before the photo, thin wires can confuse the AI.</p>
<label for="bg-file">Choose your photo</label><input id="bg-file" type="file" accept="image/*">
<label for="bg-mode">New background</label>
<select id="bg-mode">
<option value="transparent" selected>Transparent (PNG)</option>
<option value="white">White</option>
<option value="blue">Blue</option>
</select>
<p id="bg-preload" class="note" style="display:none"></p>
<button class="btn" id="bg-go" type="button">Remove background</button>
<p id="bg-status" role="status" aria-live="polite"></p>
<div id="bg-result"></div>
""",
    ["Choose the photo whose background you want to remove.",
     "Pick the new background: transparent, white or blue.",
     "Press Remove background and wait for the AI to finish (the first time, the model downloads once).",
     "Download the finished photo as a PNG (transparent) or JPG (white or blue)."],
    "The tool runs a photo-grade AI matting model, the same tested engine as our passport size photo maker, directly in your browser. The model reads the photo, works out which pixels belong to the subject and which to the background, including fine edges like hair, and cuts the subject out. The first time, the model downloads once (about 190 MB) and is then cached on your device, so later photos process right away, even offline. Very large photos are scaled to at most 1536 pixels on the longest side so the AI runs smoothly on phones. Nothing is uploaded: there is no server in this process at all.",
    "Example: a shirt photographed on a busy shop counter becomes a clean transparent PNG, ready to place on a white product page or a marketplace listing.",
    [("Is this background remover really free?", "Yes, completely free, with no sign-up, no watermark and no limit on how many photos you process."),
     ("Are my photos uploaded anywhere?", "No. The AI model runs inside your browser, on your own device. Your photo is never sent to PakToolkit or anywhere else, and nothing is stored."),
     ("Why is there a big download the first time?", "The AI model is about 190 MB and downloads once, the first time you use the tool. After that it stays cached on your device and every photo is processed right away, even offline. Use Wi-Fi for the first download if you can."),
     ("Which photos work best?", "Clear photos with the subject in good light work best. The model handles busy backgrounds and hair edges well; very thin objects like loose wires, and transparent items like glass or veils, can be harder for any AI."),
     ("What size is the result?", "The result keeps your photo's proportions, scaled to at most 1536 pixels on the longest side. Transparent results download as PNG; white and blue results download as JPG."),
     ("How is this different from the passport photo maker?", "The passport photo maker uses this same AI, then also crops to the official 35 × 45 mm passport size and can make a print sheet. This tool only removes or replaces the background, at your photo's own proportions.")],
    False,
    "")

TOOLS["image-converter"] = _tool(
    "image-converter", "image-tools", "Image Converter", "🔄",
    "Convert images between JPG, PNG and WebP formats in your browser.",
    "Use this image converter jpg to png, PNG to JPG or anything to WebP, without installing an app. Choose a file, pick the output format, and download the converted image, all on your own device.",
    """
<label for="v-file">Choose an image</label><input id="v-file" type="file" accept="image/*">
<label for="v-format">Convert to</label>
<select id="v-format"><option value="image/jpeg">JPG</option><option value="image/png">PNG</option><option value="image/webp">WebP</option></select>
<button class="btn" id="v-go" type="button">Convert image</button>
<p id="v-status" role="status" aria-live="polite"></p>
<div class="result" id="v-result" role="status" aria-live="polite"></div>
""",
    ["Choose the image you want to convert.",
     "Select the output format, JPG, PNG or WebP.",
     "Press Convert and download the new file."],
    "The image is drawn onto a browser canvas and re-encoded in the chosen format. JPG gives the smallest files for photos, PNG keeps sharp edges and transparency, and WebP usually gives the best size-to-quality balance. Transparent areas become white when converting to JPG, because JPG has no transparency.",
    "Example: a 1.2 MB PNG screenshot typically converts to a JPG of about 150 to 250 KB at quality 0.92.",
    [("Which format is smallest for photos?", "WebP is usually smallest, with JPG close behind and universally accepted. PNG is best for screenshots, logos and images with transparency."),
     ("Why did my transparent image get a white background?", "JPG and (in this tool) flattened WebP do not keep transparency in the same way; transparent pixels are placed on white. Choose PNG output to keep transparency."),
     ("Is there a file size limit?", "There is no server limit because nothing is uploaded. Very large images (50 MP+) may be slow on older phones."),
     ("Are my images uploaded?", "No. Conversion happens in your browser; your files never leave your device.")],
    False)

TOOLS["pdf-editor"] = _tool(
    "pdf-editor", "pdf-tools", "PDF Editor", "\u270f\ufe0f",
    "Click any text in a PDF and change it, privately, in your browser.",
    "Edit PDF online free, click the text inside your PDF and change it in place: fix a name, a date or an amount without re-making the whole document. This free PDF editor works on text-based PDFs, matches the original font size and colour as closely as possible, and also lets you add new text anywhere on the page. Like every PakToolkit tool, it runs 100% in your browser, your document is never uploaded to a server, and nothing is saved anywhere.",
    """
<label for="pe-file">Choose a PDF file</label>
<input id="pe-file" type="file" accept="application/pdf">
<div id="pe-bar" class="pe-bar" hidden>
<button class="btn" id="pe-prev" type="button">&larr; Prev</button>
<span id="pe-pageno"></span>
<button class="btn" id="pe-next" type="button">Next &rarr;</button>
<button class="btn" id="pe-add" type="button">+ Add text</button>
<label>Font <select id="pe-font"><option value="helv">Helvetica (sans)</option><option value="times">Times (serif)</option><option value="courier">Courier (mono)</option></select></label>
<label>Size <input id="pe-size" type="number" value="14" min="6" max="96" style="width:64px"></label>
<label>Colour <input id="pe-color" type="color" value="#000000"></label>
<label><input type="checkbox" id="pe-bold"> Bold</label>
</div>
<div id="pe-wrap" class="pe-wrap" hidden><canvas id="pe-canvas"></canvas><div id="pe-overlay" class="pe-overlay"></div></div>
<p id="pe-note" class="small"></p>
<button class="btn" id="pe-export" type="button" hidden>Download edited PDF</button>
<p id="pe-status"></p>
<div id="pe-result"></div>
""",
    ["Choose the PDF you want to edit, it opens right here on the page; nothing is uploaded.",
     "Click any line of text to change it. Use + Add text, then click anywhere on the page, to write something new.",
     "Move between pages with Prev / Next, make all your changes, then press Download edited PDF."],
    "When you open a PDF, an open-source reader (PDF.js) loads in your browser and reads the page: every line of real text, its position, its font name and size. The colour of each line is sampled from the rendered page. When you change a line, the editor covers the old text with a patch in the page's own background colour and writes your new text over it at the same size, in the closest matching standard font (the Helvetica, Times or Courier family) and the sampled colour, using the pdf-lib library. Added text is written the same way, with the font, size and colour you picked. Everything happens on your device, the file never leaves it.",
    "Example: an application form PDF prints your name as 'Mohammad Sufyan' when it should be 'Muhammad Sufyan', click the name, correct it, and download the fixed PDF.",
    [("Is my PDF uploaded to a server?", "No. The editor runs entirely in your browser, your file never leaves your device, and nothing you type is stored or sent anywhere."),
     ("Will the edited text look exactly like the original font?", "Very close, but not identical. The editor reads the original font's name, size and colour and writes the new text in the closest matching standard font at the same size and colour. On most documents the change is hard to spot, but it is a close match, not the document's original embedded font."),
     ("Can I edit a scanned PDF?", "Not yet. A scanned page is a photograph, it has no real text inside to click. This editor works on PDFs with selectable text, and it will tell you when a page has no text. OCR editing for scanned PDFs is planned for this tool."),
     ("Can I add new text, or only change existing text?", "Both. Click existing text to change it, or press + Add text and click anywhere on the page to place new text with your choice of font, size and colour.")],
    "Edits are written into a new PDF, your original file is never changed. Edited passages use the closest standard font, so check the downloaded result before using it for official purposes. Very large PDFs can be slow on phones.",
)

TOOLS["merge-pdf"] = _tool(
    "merge-pdf", "pdf-tools", "Merge PDF", "📎",
    "Combine several PDFs into one file, privately, in your browser.",
    "Merge PDF online free without handing your documents to a stranger's server. Select two or more PDFs, press Merge, and download one combined file. The files are joined inside your browser in the order you selected them.",
    """
<label for="mp-files">Choose PDF files (2 or more)</label>
<input id="mp-files" type="file" accept="application/pdf" multiple>
<button class="btn" id="mp-go" type="button">Merge PDFs</button>
<p id="mp-status"></p>
<div id="mp-result"></div>
""",
    ["Select all the PDF files you want to combine.",
     "Check the file names shown, pages will be added in that order.",
     "Press Merge PDFs and download the combined file."],
    "When you press Merge, a small open-source PDF library (pdf-lib) is loaded on demand and runs entirely in your browser tab. Each source PDF's pages are copied into one new document. Nothing is uploaded, stored or tracked.",
    "Example: combine a CNIC scan PDF, a degrees PDF and an experience letter PDF into one file for a job application portal that accepts a single upload.",
    [("Is it safe to merge private documents here?", "Yes, the merging happens on your device. Your PDFs are never uploaded to a server, so bank statements, ID documents and certificates stay private."),
     ("In what order are the PDFs merged?", "In the order the files are listed after selection. On most phones and computers that is the order you tapped them."),
     ("Is there a limit on file size or pages?", "Only your device's memory. Typical application documents (a few MB each) merge quickly."),
     ("Why did merging fail?", "A file may be corrupted, password-protected, or the PDF library could not load because of a connection problem. You will see a clear message, fix the file or connection and try again.")],
    False)

TOOLS["split-pdf"] = _tool(
    "split-pdf", "pdf-tools", "Split PDF", "✂️",
    "Extract the pages you need from a PDF into a new, smaller file.",
    "Split PDF online free by extracting only the pages you need. Enter a page range like 1-3, 5 and download a new PDF with just those pages, processed privately in your browser, never uploaded.",
    """
<label for="sp-file">Choose a PDF file</label><input id="sp-file" type="file" accept="application/pdf">
<label for="sp-range">Pages to extract (e.g. 1-3, 5, 8-10)</label>
<input id="sp-range" type="text" value="1-3" placeholder="1-3, 5">
<button class="btn" id="sp-go" type="button">Extract pages</button>
<p id="sp-status"></p>
<div id="sp-result"></div>
""",
    ["Choose the PDF you want to split.",
     "Type the pages to keep, using ranges and commas, for example 1-3, 5.",
     "Press Extract pages and download the new smaller PDF."],
    "A PDF library (pdf-lib) loads on demand in your browser, reads the page count, copies only the pages in your range into a fresh document, and offers it as a download. Invalid page numbers are ignored safely, and the tool tells you if no valid pages remain.",
    "Example: from a 20-page bank statement, extract pages 1-2 only for an application that asks for the summary pages.",
    [("How do I write the page range?", "Use commas for separate pages and hyphens for ranges: 1-3, 5, 8-10 extracts pages 1, 2, 3, 5, 8, 9 and 10."),
     ("Is my PDF uploaded to a server?", "No. Splitting happens in your browser on your device."),
     ("Can I split a password-protected PDF?", "No, protected files must be unlocked first with their password in another app."),
     ("Will the extracted PDF keep its quality?", "Yes. Pages are copied exactly as they are, no re-compression or quality loss.")],
    False)

TOOLS["jpg-to-pdf"] = _tool(
    "jpg-to-pdf", "pdf-tools", "JPG to PDF Converter", "🖼️",
    "Images to PDF, and PDF pages back to JPG, in one private tool.",
    "This free online jpg to pdf converter does both directions: turn one or more JPG/PNG images into a single PDF, or render every page of a PDF into JPG images. Everything happens in your browser, no uploads, no sign-up.",
    """
<h3>Mode 1, Images to PDF</h3>
<label for="j-files">Choose images (JPG / PNG)</label>
<input id="j-files" type="file" accept="image/jpeg,image/png" multiple>
<button class="btn" id="j-go" type="button">Convert images to PDF</button>
<p id="j-status" role="status" aria-live="polite"></p>
<div id="j-result"></div>
<h3>Mode 2, PDF to JPG</h3>
<label for="pj-file">Choose a PDF file</label>
<input id="pj-file" type="file" accept="application/pdf">
<button class="btn secondary" id="pj-go" type="button">Convert PDF pages to JPG</button>
<p id="pj-status"></p>
<div id="pj-result"></div>
""",
    ["For images to PDF: select your images and press Convert images to PDF, each image becomes one page, in order.",
     "For PDF to JPG: select a PDF and press Convert PDF pages to JPG.",
     "Download the PDF, or each page's JPG from the links that appear."],
    "Images-to-PDF uses pdf-lib (loaded on demand): each image is embedded on a page of its own size. PDF-to-JPG uses pdf.js (also loaded on demand) to render every page at double size and save it as a JPG. Both run fully in your browser.",
    "Example: photograph three pages of a form, convert them to one PDF, and upload that single file to an application portal.",
    [("Can I put several images into one PDF?", "Yes, select multiple images and they become consecutive pages of one PDF, in selection order."),
     ("What quality are the PDF-to-JPG images?", "Pages are rendered at 2× scale, which is sharp enough for sharing and re-uploading to forms."),
     ("Are my files uploaded?", "No. Both conversions run in your browser; your files never leave your device."),
     ("Which image types work for images-to-PDF?", "JPG and PNG. Other formats can be converted first with our Image Converter tool.")],
    False)

TOOLS["age-calculator"] = _tool(
    "age-calculator", "everyday-calculators", "Age & Date Difference Calculator", "🎂",
    "Exact age in years, months and days, plus the difference between any two dates.",
    "This age calculator gives your exact age, not just the year count, but years, months and days, with totals in days and weeks. It also has a date difference mode for finding the exact gap between any two dates.",
    """
<h3>Your exact age</h3>
<label for="dob">Date of birth</label><input id="dob" type="date" value="2000-01-01">
<label for="age-at">Age at date</label><input id="age-at" type="date">
<button class="btn" id="age-go" type="button">Calculate age</button>
<div class="result" id="age-result" role="status" aria-live="polite"></div>
<h3>Difference between two dates</h3>
<label for="d1">First date</label><input id="d1" type="date" value="2024-01-01">
<label for="d2">Second date</label><input id="d2" type="date">
<button class="btn secondary" id="dd-go" type="button">Calculate difference</button>
<div class="result" id="dd-result" role="status" aria-live="polite"></div>
""",
    ["Enter your date of birth.",
     "Leave 'Age at date' as today, or pick any date, a job application deadline, for example.",
     "Press Calculate age for the exact figure in years, months, days and total days."],
    "The calculator counts full calendar years first, then full months, then the remaining days, the same method used on official forms. Total days are counted exactly between the two dates, and total weeks are whole weeks within that count.",
    "Example: born on 1 January 2000, your age on 1 January 2025 is exactly 25 years, 0 months, 0 days, 9,132 days in total, including leap days.",
    [("Why do forms ask for age in years, months and days?", "Many Pakistani government job and admission forms set age limits like '25 years on the closing date'. An exact years-months-days figure shows immediately whether you are within the limit."),
     ("Does the calculator count leap years correctly?", "Yes, total days are counted from the actual calendar, so 29 February leap days are included."),
     ("Can I check my age on a future date?", "Yes. Set 'Age at date' to any future date, such as an application closing date."),
     ("What is the date difference mode for?", "It finds the exact gap between any two dates, useful for service duration, tenancy periods or counting days between events.")],
    False)

TOOLS["whatsapp-link-maker"] = _tool(
    "whatsapp-link-maker", "everyday-calculators", "WhatsApp Link Maker", "💬",
    "Create a wa.me click-to-chat link and QR code for any number, with a pre-filled message.",
    "This WhatsApp link maker turns any phone number into a click-to-chat link: customers tap it and land straight in a WhatsApp chat with you, no saving your number first. Add a pre-filled message, copy the link for your social profiles and website, or print the QR code for your shop counter.",
    """
<label for="wa-cc">Country</label>
<select id="wa-cc"></select>
<label for="wa-num">WhatsApp number</label>
<input id="wa-num" type="tel" inputmode="tel" enterkeyhint="done" placeholder="e.g. 0300 1234567" autocomplete="off">
<label for="wa-msg">Pre-filled message (optional)</label>
<textarea id="wa-msg" rows="3" placeholder="e.g. Assalam-o-Alaikum! I want to ask about…"></textarea>
<p class="small" id="wa-hint" role="status" aria-live="polite">Pick your country and type the number, your link and QR code appear here instantly. Spaces, dashes and a starting 0 are cleaned automatically.</p>
<div class="result" id="wa-result" role="status" aria-live="polite">
<p class="small">Your WhatsApp link, tap it to test, share it anywhere:</p>
<p class="wa-link"><a id="wa-link" href="#" target="_blank" rel="noopener"></a></p>
<canvas id="wa-qr-canvas" width="200" height="200" aria-hidden="true"></canvas>
<p class="small" id="wa-qr-note">Let customers scan this QR code to open the chat on their phone.</p>
<button class="btn" id="wa-copy" type="button">Copy link</button>
<button class="btn secondary" id="wa-open" type="button">Open in WhatsApp</button>
<p class="small" id="wa-note"></p>
</div>
""",
    ["Pick your country, Pakistan (+92) is selected by default.",
     "Type the WhatsApp number. Spaces, dashes and a starting 0 are cleaned automatically.",
     "Optionally type a pre-filled message, then copy the link, tap Open in WhatsApp to test it, or let customers scan the QR code."],
    "WhatsApp's click-to-chat feature opens a chat from a simple web address: wa.me followed by the full international number, with no plus sign, spaces or brackets. This maker cleans the number you type (removing spaces, dashes and the local trunk 0), adds the country code, and encodes your optional message so English or Urdu text survives the link intact. The QR code is drawn on your own device from the same link.",
    "Example: country Pakistan (+92), number 0300 1234567 and the message 'Assalam-o-Alaikum, is this item available?' gives https://wa.me/923001234567?text=Assalam-o-Alaikum%2C%20is%20this%20item%20available%3F, tapping it opens a chat with the message already typed, ready to send.",
    [("Do I need to save the number before chatting?", "No. A wa.me link opens a chat with any WhatsApp number directly, that is the whole point of click-to-chat. The person never has to be in your contacts, and your customers never have to save your number either."),
     ("Why does the link use the country code without a + sign?", "WhatsApp links must use the full international number with no +, spaces or brackets, for Pakistan that means 92 followed by the number without its starting 0. This tool cleans and formats the number for you."),
     ("Can I add a pre-filled message?", "Yes. Type it in the message box and it is added to the link, properly encoded. When someone taps the link, WhatsApp opens with your message already typed, ready for them to send."),
     ("Where can I use this link and QR code?", "Anywhere: your Instagram or Facebook bio, a Google Business profile, a website button, or the QR code printed on a flyer, shop counter or product label."),
     ("Is my phone number uploaded anywhere?", "No. The link and QR code are created inside your browser; your number is never sent to a server.")],
    False)

TOOLS["invoice-maker"] = _tool(
    "invoice-maker", "everyday-calculators", "Invoice Maker", "🧾",
    "Make a clean invoice in PKR, USD, GBP or AED, print it or save it as a PDF.",
    "This invoice maker builds a clean, professional invoice right in your browser: your name, your client, itemised rows, tax and a discount if you need them, and the total in figures and in words. Press print and only the invoice comes out, ready to save as a PDF and send to your client.",
    """
<div class="row2">
<div><label for="inv-from">Your business / your name (From)</label><input id="inv-from" type="text" placeholder="e.g. Ahmed Design Studio"></div>
<div><label for="inv-to">Bill to (client name)</label><input id="inv-to" type="text" placeholder="e.g. XYZ Traders, Lahore"></div>
</div>
<div class="row2">
<div><label for="inv-no">Invoice number</label><input id="inv-no" type="text" placeholder="INV-001"></div>
<div><label for="inv-cur">Currency</label><select id="inv-cur">
<option value="PKR" selected>PKR, Pakistani Rupee (Rs)</option>
<option value="USD">USD, US Dollar ($)</option>
<option value="GBP">GBP, British Pound (£)</option>
<option value="AED">AED, UAE Dirham (AED)</option>
</select></div>
</div>
<div class="row2">
<div><label for="inv-issue">Issue date</label><input id="inv-issue" type="date"></div>
<div><label for="inv-due">Due date</label><input id="inv-due" type="date"></div>
</div>
<h3>Items</h3>
<div id="inv-items"></div>
<button class="btn secondary" id="inv-add" type="button">+ Add item</button>
<div class="row2">
<div><label for="inv-disc">Discount % (optional)</label><input id="inv-disc" type="number" inputmode="decimal" enterkeyhint="done" min="0" step="0.1" placeholder="0"></div>
<div><label for="inv-tax">Tax % (optional)</label><input id="inv-tax" type="number" inputmode="decimal" enterkeyhint="done" min="0" step="0.1" placeholder="0"></div>
</div>
<label for="inv-notes">Notes (optional)</label>
<textarea id="inv-notes" rows="3" placeholder="Bank details, payment terms, a thank-you line…"></textarea>
<h3>Your invoice</h3>
<div class="inv-sheet" id="inv-sheet">
<div class="inv-top">
<div class="inv-biz" id="inv-p-from">Your Business Name</div>
<div class="inv-title">INVOICE</div>
</div>
<div class="inv-meta">
<div><span>Invoice no.</span><strong id="inv-p-no">-</strong></div>
<div><span>Issue date</span><strong id="inv-p-issue">-</strong></div>
<div><span>Due date</span><strong id="inv-p-due">-</strong></div>
</div>
<div class="inv-billto"><span>Bill to</span><strong id="inv-p-to">Client Name</strong></div>
<table class="inv-table"><thead><tr><th>Description</th><th class="num">Qty</th><th class="num">Rate</th><th class="num">Amount</th></tr></thead><tbody id="inv-p-items"></tbody></table>
<div class="inv-totals">
<div><span>Subtotal</span><strong id="inv-p-sub">Rs 0.00</strong></div>
<div id="inv-p-disc-row" style="display:none"><span id="inv-p-disc-label">Discount</span><strong id="inv-p-disc">− Rs 0.00</strong></div>
<div id="inv-p-tax-row" style="display:none"><span id="inv-p-tax-label">Tax</span><strong id="inv-p-tax">Rs 0.00</strong></div>
<div class="inv-grand"><span>Grand total</span><strong id="inv-p-total">Rs 0.00</strong></div>
</div>
<p class="inv-words">Amount in words: <span id="inv-p-words"></span></p>
<div id="inv-p-notes-wrap" style="display:none"><h4>Notes</h4><p id="inv-p-notes"></p></div>
<p class="inv-foot small">Made with the free PakToolkit Invoice Maker, paktoolkit.top</p>
</div>
<button class="btn" id="inv-print" type="button">Print / Save as PDF</button>
<p class="small">Printing shows only the invoice above, the form and the rest of this page stay off the paper.</p>
""",
    ["Fill in your business name and your client's name, pick the currency, and check the invoice number and dates.",
     "Add your items with quantities and rates, amounts and totals update as you type.",
     "Add a discount or tax percentage if they apply, then press Print / Save as PDF for a clean copy."],
    "Every line item multiplies quantity by rate, and the amounts add up to the subtotal. If you enter a discount percentage it comes off the subtotal first, and tax is then charged on the reduced amount, the same order most accountants use. Totals are formatted for the currency you pick, and the grand total is also written out in words, as on a formal invoice.",
    "Example: 2 × 'Logo design' at Rs 15,000 plus 1 × 'Business cards printing' at Rs 4,500 gives a subtotal of Rs 34,500. With 5% tax and no discount, the grand total is Rs 36,225, written out as 'Thirty-Six Thousand Two Hundred Twenty-Five Pakistani Rupees Only'.",
    [("How do I save the invoice as a PDF?", "Press Print / Save as PDF and choose 'Save as PDF' in your browser's print window. Only the invoice prints, the form and the rest of the page are left out."),
     ("Which currencies are supported?", "Pakistani Rupees (PKR), US Dollars (USD), British Pounds (GBP) and UAE Dirhams (AED), each with its own symbol and number format, useful when billing clients abroad."),
     ("How are discount and tax calculated?", "The discount comes off the subtotal first, then tax is charged on the discounted amount. Both are optional, leave them empty and the grand total is simply the subtotal."),
     ("Is my invoice data stored anywhere?", "No. The invoice is built entirely in your browser. Nothing is uploaded or saved, when you close the page the details are gone, so print or save your PDF before leaving."),
     ("Can I add my logo?", "Not in this version, the invoice stays clean and text-based, with your business name at the top in place of a logo.")],
    False)

TOOLS["email-signature-maker"] = _tool(
    "email-signature-maker", "everyday-calculators", "Email Signature Maker", "✉️",
    "A professional email signature with your name, role and contact details, copy-ready HTML.",
    "This email signature maker builds a clean, professional email footer from your details: your name, job title, company, phone, email and website, with an optional photo or logo. See the live preview as you type, then copy the ready HTML and paste it into Gmail, Outlook or any email app.",
    """
<label for="es-name">Your name</label>
<input id="es-name" type="text" placeholder="e.g. Ahmed Khan" value="Ahmed Khan">
<label for="es-role">Role / job title</label>
<input id="es-role" type="text" placeholder="e.g. Sales Manager" value="Sales Manager">
<label for="es-company">Company</label>
<input id="es-company" type="text" placeholder="e.g. Ahmed Design Studio" value="Ahmed Design Studio">
<div class="row2">
<div><label for="es-phone">Phone</label><input id="es-phone" type="tel" placeholder="e.g. 0300 1234567" value="0300 1234567"></div>
<div><label for="es-email">Email</label><input id="es-email" type="email" placeholder="e.g. ahmed@example.com" value="ahmed@example.com"></div>
</div>
<label for="es-web">Website (optional)</label>
<input id="es-web" type="text" placeholder="e.g. www.ahmedstudio.com">
<label for="es-photo">Photo / logo URL (optional)</label>
<input id="es-photo" type="text" placeholder="e.g. https://example.com/logo.png">
<p class="small">A photo or logo link must be a direct image address (ending in .png, .jpg or similar) that anyone can open, otherwise leave it empty.</p>
<h3>Live preview</h3>
<div class="result show" id="es-preview" style="text-align:left"></div>
<h3>Signature HTML, copy this</h3>
<textarea id="es-html" rows="8" readonly style="width:100%;font-family:monospace;font-size:.82rem"></textarea>
<button class="btn" id="es-copy" type="button">📋 Copy signature HTML</button>
<p class="small" id="es-note" role="status" aria-live="polite"></p>
""",
    ["Type your name, role and company, the preview below updates as you type.",
     "Add your phone, email and website. A photo or logo link is optional.",
     "Press Copy signature HTML, then paste it into your email app's signature settings (Gmail: Settings → See all settings → Signature; Outlook: Settings → Mail → Compose and reply)."],
    "Email signatures are small tables with inline styling, because email apps strip most page CSS, that is why this tool builds a table and styles every part inline. The name is bold and dark green, the role and company sit underneath in grey, and phone, email and website appear as plain lines (email and website are links). If you add a photo or logo URL it appears as a small round picture on the left. The Copy button copies the HTML code, not just the visible text, paste it into the signature box of Gmail or Outlook and the formatting survives.",
    "Example: Ahmed Khan, Sales Manager at Ahmed Design Studio, phone 0300 1234567, ahmed@example.com, www.ahmedstudio.com, the preview shows his name in bold with the details underneath, and the copied HTML pastes straight into Gmail's signature box.",
    [("How do I add this signature to Gmail?", "Copy the signature HTML, open Gmail → Settings → See all settings → Signature → Create new, then paste into the signature box. Gmail renders the HTML formatting for you."),
     ("Will the signature work in Outlook too?", "Yes. Outlook's signature editor accepts pasted HTML, paste into Settings → Mail → Compose and reply → Email signature."),
     ("Why is my photo not showing in the preview?", "The photo field needs a direct, public image link (one that opens the image itself in a browser). A link to a web page, a Google Drive preview page or a private file will not load, leave it empty if you do not have a direct link."),
     ("Is my information uploaded anywhere?", "No. The signature is built inside your browser from what you type; nothing is sent to a server.")],
    False)

TOOLS["campaign-link-builder"] = _tool(
    "campaign-link-builder", "everyday-calculators", "Campaign Link Builder", "🔗",
    "Add UTM tags to any link for your campaigns, copy the final tagged URL.",
    "This campaign link builder adds UTM tracking tags to any web address: paste your link, add the campaign source, medium and campaign name, and copy the final tagged link for your Facebook post, WhatsApp broadcast, email or ad. Analytics tools like Google Analytics read the tags and show exactly which post or campaign brought each visit.",
    """
<label for="cb-base">Your link (base URL)</label>
<input id="cb-base" type="url" placeholder="e.g. https://paktoolkit.top/wedding-invitation-maker/" value="https://paktoolkit.top/wedding-invitation-maker/">
<label for="cb-source">utm_source, where the visit comes from (required)</label>
<input id="cb-source" type="text" placeholder="e.g. facebook" value="facebook">
<label for="cb-medium">utm_medium, the channel (required)</label>
<input id="cb-medium" type="text" placeholder="e.g. social" value="social">
<label for="cb-campaign">utm_campaign, the campaign name (required)</label>
<input id="cb-campaign" type="text" placeholder="e.g. eid-offer" value="eid-offer">
<div class="row2">
<div><label for="cb-term">utm_term (optional, ad keyword)</label><input id="cb-term" type="text" placeholder="e.g. wedding-cards"></div>
<div><label for="cb-content">utm_content (optional, which post/ad)</label><input id="cb-content" type="text" placeholder="e.g. reel-version-2"></div>
</div>
<button class="btn" id="cb-go" type="button">Build my tagged link</button>
<div class="result" id="cb-result" role="status" aria-live="polite"></div>
<button class="btn" id="cb-copy" type="button" style="display:none">📋 Copy tagged link</button>
<p class="small" id="cb-note" role="status" aria-live="polite"></p>
""",
    ["Paste the page link you want people to land on.",
     "Fill in utm_source (where it is shared), utm_medium (the channel) and utm_campaign (the campaign name), the optional term and content fields are for keywords and telling two similar posts apart.",
     "Press Build my tagged link, check the result, then copy it and use it wherever you share the link."],
    "UTM tags are extra query parameters on a link: utm_source names the place (facebook, whatsapp, newsletter), utm_medium names the channel (social, email, cpc), utm_campaign names the campaign (eid-offer, ramadan-sale), and utm_term and utm_content are optional extras for a keyword or a specific post. The builder checks that your base link is a real http or https address, keeps any parameters the link already has, and adds the tags after them. Analytics tools then group your visits by these tags, so you can see which post actually brought people.",
    "Example: base https://paktoolkit.top/wedding-invitation-maker/ with source facebook, medium social and campaign eid-offer becomes https://paktoolkit.top/wedding-invitation-maker/?utm_source=facebook&utm_medium=social&utm_campaign=eid-offer.",
    [("What are UTM tags?", "Small labels added to a link (utm_source, utm_medium, utm_campaign) that tell analytics tools where a visitor came from, which platform, which channel and which campaign."),
     ("What should I put in utm_source and utm_medium?", "Source is the place: facebook, instagram, whatsapp, newsletter. Medium is the channel type: social, email, cpc. Keep the same spellings across a campaign so the reports group together."),
     ("Do I have to fill in utm_term and utm_content?", "No, both are optional. Use utm_term for a paid-search keyword and utm_content to tell two similar posts or ads apart, for example reel-version-2 vs story-version."),
     ("What if my link already has a ? in it?", "The builder keeps the link's existing parameters and adds the UTM tags after them with an &, nothing already in the link is lost."),
     ("Is my link uploaded anywhere?", "No. The tagged link is built inside your browser; your links never leave your device.")],
    False)

TOOLS["meeting-time-overlap"] = _tool(
    "meeting-time-overlap", "everyday-calculators", "Meeting Time Overlap", "🕐",
    "Find a meeting time that works across Karachi, London, Dubai and more.",
    "This meeting time overlap finder is for anyone working with clients or a team abroad: pick a date, tick the cities involved, and see every zone's local time side by side for the whole day. The hours when everyone is inside normal work hours (9:00 AM to 6:00 PM) are highlighted, and the best meeting slots are named in plain words, in each city's own time.",
    """
<label for="mt-date">Date</label>
<input id="mt-date" type="date">
<p class="small">Pick the date of the meeting, London's clock changes with daylight saving, so the overlap is worked out for this exact date.</p>
<h3>Cities / zones</h3>
<div id="mt-zones"></div>
<p class="small">Karachi, London and Dubai are ticked by default. Add more as needed, the overlap is worked out across every city you tick.</p>
<button class="btn" id="mt-go" type="button">Find the overlap</button>
<div class="result" id="mt-result" role="status" aria-live="polite"></div>
""",
    ["Pick the date of the meeting.",
     "Tick the cities involved, Karachi, London and Dubai are ticked by default.",
     "Press Find the overlap: the highlighted hours are inside everyone's 9:00 AM to 6:00 PM work day, and the best slots are named in plain words under the table."],
    "Each city's work day is 9:00 AM to 6:00 PM in its own local time. The tool converts every city's work window into one common timeline for the date you picked, using each zone's real offset for that date, so London's daylight saving is handled, and keeps only the hours where all of them overlap. The 24-hour table is shown in Karachi time down the side, with each city's local time beside it, so you can read any hour in any city's clock at a glance. If no hour suits everyone, the tool says so plainly and shows each city's work window in Karachi time, so you can pick the least-bad hour yourself.",
    "Example: on 1 December 2026, Karachi (UTC+5), London (UTC+0) and Dubai (UTC+4) share 9:00 AM to 1:00 PM in London's clock, which is 2:00 PM to 6:00 PM in Karachi and 1:00 PM to 5:00 PM in Dubai. The best slot is named exactly like that.",
    [("Why does the date matter?", "Some zones move their clocks for daylight saving, London is one hour ahead in summer (BST) and on GMT in winter. The overlap is worked out for the exact date you pick, so a summer meeting and a winter meeting give different answers."),
     ("What counts as the overlap?", "The hours when every ticked city is inside its normal work day, 9:00 AM to 6:00 PM local time. Those hours are highlighted in the table."),
     ("What if there is no overlap at all?", "With far-apart zones (Karachi and Sydney, for example) there may be no shared work hour. The tool says so plainly and shows each city's work window in Karachi time, so you can choose the hour that is least inconvenient."),
     ("Can I compare more than three cities?", "Yes, tick as many as you like. The more cities you add, the smaller the shared window gets, which is exactly the point of the tool."),
     ("Is anything I enter sent anywhere?", "No. The times are worked out inside your browser; nothing leaves your device.")],
    False)

TOOLS["cv-maker"] = _tool(
    "cv-maker", "everyday-calculators", "CV Maker", "📄",
    "Fill a simple form and download a clean, ready-to-send CV as a PDF, free, in about 3 minutes.",
    "This free CV maker online turns a simple form into a polished, ready-to-send CV: type your details, watch the CV build itself in the live preview, pick a template (Classic or Modern for pharmaceutical jobs, Simple or Fresh for a general CV), and download a proper PDF, the kind you can send on WhatsApp or email with a job application. It is made for Pakistan's job seekers, medical representatives, pharmacists, fresh graduates and everyone applying through boards like MrJobs, who otherwise pay a shop or send an untidy Word file. Whether you call it a CV or a resume, the result is the same clean PDF employers expect, in a simple resume format that stays easy to read on a phone and in print. Create your CV online and download it as a free PDF.",
    """
<h3>Your details</h3>
<div class="cv-tpls" role="radiogroup" aria-label="CV type">
<label class="cv-tpl"><input type="radio" name="cv-mode" value="pharma" checked> Pharmaceutical job CV</label>
<label class="cv-tpl"><input type="radio" name="cv-mode" value="general"> General CV</label>
</div>
<div class="row2">
<div><label for="cv-name">Full name *</label><input id="cv-name" type="text" placeholder="e.g. Ahmed Khan" autocomplete="name"></div>
<div><label for="cv-title">Applying for (post)</label><input id="cv-title" type="text" placeholder="e.g. Medical Representative"></div>
</div>
<div class="row2">
<div><label for="cv-phone">Phone / WhatsApp *</label><input id="cv-phone" type="tel" inputmode="tel" enterkeyhint="done" placeholder="e.g. 0300 1234567" autocomplete="tel"></div>
<div><label for="cv-email">Email</label><input id="cv-email" type="email" inputmode="email" enterkeyhint="done" placeholder="e.g. ahmed.khan@gmail.com" autocomplete="email"></div>
</div>
<div class="row2">
<div><label for="cv-city">City</label><input id="cv-city" type="text" placeholder="e.g. Faisalabad"></div>
<div><label for="cv-salary">Expected salary (optional)</label><input id="cv-salary" type="text" placeholder="e.g. Rs 80,000 per month"></div>
</div>
<label for="cv-photo">Photo (optional)</label>
<input id="cv-photo" type="file" accept="image/*">
<p class="small">A photo is optional, many companies in Pakistan expect one on the CV. It is placed on your CV only; it is never uploaded anywhere.</p>
<label for="cv-summary">Professional summary (optional)</label>
<textarea id="cv-summary" rows="3" placeholder="2-3 lines about yourself, e.g. Medical Representative with 3 years of experience in the Faisalabad territory, consistently achieving monthly sales targets."></textarea>
<h3>Experience</h3>
<div id="cv-exp-rows"></div>
<button class="btn secondary" id="cv-exp-add" type="button">+ Add experience</button>
<h3>Education</h3>
<div id="cv-edu-rows"></div>
<button class="btn secondary" id="cv-edu-add" type="button">+ Add education</button>
<div id="cv-pharma-fields">
<h3>Pharma details (optional)</h3>
<label for="cv-territories">Territories covered</label>
<input id="cv-territories" type="text" placeholder="e.g. Faisalabad, Jhang, Toba Tek Singh">
<label for="cv-brands">Brands / products handled</label>
<input id="cv-brands" type="text" placeholder="e.g. Antibiotics, multivitamins, gastro range">
</div>
<div class="row2">
<div><label for="cv-skills">Skills (comma separated)</label><input id="cv-skills" type="text" placeholder="e.g. Doctor calling, Product knowledge, MS Office"></div>
<div><label for="cv-langs">Languages</label><input id="cv-langs" type="text" placeholder="e.g. Urdu, English, Punjabi"></div>
</div>
<h3>Template</h3>
<div class="cv-tpls" role="radiogroup" aria-label="CV template">
<label class="cv-tpl" data-tpl-mode="pharma"><input type="radio" name="cv-tpl" value="classic" checked> Classic, formal, black &amp; white</label>
<label class="cv-tpl" data-tpl-mode="pharma"><input type="radio" name="cv-tpl" value="modern"> Modern, blue sidebar</label>
<label class="cv-tpl" data-tpl-mode="general" style="display:none"><input type="radio" name="cv-tpl" value="simple"> Simple, clean, one column</label>
<label class="cv-tpl" data-tpl-mode="general" style="display:none"><input type="radio" name="cv-tpl" value="fresh"> Fresh, green header</label>
</div>
<h3>Your CV, live preview</h3>
<div class="cv-sheet" id="cv-sheet"></div>
<label class="cv-nl"><input type="checkbox" id="cv-newsletter"> Har haftay ki nayi jobs email par bhejein, subscribe me to MrJobs Weekly (free, optional)</label>
<button class="btn" id="cv-download" type="button">Download CV as PDF</button>
<p class="small" id="cv-note" role="status" aria-live="polite">Fill the form, your CV builds itself in the preview as you type. When it looks right, download the PDF and send it with your application.</p>
<button class="btn secondary" id="cv-sample" type="button">Fill a sample first, see how it looks</button>
<p class="small">Looking for a job to send this CV to? See today's vacancies across Pakistan on <a href="https://mrjobs.top/">MrJobs</a>.</p>
""",
    ["Type your name, phone number and the post you are applying for, the CV preview builds itself as you type.",
     "Add your experience and education, plus pharma details like territories covered and brands handled if they apply. Pick a template: Classic or Modern for pharmaceutical jobs, Simple or Fresh for a general CV.",
     "Press Download CV as PDF and send the file with your job application on WhatsApp or email."],
    "Everything happens inside your browser. As you type, the tool rebuilds the CV preview from your details; when you press download, it draws the same CV into a real PDF file on your own device using an open-source PDF library loaded on demand. No account, no server and no storage are involved, the details you type never leave your phone or computer, and closing this page wipes them. The one exception is the optional MrJobs Weekly tick-box: only if you tick it are your name, email and city sent to MrJobs so the weekly jobs email can reach you.",
    "Example: Ahmed Khan, applying for Medical Representative, adds 3 years at a pharma company in Faisalabad, a BSc, his territories (Faisalabad and Jhang) and brands handled, and downloads a one-page Classic CV as a clean PDF, ready to attach to a WhatsApp application the same minute.",
    [("Is the CV maker really free?", "Yes, completely free, no sign-up, no watermark and no limit on downloads. Make as many versions as you like, for example one per post you apply to."),
     ("Is my personal data saved anywhere?", "No. Your details and photo are processed inside your browser only and are never uploaded or stored. When you close the page, they are gone. Only the optional MrJobs Weekly subscription sends your name, email and city, and only if you tick that box yourself."),
     ("Should I add a photo to my CV?", "It is optional. Many Pakistani companies, including pharma companies hiring medical representatives, are used to a photo on the CV. If you add one, use a clear, plain-background photo, our Passport Size Photo Maker can prepare one."),
     ("Why is there no Current Salary field?", "Deliberately. Your current salary is your private information and sharing it weakens your position in an interview. This CV carries only your expected salary, and that too only if you choose to write it."),
     ("Which template should I pick?", "For a pharmaceutical job, Classic is the safe, formal choice and Modern, with its blue sidebar, stands out a little more. For any other job, pick General CV at the top: Simple is clean and plain, Fresh has a green header band. Every template carries exactly the same details."),
     ("Can I make a CV on my phone?", "Yes, the form, the live preview and the PDF download all work on a phone. Most people finish in about three minutes.")],
    False,
    '<p class="note"><strong>Your privacy:</strong> this CV maker runs entirely in your browser, your name, number, photo and work history are never uploaded or saved anywhere. The only exception is the optional MrJobs Weekly tick-box above, which sends your name, email and city to <a href="https://mrjobs.top/">MrJobs</a> only if you tick it.</p>')

TOOLS["wedding-invitation-maker"] = _tool(
    "wedding-invitation-maker", "cards-invitations", "Wedding Invitation Maker", "💌",
    "Make a digital wedding invitation with opening curtains, music, countdown and WhatsApp RSVP.",
    "Create a beautiful digital wedding invitation, dawwat-nama, right on your phone. Fill in the names, dates and venue, choose a curtain, door or floral-arch opening, and share a link on WhatsApp: when your guest taps it, the doors open with music, a scratch card reveals the date, a live countdown runs, and they can RSVP back on WhatsApp. The cover carries one couple photo, your own (its background is removed by the same AI as our passport photo tool, then a small copy travels inside the link itself) or a built-in illustrated couple shot that matches your colour theme.",
    """
<details class="wstep" open>
<summary>Qadam 1, Naam aur khandan</summary>
<label for="w-groom">Dulha (groom), name in English</label>
<input id="w-groom" type="text" value="Muhammad Ahmed">
<label for="w-bride">Dulhan (bride), name in English</label>
<input id="w-bride" type="text" value="Fatima Noor">
<label for="w-host">Dawwat kis ki taraf se hai (hosts)</label>
<input id="w-host" type="text" value="Mr. &amp; Mrs. Muhammad Siddique">
<label class="wtoggle"><input type="checkbox" id="w-t-urdu"> ✍️ Urdu naam bhi jorein</label>
<div id="w-sec-urdu" hidden>
<div class="row2">
<div><label for="w-groom-u">Dulha ka naam Urdu mein</label><input id="w-groom-u" type="text" value="محمد احمد"></div>
<div><label for="w-bride-u">Dulhan ka naam Urdu mein</label><input id="w-bride-u" type="text" value="فاطمہ نور"></div>
</div>
</div>
<label class="wtoggle"><input type="checkbox" id="w-t-fam"> 👨‍👩‍👧 Khandan ki line jorein</label>
<div id="w-sec-fam" hidden>
<div class="row2">
<div><label for="w-groom-fam">Dulha kis ka beta hai</label><input id="w-groom-fam" type="text" value="son of Mr. &amp; Mrs. Muhammad Siddique"></div>
<div><label for="w-bride-fam">Dulhan kis ki beti hai</label><input id="w-bride-fam" type="text" value="daughter of Mr. &amp; Mrs. Tariq Mehmood"></div>
</div>
</div>
<label class="wtoggle"><input type="checkbox" id="w-t-story"> 📖 Hamari kahani bhi jorein (optional)</label>
<div id="w-sec-story" hidden>
<label for="w-story">Hamari kahani, chand lines mein likhein</label>
<textarea id="w-story" rows="3" placeholder="masalan: Hum pehli dafa aik dost ki shaadi mein mile thay…"></textarea>
<p class="small">Ye kahani invitation mein "Our Story" ke naam se aayegi. Khali chhorein to ye hissa nahi aayega.</p>
</div>
</details>
<details class="wstep">
<summary>Qadam 2, Program aur jagah</summary>
<div class="row2">
<div><label for="w-ev1-n">Event 1</label><input id="w-ev1-n" type="text" value="Mehndi"></div>
<div><label for="w-ev1-d">Date</label><input id="w-ev1-d" type="date" value="2026-12-18"></div>
</div>
<div class="row2">
<div><label for="w-ev1-t">Time</label><input id="w-ev1-t" type="text" value="7:00 PM"></div>
<div><label for="w-ev1-v">Jagah (khali ho to main venue)</label><input id="w-ev1-v" type="text" value="Royal Palm Marquee, Faisalabad"></div>
</div>
<div class="row2">
<div><label for="w-ev2-n">Event 2 (Barat, main event)</label><input id="w-ev2-n" type="text" value="Barat"></div>
<div><label for="w-ev2-d">Date</label><input id="w-ev2-d" type="date" value="2026-12-19"></div>
</div>
<div class="row2">
<div><label for="w-ev2-t">Time</label><input id="w-ev2-t" type="text" value="7:00 PM"></div>
<div><label for="w-ev2-v">Jagah (khali ho to main venue)</label><input id="w-ev2-v" type="text" value="Royal Palm Marquee, Faisalabad"></div>
</div>
<div id="w-ev3wrap" hidden>
<div class="row2">
<div><label for="w-ev3-n">Event 3 (optional)</label><input id="w-ev3-n" type="text" value="Walima"></div>
<div><label for="w-ev3-d">Date</label><input id="w-ev3-d" type="date" value="2026-12-20"></div>
</div>
<div class="row2">
<div><label for="w-ev3-t">Time</label><input id="w-ev3-t" type="text" value="7:00 PM"></div>
<div><label for="w-ev3-v">Jagah (khali ho to main venue)</label><input id="w-ev3-v" type="text" value="Royal Palm Marquee, Faisalabad"></div>
</div>
</div>
<div id="w-ev4wrap" hidden>
<div class="row2">
<div><label for="w-ev4-n">Event 4 (optional)</label><input id="w-ev4-n" type="text" placeholder="e.g. Dholki"></div>
<div><label for="w-ev4-d">Date</label><input id="w-ev4-d" type="date"></div>
</div>
<div class="row2">
<div><label for="w-ev4-t">Time</label><input id="w-ev4-t" type="text" placeholder="7:00 PM"></div>
<div><label for="w-ev4-v">Jagah (khali ho to main venue)</label><input id="w-ev4-v" type="text" placeholder="Jagah"></div>
</div>
</div>
<div id="w-ev5wrap" hidden>
<div class="row2">
<div><label for="w-ev5-n">Event 5 (optional)</label><input id="w-ev5-n" type="text" placeholder="e.g. Nikah function"></div>
<div><label for="w-ev5-d">Date</label><input id="w-ev5-d" type="date"></div>
</div>
<div class="row2">
<div><label for="w-ev5-t">Time</label><input id="w-ev5-t" type="text" placeholder="5:00 PM"></div>
<div><label for="w-ev5-v">Jagah (khali ho to main venue)</label><input id="w-ev5-v" type="text" placeholder="Jagah"></div>
</div>
</div>
<button class="btn secondary" id="w-addev" type="button">➕ Aur event jorein</button>
<p class="small">Barat (event 2) main event hai, scratch card, countdown aur calendar file usi ki date istemal karte hain. Events 3, 4 aur 5 ikhtiyari hain, naam khali chhorein to woh event nahi aayega. Events usi tartib mein aate hain jis mein bhare jayein, to tareekh ke hisaab se bharein.</p>
<label for="w-datemode">Tareekh kaise dikhayein (main event)</label>
<select id="w-datemode">
<option value="scratch" selected>✨ Scratch card, mehman khud raghar kar tareekh dekhe</option>
<option value="tiles">🔢 Tiles, din · mahina · saal, teen khano mein</option>
<option value="both">✨🔢 Dono, tiles bhi, scratch card bhi</option>
</select>
<label for="w-venue">Venue (main jagah)</label>
<input id="w-venue" type="text" value="The Royal Palm Marquee">
<label for="w-addr">Venue ka pata (address)</label>
<input id="w-addr" type="text" value="Main Boulevard, Faisalabad">
<div class="row2">
<div><label for="w-dress">Dress code (optional)</label><input id="w-dress" type="text" value="Formal"></div>
<div><label for="w-rsvp">RSVP WhatsApp number</label><input id="w-rsvp" type="text" value="0300 1234567"></div>
</div>
</details>
<details class="wstep">
<summary>Qadam 3, Andaaz</summary>
<label>Design chunein, card par tap karein</label>
<div id="w-stylecards" class="wcards"></div>
<select id="w-style" hidden>
<option value="ref" selected>⭐ Sabz Darwaza, PakToolkit Special</option>
<option value="ref2">⭐ Mehroon Darwaza, PakToolkit Special</option>
<option value="ref3">⭐ Neela Darwaza, PakToolkit Special</option>
<option value="lifafa">⭐ Mehroon Lifafa, PakToolkit Special</option>
<option value="premium">⭐ Premium, Ivory &amp; Gold (viral style)</option>
<option value="tieback">Bandha Parda</option>
<option value="curtain">Surkh Parda</option>
<option value="doors">Sunahre Darwaze</option>
</select>
<div class="row2">
<div style="grid-column:1/-1"><label for="w-pal">Rang (colour theme)</label>
<select id="w-pal">
<option value="maroon" selected>Maroon &amp; Gold</option>
<option value="green">Sabz (emerald) &amp; Gold</option>
<option value="royal">Shahi Neela (royal blue) &amp; Gold</option>
</select></div>
</div>
<label for="w-tune">Mehman jab card kholein to kaun si dhun baje</label>
<select id="w-tune">
<option value="strings" selected>🎻 Taar wali dhun (plucked strings)</option>
<option value="bells">🔔 Ghanti wali dhun (soft bells)</option>
<option value="drone">🎶 Tanpura dhun (drone)</option>
<option value="celebration">🎉 Indian Wedding Celebration, OpenMindAudio (asli geet)</option>
<option value="mumbai">💃 Mumbai Lights, Bollywood, Djovan (asli geet)</option>
<option value="mehndi">🌿 Mehndi Whisper, Soft Bollywood, Djovan (asli geet)</option>
<option value="bhangra">🥁 Bhangra Beat, AAR Music (asli geet)</option>
<option value="punjabi">⚡ Punjabi Bhangra Energy, Echoes of Lumen (asli geet)</option>
<option value="none">Koi dhun nahi (no music)</option>
</select>
<p style="font-size:.85em;opacity:.75;margin:.25em 0 0">Asli geet wali dhunein Pixabay Music ke artists ki hain (free license) aur PakToolkit par rakhi hui hain, taake mehman ka link khulte hi geet chal sake.</p>
<details class="wsub">
<summary>🎵 Apni MP3, sirf aap ke preview mein bajegi</summary>
<p class="small">Mehman ke link mein built-in dhun chalegi, apni MP3 mehman ke link mein nahi ja sakti. Lekin jab aap "Preview, mehman ki nazar se" kholte hain to wahan apni MP3 sun sakte hain.</p>
<button class="btn" id="w-mp3btn" type="button">🎵 Apni MP3 chunein</button>
<input id="w-mp3file" type="file" accept="audio/*" style="display:none">
<div id="w-mp3name" class="small"></div>
</details>
</details>
<details class="wstep">
<summary>Qadam 4, Cover photo</summary>
<p class="small">Har card mein couple ki Aik hi photo lagti hai, main cover par, jahan se invitation khulta hai. Apni photo ka background AI se remove hoga (wahi engine jo hamare Passport Photo tool mein hai, ~190 MB model pehli dafa download hota hai), phir photo ki chhoti compressed copy link ke andar mehman tak jati hai. Photo kisi server par upload nahi hoti.</p>
<label for="w-photo">Couple ki photo chunein</label>
<input id="w-photo" type="file" accept="image/*">
<div id="w-sec-photobg" hidden>
<label for="w-photobg">Photo ke peeche kya rang ho</label>
<select id="w-photobg">
<option value="gold" selected>Sunehra (golden glow)</option>
<option value="maroon">Maroon sajawat</option>
<option value="garden">Sabz bagh (garden green)</option>
<option value="sky">Halka neela (soft sky)</option>
</select>
<button class="btn" id="w-photogo" type="button">✂️ Background remove karein</button>
<div id="w-photostatus" class="small"></div>
<div class="result" id="w-photoresult" role="status" aria-live="polite"></div>
</div>
<h3>Ya tayyar couple shot chunein</h3>
<p class="small">Apni photo istemal nahi karna chahte to template se milta hua aik tayyar couple shot cover par laga dein, jo rang (palette) upar chuna hai, usi ka shot aam taur par sab se acha lagta hai. Agar apni photo tayyar ki hui hai aur yahan koi shot nahi chuna to cover par apni photo lagegi.</p>
<div id="w-shots"></div>
</details>
<details class="wstep" id="w-step-lifafa" hidden>
<summary>Qadam 5, Lifafa khaas hisse</summary>
<p class="small">Ye hisse sirf <b>Mehroon Lifafa</b> style mein nazar aate hain, families wala hissa aur mehmanon ke aam sawalat. Baqi styles mein ye istemal nahi hote.</p>
<div class="row2">
<div><label for="w-fam-gp">Dulha ke walidain (groom's parents)</label><input id="w-fam-gp" type="text" value="Mr. &amp; Mrs. Muhammad Siddique"></div>
<div><label for="w-fam-bp">Dulhan ke walidain (bride's parents)</label><input id="w-fam-bp" type="text" value="Mr. &amp; Mrs. Tariq Mehmood"></div>
</div>
<div class="row2">
<div><label for="w-fam-c1n">Rabta 1, naam / rishta</label><input id="w-fam-c1n" type="text" value="Bilal, dulha ke bhai"></div>
<div><label for="w-fam-c1p">Rabta 1, mobile number</label><input id="w-fam-c1p" type="text" value="0300 1234567"></div>
</div>
<div class="row2">
<div><label for="w-fam-c2n">Rabta 2, naam / rishta</label><input id="w-fam-c2n" type="text" value="Hassan, dulhan ke bhai"></div>
<div><label for="w-fam-c2p">Rabta 2, mobile number</label><input id="w-fam-c2p" type="text" value="0321 7654321"></div>
</div>
<label for="w-faq-1a">Sawal 1: What should I wear?, jawab</label>
<input id="w-faq-1a" type="text" value="Whatever makes you feel festive. Mehndi is colourful, the Baraat is formal, shalwar kameez, sherwani, lehenga or a suit are all perfect.">
<label for="w-faq-2a">Sawal 2: Can I bring my family?, jawab</label>
<input id="w-faq-2a" type="text" value="Of course, your family is our family. Children are warmly welcome at every gathering.">
<label for="w-faq-3a">Sawal 3: Where do I park?, jawab</label>
<input id="w-faq-3a" type="text" value="Free parking is available at the venue. Just mention the wedding at the gate.">
</details>
<button class="btn" id="w-makelink" type="button">💌 Invitation ka link banayein</button>
<div class="result" id="w-linkresult" role="status" aria-live="polite"></div>""",
    ["Fill in the couple's names, the hosts, the event dates and the venue, the sample names show you exactly what to type.",
     "Choose an opening style (curtains, golden doors or a floral arch), a colour theme and a built-in tune, then press the link button.",
     "Share the link on WhatsApp. Guests tap to open: the doors open with music, they scratch to reveal the date, or tap the date tiles, if you chose that style, watch the live countdown and RSVP back to your WhatsApp number.",
     "Optionally add the couple's photo as the cover, the AI removes its background, or pick a built-in couple shot that matches your colour theme."],
    "Everything happens on your device. Your details travel inside the invitation link itself (compressed into the web address), not to any server, PakToolkit never sees your names, dates or photos. The guest's phone rebuilds the invitation from the link. One cover photo can travel inside the link: it is shrunk to a small cover-sized copy and encoded into the link itself, so guests see it on the cover the moment the invitation opens, it is never uploaded anywhere. The music in a guest's link is either one of the soft built-in tunes, generated by the phone itself, or one of the real songs hosted on PakToolkit, which streams when the guest opens the invitation; your own MP3 can be used in your own preview.",
    "Example: Ahmed and Fatima's invitation opens with red curtains, their names in Nastaleeq, a scratch card revealing 'Saturday, 19 December 2026, Barat, 7:00 PM', a live countdown, and an RSVP button that messages the host's WhatsApp.",
    [("Is the wedding invitation maker free?", "Yes, completely free, no sign-up and no watermark. Make as many invitations as you like."),
     ("How do guests open the invitation?", "You send them a link on WhatsApp. Tapping it opens the invitation in their browser, curtains or doors open with music, and they can scratch to reveal the date, save it to their calendar and RSVP on WhatsApp."),
     ("Can I use my own song in the invitation?", "In your own preview, yes, pick any MP3 from your phone and it plays when you preview the invitation. In the link you send guests, one of the built-in tunes or the real songs hosted on PakToolkit plays instead, because a song file is far too large to travel inside a link."),
     ("How does the couple's photo reach my guests?", "Your photo sits on the invitation's cover. A small, cover-sized copy of it is encoded into the invitation link itself, so guests see it as soon as the invitation opens, nothing is uploaded to any server. If you prefer not to use a personal photo, pick one of the built-in illustrated couple shots instead."),
     ("Is my data uploaded anywhere?", "No. The maker runs entirely in your browser. Your details are compressed into the link itself, and your photo is processed on your device by the same on-device AI as our passport photo tool."),
     ("Can I change the dates or names later?", "Yes, just edit the form and make a new link. Old links keep showing the old details, so send the new link to your guests.")],
    False,
    steps_ur=["دُلہا اور دُلہن کے نام، دعوت دینے والوں (میزبان) کے نام، تقریبات کی تاریخیں اور جگہ لکھیں، نمونے کے طور پر دیے گئے نام آپ کو بالکل بتا دیتے ہیں کہ کیا لکھنا ہے۔",
     "کھلنے کا انداز چُنیں (پردے، سنہرے دروازے یا پھولوں کی محراب)، رنگوں کا تھیم اور کوئی سی بِلٹ اِن دھن منتخب کریں، پھر لنک والا بٹن دبائیں۔",
     "لنک واٹس ایپ پر بھیجیں۔ مہمان ٹیپ کر کے کھولتے ہیں: موسیقی کے ساتھ دروازے کھلتے ہیں، وہ تاریخ ظاہر کرنے کے لیے اسکریچ کرتے ہیں، یا اگر آپ نے وہ انداز چُنا ہو تو تاریخ والی ٹائلوں پر ٹیپ کرتے ہیں، لائیو الٹی گنتی دیکھتے ہیں اور آپ کے واٹس ایپ نمبر پر RSVP بھیج دیتے ہیں۔",
     "اگر چاہیں تو سرورق (کور) کے طور پر جوڑے کی تصویر لگائیں، AI اس کا پس منظر خود ہٹا دیتا ہے، یا اپنے رنگ تھیم سے ملتی ہوئی کوئی بِلٹ اِن جوڑے والی تصویر چُن لیں۔"])

TOOLS["ramadan-calendar-maker"] = _tool(
    "ramadan-calendar-maker", "cards-invitations", "Ramadan Calendar Maker", "🌙",
    "Make a printable Ramadan calendar with your city Sehri & Iftar times and your own shop or name band, free design included.",
    "Use this Ramadan calendar maker to create a beautiful Ramadan calendar for your city in the style of the printed calendars every Pakistani home and shop knows: a ready design with a band, a patti, in the middle for your own shop, business or family name, phone numbers and address. Pick your city, set the first day of Ramadan, fill your band, and the maker computes all 30 days of Sehri and Iftar times on your device using the University of Islamic Sciences, Karachi method, arranged in the three ashras (Rahmat, Maghfirat, Najaat) with each ashra's dua. Download it as a picture for WhatsApp or print it on A4. All three designs are completely free.",
    """
<label for="r-city">Sheher (city), auqaat is sheher ke honge</label>
<select id="r-city"></select>
<label for="r-start">Pehla Roza (first day of Ramadan)</label>
<input id="r-start" type="date" value="2027-02-08">
<p class="small">Ramadan 1448 ka pehla roza mutawaqqa tor par 8 February 2027 hai. Chaand ke elan ke baad tareekh aik din badalna ho to yahan badal dein, puri table khud dobara ban jayegi.</p>
<h3>Aap ki patti (your name band)</h3>
<label for="r-name">Naam, dukaan / business / shakhs</label>
<input id="r-name" type="text" value="صدیق برادرز جنرل سٹور">
<label for="r-svc">Kaam / services ki line (optional)</label>
<input id="r-svc" type="text" value="کریانہ، روزمرہ اشیاء اور رمضان پیکج کی خصوصی سہولت">
<div class="row2">
<div><label for="r-ph1">Phone / mobile 1</label><input id="r-ph1" type="text" value="0300-1234567"></div>
<div><label for="r-ph2">Phone / mobile 2 (optional)</label><input id="r-ph2" type="text" value="0321-7654321"></div>
</div>
<label for="r-addr">Pata / area (optional)</label>
<input id="r-addr" type="text" value="مین بازار، فیصل آباد">
<h3>Header ki tasveer chunein</h3>
<div id="r-photos" class="rphotos"></div>
<p class="small">Tasaveer Wikimedia Commons se, muft license ke saath: Roza-e-Rasool ﷺ, TheHadiRahim (CC0) · Khana Kaaba, Adli Wahid (CC BY-SA 4.0) · Badshahi Masjid, Zapata1000 (CC BY-SA 4.0) · Data Darbar, Guilhem Vellut (CC BY 2.0).</p>
<h3>Design chunein</h3>
<div id="r-designs" class="rdesigns"></div>
<div class="row2">
<button id="r-png" class="btn" type="button">🖼️ Tasveer (PNG) download</button>
<button id="r-print" class="btn" type="button">🖨️ Print / PDF</button>
</div>
<div id="r-status" class="result" role="status" aria-live="polite"></div>
<h3>Calendar, live preview</h3>
<div id="r-sheet"></div>
""",
    ["Pick your city and check the first day of Ramadan, 8 February 2027 is the expected date for 1448, and you can shift it by a day after the moon announcement.",
     "Fill your patti: your shop, business or family name in big letters, an optional line about your work, up to two phone numbers and your area.",
     "Choose any of the three free designs, green, royal blue or maroon, whichever suits your shop or family.",
     "Download the calendar as a picture and share it on WhatsApp, or print it on A4 and put it on the wall, just like the press-printed calendars, without the press."],
    "Everything is computed inside your browser. The maker uses the standard solar calculation behind the University of Islamic Sciences, Karachi method (Fajr at 18 degrees, Iftar at sunset) for the latitude and longitude of your chosen city, so all 30 days update instantly when you change the city or the start date. Your name, numbers and address are typed straight into the design on your own device, nothing is uploaded or stored anywhere.",
    "Example: a Faisalabad general store makes a calendar headed 'Siddique Brothers General Store' with its two mobile numbers and 'Main Bazaar, Faisalabad' on the band; the table shows 1 Ramadan on Monday 8 February 2027 with Sehri 5:33 AM and Iftar 5:48 PM, and the shop sends the picture to all its customers on WhatsApp before Ramadan begins.",
    [("Is the Ramadan calendar maker free?", "Yes, completely free, with no sign-up and no watermark. All three designs (green, royal blue and maroon) and all four header photos are free for everyone."),
     ("How accurate are the Sehri and Iftar times?", "They are computed with the University of Islamic Sciences, Karachi method, the same basis as most printed Pakistani calendars, for your city's exact location. They match published Faisalabad timetables to the minute. Still, treat your local mosque's announcement as final, especially for the first and last fasts."),
     ("What if Ramadan starts a day earlier or later?", "Just change the 'Pehla Roza' date, the whole 30-day table, the weekdays and the ashra blocks rebuild instantly around the new start date."),
     ("I follow Fiqh Jafria. Are these times for me?", "The printed times follow the Hanafi (Karachi) method. For Fiqh Jafria, Sehri ends about 10 minutes earlier and Iftar is about 10 minutes after the shown Maghrib time, the calendar's footer notes this too."),
     ("Can I put my shop's name and phone number on the calendar?", "That is exactly what the patti (band) is for, your name in big Nastaleeq letters, your work line, two phone numbers and your area, just like the calendars printing presses make. Type them in and the preview updates as you type."),
     ("Is my information uploaded anywhere?", "No. The maker runs entirely in your browser; your name, numbers and address never leave your device.")],
    False)

TOOLS["eid-card-maker"] = _tool(
    "eid-card-maker", "cards-invitations", "Eid Card Maker", "💌",
    "Make a free retro 90s-style Eid card with funny and emotional Urdu shayari and your name on it, download and share on WhatsApp.",
    "Remember the Eid cards of the 90s, the crescent moon, the glitter, the mosque silhouette and a sher that said exactly what you felt? This Eid card maker brings that card back. Pick one of five free retro designs, choose a ready-made Urdu sher, the genuine card verses of the era, from 'Dabbay mein dabba, dabbay mein cake' to the funny ones and the emotional ones for family and anyone far away in pardes, or write your own message, put your name on the card, and download it as a picture ready to share on WhatsApp. It works for both Eid-ul-Fitr and Eid-ul-Adha, and everything happens on your own device.",
    """
<div id="e-guest" style="display:none;text-align:center;padding:10px 0 4px">
<div id="e-cover" style="cursor:pointer;width:min(340px,90%);margin:8px auto 12px;background:#fffdf5;border:2px solid #20242a;border-radius:4px;box-shadow:0 0 0 4px #f3c969,0 0 0 6px #20242a,0 16px 34px rgba(60,40,0,.30);padding:16px 12px 12px">
<div style="border:1px solid #c9a227;padding:14px 8px 10px">
<span style="display:inline-block;background:#0e6e8c;color:#fff;border-radius:999px;padding:0 26px 7px;border:2px solid #083f52;box-shadow:inset 0 0 0 2px rgba(255,255,255,.25);font-size:29px">عید مبارک</span>
<svg viewBox="0 0 320 200" style="width:100%;max-width:300px;height:auto;display:block;margin:10px auto 2px" aria-hidden="true">
<path d="M14 168 C 90 138, 210 128, 306 84" stroke="#8a5a24" stroke-width="6" fill="none" stroke-linecap="round"/>
<path d="M120 140 C 150 128, 175 112, 196 92" stroke="#8a5a24" stroke-width="4" fill="none" stroke-linecap="round"/>
<g fill="#3e8e4f">
<path d="M60 128 q -18 -20 -4 -34 q 20 6 4 34z"/>
<path d="M96 138 q -22 -12 -16 -30 q 20 0 16 30z"/>
<path d="M238 108 q 4 -24 24 -24 q 2 20 -24 24z"/>
<path d="M272 92 q 10 -20 28 -16 q -4 18 -28 16z"/>
<path d="M196 96 q -2 -22 14 -28 q 8 16 -14 28z"/>
</g>
<g>
<path d="M64 128 L 22 158 L 66 148 Z" fill="#2e7fc2"/>
<ellipse cx="104" cy="112" rx="36" ry="27" fill="#f6c945" transform="rotate(-14 104 112)"/>
<circle cx="134" cy="88" r="17" fill="#f6c945"/>
<path d="M84 104 q 26 -14 44 2 q -18 20 -40 12 q -8 -6 -4 -14z" fill="#2e7fc2"/>
<path d="M150 84 l 14 5 l -14 6 z" fill="#e07b2a"/>
<circle cx="139" cy="85" r="2.6" fill="#20242a"/>
<path d="M96 136 l 0 12 M112 138 l 0 12" stroke="#20242a" stroke-width="2.4"/>
</g>
<g>
<path d="M238 108 L 276 128 L 234 126 Z" fill="#2e7fc2"/>
<ellipse cx="212" cy="98" rx="29" ry="22" fill="#ffd94d" transform="rotate(12 212 98)"/>
<circle cx="188" cy="78" r="14" fill="#ffd94d"/>
<path d="M196 92 q 20 -12 36 0 q -14 16 -32 10 q -6 -5 -4 -10z" fill="#3a90d6"/>
<path d="M175 74 l -12 5 l 12 6 z" fill="#e07b2a"/>
<circle cx="184" cy="75" r="2.2" fill="#20242a"/>
<path d="M204 118 l 0 10 M218 118 l 0 10" stroke="#20242a" stroke-width="2.2"/>
</g>
<g fill="#d9a441">
<path d="M40 40 l 3 8 8 3 -8 3 -3 8 -3 -8 -8 -3 8 -3z"/>
<path d="M282 30 l 2.4 6.4 6.4 2.4 -6.4 2.4 -2.4 6.4 -2.4 -6.4 -6.4 -2.4 6.4 -2.4z"/>
</g>
</svg>
<p id="e-guest-from" style="font-weight:600;margin:8px 0 2px"></p>
<div style="border-top:1px dotted #b9a05a;margin:8px 18px 2px;padding-top:5px;font-size:.78em;letter-spacing:2px;color:#8a6d1f">- TAP TO OPEN -</div>
</div>
</div>
<button class="btn" id="e-open" type="button">✨ Card kholein</button>
<div id="e-guest-actions" style="display:none;margin-top:10px">
<button class="btn" id="e-gdownload" type="button">⬇️ Card download karein</button>
<a class="btn" href="/eid-card-maker/" style="text-decoration:none">💌 Apna Eid card banayein</a>
</div>
</div>
<label>Design chunein, paanchon FREE hain</label>
<div id="e-designs" class="eid-designs"></div>
<label for="e-type">Eid ki qisam</label>
<select id="e-type">
<option value="fitr" selected>Eid-ul-Fitr</option>
<option value="adha">Eid-ul-Adha</option>
</select>
<label for="e-script">Likhaawat (writing style)</label>
<select id="e-script">
<option value="printed" selected>🖨️ Chhapi hui (printed)</option>
<option value="hand">✍️ Haath ki likhai, Tehreeri (shayari aur naam ke liye)</option>
</select>
<label for="e-shayari">Shayari / paigham chunein</label>
<select id="e-shayari">
<option value="0" selected>⭐ ڈبے میں ڈبہ، asli 90s (dosti)</option>
<option value="1">⭐ گرم گرم روٹی، asli 90s (bachpan ki dosti)</option>
<option value="2">⭐ چھوٹی سی چڑیا، asli 90s (ghar ki dawat)</option>
<option value="3">⭐ دوست غسل خانے میں، asli 90s (mazahiya)</option>
<option value="4">⭐ کنجوس والا، asli 90s (mazahiya)</option>
<option value="5">⭐ تیس روزے رکھو، asli 90s (mazahiya)</option>
<option value="6">✈️ Pardes walon ke liye, jazbati</option>
<option value="7">🤲 Ammi ke liye, jazbati</option>
<option value="custom">✍️ Apna paigham likhein</option>
</select>
<div id="e-msg-wrap" style="display:none">
<label for="e-msg">Apna paigham, har line alag likhein</label>
<textarea id="e-msg" rows="3" placeholder="Apna paigham yahan likhein…"></textarea>
</div>
<label for="e-dost">Dost, sher kis ke liye hai?</label>
<select id="e-dost">
<option value="meri" selected>میری دوست، لڑکی کے لیے</option>
<option value="mera">میرا دوست، لڑکے کے لیے</option>
</select>
<div class="row2">
<div><label for="e-to">Kis ke liye (optional)</label><input id="e-to" type="text" placeholder="masalan: Pyari Ammi"></div>
<div><label for="e-from">Aap ka naam (bhejne wala)</label><input id="e-from" type="text" value="Ahmed Khan"></div>
</div>
<div id="e-cardwrap" style="position:relative;max-width:430px;margin:14px auto">
<canvas id="e-canvas" width="1080" height="1350" style="width:100%;height:auto;display:block;border-radius:10px;box-shadow:0 6px 24px rgba(0,0,0,.25)"></canvas>
<canvas id="e-fx" width="1080" height="1350" style="position:absolute;inset:0;width:100%;height:100%;display:none;pointer-events:none"></canvas>
</div>
<div class="row2">
<div><button class="btn" id="e-download" type="button">⬇️ Card download karein</button></div>
<div><button class="btn" id="e-share" type="button">💬 WhatsApp par share karein</button></div>
</div>
<div><button class="btn" id="e-link" type="button">🔗 Card ka link banayein, tap se wahi card khulega</button></div>
<div class="result" id="e-linkresult" role="status" aria-live="polite" style="display:none"></div>
<p class="small" id="e-status" role="status" aria-live="polite"></p>
""",
    ["Choose your design, five retro designs, all completely free: Chaand Raat Classic, Gulab Wala, Rangeen 90s, Masjid-e-Noor and Vintage Cream.",
     "Pick Eid-ul-Fitr or Eid-ul-Adha, then choose a ready-made sher (funny or emotional) or write your own message.",
     "Write your name as the sender, and if you like, the name of the person the card is for.",
     "The card redraws itself as you type, download it as a picture, or tap 'Card ka link banayein': the link carries the card itself, and whoever taps it on WhatsApp finds a little sealed envelope that opens into your very card."],
    "The card is drawn on a canvas inside your browser, the crescent, stars, mosque, roses and lettering are all drawn by code on your own device, in the style of the printed Eid cards of the 90s. Your names and message never leave your device; there is no upload and no account. The download is a full-size PNG picture (1080 × 1350), the size that looks best on WhatsApp and Facebook.",
    "Example: Ahmed, working in Dubai, picks the Masjid-e-Noor design, chooses the pardes sher, writes his name at the bottom, and sends the card to his family group in Faisalabad on Chand Raat, exactly like the cards that once travelled by post.",
    [("Is the Eid card maker really free?", "Yes, all five designs, all the shayari and the full-size download are completely free, with no sign-up and no watermark."),
     ("What shayari is included?", "The genuine verses from the Eid cards of the 90s, 'Dabbay mein dabba, dabbay mein cake', 'Garam garam roti tori nahi jaati' and the rest of the classics friends once wrote on cards by hand, plus emotional ones for Ammi and for anyone far away in pardes. You can also write your own message in any language."),
     ("Does it work for both Eids?", "Yes. Choose Eid-ul-Fitr or Eid-ul-Adha at the top and the greeting line on the card changes to match."),
     ("How do I share the card on WhatsApp?", "Download the card, then attach the picture in WhatsApp, or tap the share button, which sends the card directly on phones that support it."),
     ("Can I send the card as a link instead of a picture?", "Yes. Tap 'Card ka link banayein' and send the link, your friend taps it and the same card opens for them, sealed in a little envelope, with your name on it. The card's details travel inside the link itself; nothing is uploaded or stored."),
     ("Is my name kept private?", "Yes. The card is made entirely inside your browser; your name and message are never uploaded or stored anywhere.")],
    False)

HOME_FAQS = [
    ("Are PakToolkit tools really free?", "Yes. Every tool on PakToolkit is free to use, with no sign-up and no account. Open a tool and use it, that is all."),
    ("Are my files uploaded to your server?", "No. Every tool runs inside your browser on your own device. Your images, PDFs and numbers never leave your device, and we cannot see them."),
    ("Why does PakToolkit focus on Pakistan?", "Global tool sites do not offer a bijli bill calculator with Pakistani tariff slabs, MDCAT aggregate, salary tax 2026-27 or a Marla/Kanal converter. PakToolkit starts with the tools Pakistan actually searches for, plus universal image and PDF tools."),
    ("Do the calculators give final official figures?", "They give accurate estimates from published rates. For money matters, the official figure, your DISCO bill, FBR assessment or the notified nisab, is always final. Each calculator page explains its basis."),
]

TRUST = {
    "about": ("About PakToolkit", [
        ("What PakToolkit is", "PakToolkit is a free online tools website made for Pakistan, live at paktoolkit.top. It brings together two kinds of tools: Pakistan-specific calculators that global websites simply do not offer, a bijli (electricity) bill calculator using the notified tariff, a salary tax calculator for 2026-27, an MDCAT aggregate calculator, a zakat calculator using the government-notified nisab, and a Marla/Kanal land converter, and universal image and PDF tools (compress to KB, passport-size photo maker, image converter, merge/split PDF, JPG to PDF) that everyone needs."),
        ("How it works", "Tools run inside your browser, with no account and no sign-up. When you compress a photo or merge a PDF on PakToolkit, the work happens on your own phone or computer and your file is not uploaded to us. A few tools use outside services in ways that are stated on their pages, such as Urdu Voice Typing using your browser's speech service, and the site uses Google Analytics cookies; the Privacy and Cookie Policies give the full, consistent picture."),
        ("Who runs it", "PakToolkit is an independent Pakistani project, run by the same maker behind mrjobs.top, a free job board for Pakistan. Tool ideas and corrections from visitors directly shape what gets built next, send yours through the Contact page."),
    ]),
    "contact": ("Contact PakToolkit", [
        ("Get in touch", "For suggestions, corrections (especially if a rate or slab looks out of date), or a new tool you wish existed, write to us at hello@paktoolkit.top. We read every message."),
        ("What to include", "Tell us which tool you used, what you entered, and what you expected. For calculator corrections, a link to the official source (NEPRA, FBR, your DISCO or a board/university notice) helps us fix things fastest."),
        ("Response time", "PakToolkit is run by a small team, so replies can take a few days. Urgent calculator errors reported with an official source are fixed on priority."),
    ]),
    "privacy-policy": ("Privacy Policy", [
        ("The short version", "PakToolkit tools run in your browser. We do not upload, receive, store or sell your files or the numbers you enter into calculators, and there are no user accounts. The site does use Google Analytics cookies, and a few tools have stated exceptions, such as voice typing using your browser's speech service; both are explained below so this page and the Cookie Policy say the same thing."),
        ("Your files and inputs", "Images, PDFs and documents you open in a tool are processed locally on your device by JavaScript in the page and are not transmitted to PakToolkit. Closing the tab removes them. The stated exceptions are: Urdu Voice Typing sends your speech to your browser's own speech service for conversion (your written text stays on your device); the background-removal tools download an AI model to your device once, your photo itself is not uploaded; the Gazette Searcher downloads the official board gazette PDF to your device to search it locally; and the CV Maker sends your name, email and city to MrJobs only if you tick the optional subscription box yourself."),
        ("What the website itself loads", "PakToolkit pages are static files. Some tools load open-source libraries (such as pdf-lib and pdf.js) or an AI model from a public CDN only when you use them; those files run locally in your browser and receive nothing you enter. Standard web hosting logs (such as IP address and page requested) may be kept by the hosting provider for security and are not used to identify individual tool usage."),
        ("Cookies and analytics", "PakToolkit uses Google Analytics 4 to understand its traffic, and it loads only if you press Accept on the cookie banner; it then sets analytics cookies (such as _ga), and we set no advertising cookies. If you press Reject, Google Analytics does not load and any _ga cookies are cleared. Two small choices are also remembered in your browser's local storage, on your own device only, the full details are in the Cookie Policy."),
        ("Changes", "If this policy changes, the new version will be published on this page. Questions about privacy can be sent via the Contact page."),
    ]),
    "cookie-policy": ("Cookie Policy", [
        ("The short version", "PakToolkit uses one analytics service, Google Analytics, which sets cookies so we can understand our traffic and which tools people use. We set no advertising cookies, and we do not sell data. Tools run in your browser and nothing you type or open in a tool is uploaded to PakToolkit; the few stated exceptions, such as voice typing using your browser's speech service, are listed in the Privacy Policy."),
        ("Cookies and local storage", "A cookie is a small file a website asks your browser to store and send back on later visits. Local storage is similar storage that stays on your device and is never sent to a server automatically. PakToolkit itself uses local storage for two small things, listed below; the cookies used on this site come from Google Analytics, described in its own section below."),
        ("What we remember on your device", "First, your cookie-banner choice (saved as pt-cookie-consent), so the banner does not keep asking on every page. Second, in the Ramadan Calendar Maker, whether the premium designs were unlocked on this device (saved as r-premium). Both entries live only in your browser on your own device; we cannot see them, and they are never transmitted to us."),
        ("Analytics cookies, Google Analytics", "We use Google Analytics 4 (measurement ID G-DLES5DCSJN) to count visits and see which tools are used, so we know what to improve. Google Analytics sets cookies (the main one is called _ga) that give your browser a random ID and record general usage statistics, pages visited, approximate location and device type. These cookies never receive anything you type or open in a tool, and we do not use them for advertising. Google Analytics loads only after you press Accept on the cookie banner. If you press Reject, it does not load and any _ga cookies are cleared. You can change your choice any time with Cookie settings in the footer; the tools keep working exactly the same either way."),
        ("Third-party resources", "Some pages load fonts from Google Fonts and open-source libraries (such as pdf.js, pdf-lib and GSAP) from public content delivery networks, and the site itself is delivered by our hosting provider, Netlify. Those services necessarily receive your IP address to deliver the files, and Netlify keeps standard server logs (IP address and page requested) for security and delivery. None of them receives anything you enter into a tool, and we do not use them to track or profile you."),
        ("How to clear this storage", "You can delete cookies and local storage at any time from your browser settings, under site data for paktoolkit.top. Deleting the _ga cookies stops Google Analytics from recognising your browser on later visits. If you clear local storage, the cookie banner will simply ask once more on your next visit, and the Ramadan designs will ask to be unlocked again, nothing else changes."),
        ("Changes and questions", "If we change how this site uses cookies or analytics, this page will be updated and the banner will ask for your choice again. Questions about this policy can be sent via the Contact page."),
    ]),
    "terms": ("Terms of Use", [
        ("Using the tools", "PakToolkit tools are provided free of charge for personal and business use, as-is. You may use the files and results they produce for any lawful purpose."),
        ("Accuracy", "Calculators use published rates and formulas that we work to keep current, but rates, slabs and rules change through official notifications. Results are estimates for guidance; official figures from the relevant authority (your electricity DISCO, FBR, an admitting university, or the notified nisab) are always final. PakToolkit is not responsible for decisions taken solely on the basis of an estimate."),
        ("Your responsibility", "You are responsible for the files you process and for checking results before submitting them to any official portal. Do not use these tools for unlawful purposes."),
        ("Availability", "We aim to keep PakToolkit online and fast, but uninterrupted availability is not guaranteed. Tools may be updated, improved or removed without notice."),
    ]),
    "disclaimer": ("Disclaimer", [
        ("Estimates, not official figures", "Every calculator on PakToolkit, bijli bill, salary tax, zakat, MDCAT aggregate and the rest, provides an estimate calculated from published rates, slabs and formulas. The official document always wins: your DISCO-issued electricity bill, an FBR assessment, a university merit list or a government notification overrides anything shown here."),
        ("Rates change", "Electricity tariffs, tax slabs and the zakat nisab are revised through official notifications from time to time. We update PakToolkit after such changes and, where a figure can vary, we make it editable on the page itself so you can match your latest official document."),
        ("No professional advice", "Nothing on PakToolkit is legal, tax, religious or financial advice. For personal decisions, especially zakat and tax, consult a qualified scholar or professional alongside the official sources."),
    ]),
}

# --- ZubanAi merge categories (2026-12-03) ---
CATEGORIES["urdu-ai-tools"] = {
    "name": "Urdu & AI Tools",
    "icon": "🎙️",
    "intro": "Urdu-first tools powered by your browser and AI: speak Urdu and get written text with the Urdu voice typing tool, free and with no account. Speech is converted by your browser's speech service and your written text stays on your device.",
    "tools": ["urdu-voice-typing"],
    "body": [
        "This section is for Urdu first work. The Urdu Voice Typing tool turns spoken Urdu into written Urdu text in your browser: press the mic, speak naturally, and copy the text into a message, note or application, or download it as TXT, DOC or PDF. It suits anyone who speaks Urdu fluently but finds the Urdu keyboard slow, students dictating essays, shopkeepers writing messages, and elders who would rather talk than type.",
        "The common mistake is dictating in a noisy room or holding the phone too close, both blur the words. A quiet corner, the phone a little away from your mouth, and short natural sentences give the cleanest result. Keep Musalsal mode on for long dictation so the tool restarts itself after pauses, and give the finished text one read before sending, names and numbers deserve a check.",
        "Speech is converted by your browser's own speech service, Chrome works best, and the written text is saved only in your browser on your device. For tested AI photo and shadi card prompts, see the AI Prompts collection linked below.",
    ],
    "faqs": [
        ("Is Urdu voice typing free?", "Yes, completely free, with no sign-up and no limit from our side."),
        ("Which browser works best?", "Google Chrome on Android or desktop gives the best Urdu recognition. Some browsers do not support voice typing at all, and the tool tells you clearly if yours is one of them."),
        ("Is my written text uploaded anywhere?", "No. Speech conversion happens through your browser's built-in speech service, and the written text is saved only in your browser on your own device."),
    ],
}
CATEGORIES["ai-prompts"] = {
    "name": "AI Prompts",
    "icon": "✨",
    "intro": "Tested AI prompts, each one actually run on Gemini before publishing: Lollywood photo prompts that turn your photo into classic Pakistani film looks, and shadi card prompts for Mehndi, Nikah, Baraat, Walima and Save-the-Date designs. Every prompt comes in two versions, one for Gemini and one for GPT, with a copy button.",
    "tools": ["80s-lollywood-photo-prompt", "90s-lollywood-poster-prompt", "70s-studio-portrait-prompt", "vhs-photo-prompt", "classic-film-scene-prompt", "mehndi-card-prompt", "nikah-card-prompt", "baraat-card-prompt", "walima-card-prompt", "save-the-date-card-prompt"],
}


TOOLS["urdu-voice-typing"] = _tool(
    "urdu-voice-typing", "urdu-ai-tools", "Urdu Voice Typing", "🎙️",
    "Speak Urdu and get written Urdu text, free, in your browser.",
    "Bol kar Urdu mein likhein: press the mic, speak Urdu, and watch your words appear as written Urdu text. Built for messages, notes, applications and anything you would rather say than type. Your voice is processed by your browser's speech service and your text stays on your device, saved automatically so a refresh never loses it.",
    "\n<label for=\"zv-lang\">Language / Zabaan</label>\n<select id=\"zv-lang\">\n<option value=\"ur-PK\" selected>اردو (Pakistan)</option>\n<option value=\"en-US\">English (US)</option>\n<option value=\"hi-IN\">हिंदी (India)</option>\n<option value=\"bn-BD\">বাংলা (Bangladesh)</option>\n<option value=\"ar-SA\">العربية (Saudi)</option>\n<option value=\"ps-AF\">پښتو (Afghanistan)</option>\n<option value=\"pa-IN\">ਪੰਜਾਬੀ (India)</option>\n</select>\n<label style=\"display:block;margin-top:10px\"><input type=\"checkbox\" id=\"zv-cont\" checked> Musalsal mode (auto-restart after pauses)</label>\n<button class=\"zv-mic\" id=\"zv-mic\" type=\"button\" aria-label=\"Start or stop voice typing\">🎙</button>\n<p class=\"zv-mic-label\" id=\"zv-mic-label\">Start</p>\n<p class=\"zv-status\" id=\"zv-status\">Start dabayein aur bolna shuru karein. Aap ka text khud mehfooz ho jata hai.</p>\n<textarea class=\"zv-text\" id=\"zv-text\" placeholder=\"Aap ke alfaaz yahan zahir honge…\" dir=\"auto\"></textarea>\n<div class=\"zv-row\" style=\"margin-top:8px\">\n<span class=\"zv-meta\" id=\"zv-count\">0 alfaaz · 0 haroof</span>\n<button class=\"btn secondary\" id=\"zv-fminus\" type=\"button\">A−</button>\n<button class=\"btn secondary\" id=\"zv-fplus\" type=\"button\">A+</button>\n</div>\n<div class=\"zv-row\">\n<button class=\"btn\" id=\"zv-copy\" type=\"button\">📋 Copy</button>\n<button class=\"btn secondary\" id=\"zv-share\" type=\"button\">WhatsApp Share</button>\n<button class=\"btn secondary\" id=\"zv-clear\" type=\"button\">Saaf Karein</button>\n<button class=\"btn secondary\" id=\"zv-undo\" type=\"button\" style=\"display:none\">↩ Undo</button>\n</div>\n<div class=\"zv-row\">\n<button class=\"btn secondary\" id=\"zv-txt\" type=\"button\">📄 TXT</button>\n<button class=\"btn secondary\" id=\"zv-doc\" type=\"button\">📘 DOC</button>\n<button class=\"btn secondary\" id=\"zv-pdf\" type=\"button\">📕 PDF</button>\n</div>\n",
    ["Pick your language, Urdu (Pakistan) is selected by default.", "Press the big mic button and allow microphone access when the browser asks.", "Speak naturally. Your words appear in the box, and final words are added as you go.", "Keep Musalsal mode on for long dictation, the tool restarts itself after pauses.", "Copy the text, share it on WhatsApp, or download it as TXT, DOC or PDF."],
    "This tool uses the speech recognition built into your browser (Chrome works best). Your speech is converted by the browser's speech service, the written text is stored only in your own browser, and the text box auto-saves locally, so closing or refreshing the page does not lose your words. The Clear button keeps an Undo, just in case.",
    "A student dictates a full Urdu essay in three minutes instead of typing it letter by letter on a phone keyboard.",
    [("Is Urdu voice typing free?", "Yes, completely free, with no sign-up and no limit from our side."), ("Which browser works best?", "Google Chrome on Android or desktop gives the best Urdu recognition. Some browsers do not support voice typing at all, and the tool tells you clearly if yours is one of them."), ("Is my voice uploaded anywhere?", "Speech conversion happens through your browser's built-in speech service. The written text is saved only in your browser on your own device, never on our servers."), ("Can I type in Roman Urdu instead?", "The tool writes the script of the language you pick. For Urdu it writes Urdu script, which is what most readers and offices expect.")], False,
    "<p class=\"note\">Tip: a quiet room and holding the phone a little away from your mouth gives the cleanest Urdu recognition.</p><script src=\"/assets/zuban.js\" defer></script>", steps_ur=["اپنی زبان منتخب کریں، اردو پہلے سے منتخب ہے۔", "بڑا مائک والا بٹن دبائیں اور مائک کی اجازت دیں۔", "قدرتی انداز میں بولیں، آپ کے الفاظ یہاں لکھے ظاہر ہوں گے۔", "متن کاپی کریں، واٹس ایپ پر بھیجیں یا فائل ڈاؤن لوڈ کریں۔"])


TOOLS["80s-lollywood-photo-prompt"] = _tool(
    "80s-lollywood-photo-prompt", "ai-prompts", "80s Lollywood Film Still", "🎬",
    "Apni saaf, samne wali photo upload karke yeh prompt paste karein.",
    "80s Lollywood Film Still: a tested AI prompt in two versions, one for Gemini and one for GPT, with a copy button. Apni saaf, samne wali photo upload karke yeh prompt paste karein. Nataij mein chehra badal jaye to dobara chalain, pehchan barqarar rehna hi is prompt ki shart hai.",
    "\n<div class=\"zv-tabs\" role=\"group\" aria-label=\"Choose your AI app\">\n<button class=\"zv-tab on\" type=\"button\" data-zv-tab=\"gem\">Gemini ke liye</button>\n<button class=\"zv-tab\" type=\"button\" data-zv-tab=\"gpt\">GPT ke liye</button>\n</div>\n<div class=\"zv-panel\" data-zv-panel=\"gem\">\n<div class=\"zv-prompt\">Transform this photo into a 1980s Pakistani Lollywood film still. Keep my face, hairstyle and features exactly the same and fully recognisable. Dress me in a classic 80s Lollywood hero outfit, dramatic studio lighting, rich slightly faded film colours, soft film grain, cinematic background of a vintage film set. The mood should feel like a real frame from an old Urdu film, not a cartoon or painting.</div>\n<button class=\"btn\" type=\"button\" data-zv-copy>📋 Gemini Prompt Copy Karein</button>\n</div>\n<div class=\"zv-panel\" data-zv-panel=\"gpt\" hidden>\n<div class=\"zv-prompt\">Edit this photo into a still from a 1980s Lollywood (Pakistani Urdu) film. Preserve my identity 100%, same face, same features, no beautification. Change only the styling: period 80s hero clothing, dramatic cinema lighting, warm faded film-stock colours, light grain, blurred vintage film-set background. Photorealistic, like a scanned film frame.</div>\n<button class=\"btn\" type=\"button\" data-zv-copy>📋 GPT Prompt Copy Karein</button>\n</div>\n",
    ["Open Gemini or ChatGPT and upload a clear, front-facing photo of yourself.", "Come back here, pick the Gemini or GPT version above, and press the copy button.", "Paste the prompt with your photo and run it.", "If the face changes too much, run it again, keeping your identity is the first rule of this prompt."],
    "This prompt was written for how Gemini and GPT actually edit photos: it locks your face and identity first, then changes only the styling, light and setting around you. It was tested on a real photo before being published here, and the tested result is shown below.",
    "The portrait below was made with this exact prompt and a single ordinary photo.",
    [("Will the AI change my face?", "The prompt instructs the AI to keep your face 100% identical. If a result still changes you, run it again, and prefer a clear front-facing photo."), ("Is this prompt free?", "Yes. The prompt is free, and both Gemini and ChatGPT have free tiers you can use it on."), ("Why are there two versions?", "Gemini and GPT respond to wording differently, so each prompt is written and adjusted separately for the two apps.")], False,
    "<h2>Tested result</h2>\n<img class=\"zv-result\" src=\"/assets/prompts/A1-80s-film-still.jpg\" alt=\"80s Lollywood Film Still tested result\" width=\"900\" height=\"672\" loading=\"lazy\">\n<p class=\"note\">✓ TESTED: Gemini par test: PASS, chehra pehchan mein raha, film-set wala look asal mein aaya. The GPT version will be marked tested here once its run is done.</p>\n<p>Apni saaf, samne wali photo upload karke yeh prompt paste karein. Nataij mein chehra badal jaye to dobara chalain, pehchan barqarar rehna hi is prompt ki shart hai.</p>\n<script src=\"/assets/zuban.js\" defer></script>")


TOOLS["90s-lollywood-poster-prompt"] = _tool(
    "90s-lollywood-poster-prompt", "ai-prompts", "90s Lollywood Poster Hero", "🎞️",
    "Poster par title khud na likhwain, AI aksar haroof bigaar deta hai.",
    "90s Lollywood Poster Hero: a tested AI prompt in two versions, one for Gemini and one for GPT, with a copy button. Poster par title khud na likhwain, AI aksar haroof bigaar deta hai. Khali jagah chorne wala hissa prompt mein hai, naam baad mein kisi editor mein likhein. Note: chehra aksar hand-painted poster andaaz mein banta hai, asal purane posters aise hi hote thay.",
    "\n<div class=\"zv-tabs\" role=\"group\" aria-label=\"Choose your AI app\">\n<button class=\"zv-tab on\" type=\"button\" data-zv-tab=\"gem\">Gemini ke liye</button>\n<button class=\"zv-tab\" type=\"button\" data-zv-tab=\"gpt\">GPT ke liye</button>\n</div>\n<div class=\"zv-panel\" data-zv-panel=\"gem\">\n<div class=\"zv-prompt\">Turn this photo into a 1990s Lollywood movie poster portrait. Keep my face exactly as it is. Bold poster styling: dramatic sky background, strong rim light, intense heroic expression mood, vibrant hand-painted poster colours with a photographic face. Leave clean empty space at the top for a film title.</div>\n<button class=\"btn\" type=\"button\" data-zv-copy>📋 Gemini Prompt Copy Karein</button>\n</div>\n<div class=\"zv-panel\" data-zv-panel=\"gpt\" hidden>\n<div class=\"zv-prompt\">Make this photo look like the hero portrait on a 1990s Pakistani film poster. Do not change my facial features at all. Use the classic poster recipe: dramatic clouds, strong side light, saturated painted-poster colours around a realistic face, and empty space at the top where a title would go. No text, no letters.</div>\n<button class=\"btn\" type=\"button\" data-zv-copy>📋 GPT Prompt Copy Karein</button>\n</div>\n",
    ["Open Gemini or ChatGPT and upload a clear, front-facing photo of yourself.", "Come back here, pick the Gemini or GPT version above, and press the copy button.", "Paste the prompt with your photo and run it.", "If the face changes too much, run it again, keeping your identity is the first rule of this prompt."],
    "This prompt was written for how Gemini and GPT actually edit photos: it locks your face and identity first, then changes only the styling, light and setting around you. It was tested on a real photo before being published here, and the tested result is shown below.",
    "The portrait below was made with this exact prompt and a single ordinary photo.",
    [("Will the AI change my face?", "The prompt instructs the AI to keep your face 100% identical. If a result still changes you, run it again, and prefer a clear front-facing photo."), ("Is this prompt free?", "Yes. The prompt is free, and both Gemini and ChatGPT have free tiers you can use it on."), ("Why are there two versions?", "Gemini and GPT respond to wording differently, so each prompt is written and adjusted separately for the two apps.")], False,
    "<h2>Tested result</h2>\n<img class=\"zv-result\" src=\"/assets/prompts/A2-90s-poster-hero.jpg\" alt=\"90s Lollywood Poster Hero tested result\" width=\"900\" height=\"900\" loading=\"lazy\">\n<p class=\"note\">✓ TESTED: Gemini par test: PASS, poster look aaya, upar title ki jagah khaali rahi, koi text nahi aaya. The GPT version will be marked tested here once its run is done.</p>\n<p>Poster par title khud na likhwain, AI aksar haroof bigaar deta hai. Khali jagah chorne wala hissa prompt mein hai, naam baad mein kisi editor mein likhein. Note: chehra aksar hand-painted poster andaaz mein banta hai, asal purane posters aise hi hote thay.</p>\n<script src=\"/assets/zuban.js\" defer></script>")


TOOLS["70s-studio-portrait-prompt"] = _tool(
    "70s-studio-portrait-prompt", "ai-prompts", "70s Golden Era Studio Portrait", "📸",
    "Yeh prompt bare size ki purani photo wale andaaz ke liye hai, is liye photo jitni saaf hogi nateeja utna behtar hoga.",
    "70s Golden Era Studio Portrait: a tested AI prompt in two versions, one for Gemini and one for GPT, with a copy button. Yeh prompt bare size ki purani photo wale andaaz ke liye hai, is liye photo jitni saaf hogi nateeja utna behtar hoga. Halki si grain asal look ka hissa hai, kharabi nahi.",
    "\n<div class=\"zv-tabs\" role=\"group\" aria-label=\"Choose your AI app\">\n<button class=\"zv-tab on\" type=\"button\" data-zv-tab=\"gem\">Gemini ke liye</button>\n<button class=\"zv-tab\" type=\"button\" data-zv-tab=\"gpt\">GPT ke liye</button>\n</div>\n<div class=\"zv-panel\" data-zv-panel=\"gem\">\n<div class=\"zv-prompt\">Recreate this photo as a 1970s golden-era Pakistani film studio portrait. Same person, same face, unchanged. Elegant period styling, soft glamour lighting, deep warm background, fine film grain, the polished look of classic Lahore studio photography. Photorealistic and dignified.</div>\n<button class=\"btn\" type=\"button\" data-zv-copy>📋 Gemini Prompt Copy Karein</button>\n</div>\n<div class=\"zv-panel\" data-zv-panel=\"gpt\" hidden>\n<div class=\"zv-prompt\">Edit this photo into a 1970s Pakistani cinema studio portrait. Keep my identity and face exactly unchanged. Apply only the era: classic studio backdrop, soft glamour light, warm tones, subtle grain, formal period styling. It must look like a real photograph from that time, not a filter.</div>\n<button class=\"btn\" type=\"button\" data-zv-copy>📋 GPT Prompt Copy Karein</button>\n</div>\n",
    ["Open Gemini or ChatGPT and upload a clear, front-facing photo of yourself.", "Come back here, pick the Gemini or GPT version above, and press the copy button.", "Paste the prompt with your photo and run it.", "If the face changes too much, run it again, keeping your identity is the first rule of this prompt."],
    "This prompt was written for how Gemini and GPT actually edit photos: it locks your face and identity first, then changes only the styling, light and setting around you. It was tested on a real photo before being published here, and the tested result is shown below.",
    "The portrait below was made with this exact prompt and a single ordinary photo.",
    [("Will the AI change my face?", "The prompt instructs the AI to keep your face 100% identical. If a result still changes you, run it again, and prefer a clear front-facing photo."), ("Is this prompt free?", "Yes. The prompt is free, and both Gemini and ChatGPT have free tiers you can use it on."), ("Why are there two versions?", "Gemini and GPT respond to wording differently, so each prompt is written and adjusted separately for the two apps.")], False,
    "<h2>Tested result</h2>\n<img class=\"zv-result\" src=\"/assets/prompts/A3-70s-studio-portrait.jpg\" alt=\"70s Golden Era Studio Portrait tested result\" width=\"900\" height=\"900\" loading=\"lazy\">\n<p class=\"note\">✓ TESTED: Gemini par test: PASS, is batch ki sab se mazboot pehchan, photorealistic studio look. The GPT version will be marked tested here once its run is done.</p>\n<p>Yeh prompt bare size ki purani photo wale andaaz ke liye hai, is liye photo jitni saaf hogi nateeja utna behtar hoga. Halki si grain asal look ka hissa hai, kharabi nahi.</p>\n<script src=\"/assets/zuban.js\" defer></script>")


TOOLS["vhs-photo-prompt"] = _tool(
    "vhs-photo-prompt", "ai-prompts", "Vintage VHS Film Frame", "📼",
    "Is prompt ka v2 version hai, pehla version halka raha tha, yeh durust karke dobara parakha gaya hai.",
    "Vintage VHS Film Frame: a tested AI prompt in two versions, one for Gemini and one for GPT, with a copy button. Is prompt ka v2 version hai, pehla version halka raha tha, yeh durust karke dobara parakha gaya hai. PAUSE aur timecode jaisay nishan is look ka hissa hain.",
    "\n<div class=\"zv-tabs\" role=\"group\" aria-label=\"Choose your AI app\">\n<button class=\"zv-tab on\" type=\"button\" data-zv-tab=\"gem\">Gemini ke liye</button>\n<button class=\"zv-tab\" type=\"button\" data-zv-tab=\"gpt\">GPT ke liye</button>\n</div>\n<div class=\"zv-panel\" data-zv-panel=\"gem\">\n<div class=\"zv-prompt\">Transform this photo into a scene from a classic Pakistani film as it would look recorded on an old VHS tape. Keep my face 100% identical and recognisable. Change the scene around me: a vintage film interior with period furniture, and dress me in classic film-era clothing. Make the VHS effect strong and unmistakable: visible horizontal tracking lines, slight chromatic fringing, interlaced softness, warm faded colours, and a 4:3 frame. It should clearly look like a paused VHS film frame, not a normal photo with a light filter.</div>\n<button class=\"btn\" type=\"button\" data-zv-copy>📋 Gemini Prompt Copy Karein</button>\n</div>\n<div class=\"zv-panel\" data-zv-panel=\"gpt\" hidden>\n<div class=\"zv-prompt\">Convert this photo into a still from a VHS-era Pakistani movie recording. Preserve my face and identity exactly. Add the honest VHS signs: mild softness, warm colour shift, faint noise near the frame edges, 4:3 crop. Nostalgic but still clearly me, do not overdo the damage.</div>\n<button class=\"btn\" type=\"button\" data-zv-copy>📋 GPT Prompt Copy Karein</button>\n</div>\n",
    ["Open Gemini or ChatGPT and upload a clear, front-facing photo of yourself.", "Come back here, pick the Gemini or GPT version above, and press the copy button.", "Paste the prompt with your photo and run it.", "If the face changes too much, run it again, keeping your identity is the first rule of this prompt."],
    "This prompt was written for how Gemini and GPT actually edit photos: it locks your face and identity first, then changes only the styling, light and setting around you. It was tested on a real photo before being published here, and the tested result is shown below.",
    "The portrait below was made with this exact prompt and a single ordinary photo.",
    [("Will the AI change my face?", "The prompt instructs the AI to keep your face 100% identical. If a result still changes you, run it again, and prefer a clear front-facing photo."), ("Is this prompt free?", "Yes. The prompt is free, and both Gemini and ChatGPT have free tiers you can use it on."), ("Why are there two versions?", "Gemini and GPT respond to wording differently, so each prompt is written and adjusted separately for the two apps.")], False,
    "<h2>Tested result</h2>\n<img class=\"zv-result\" src=\"/assets/prompts/A4-vhs-frame-v2.jpg\" alt=\"Vintage VHS Film Frame tested result\" width=\"900\" height=\"672\" loading=\"lazy\">\n<p class=\"note\">✓ TESTED: Gemini par test: v1 partial tha, v2 PASS, manzar badal gaya, VHS asar wazeh, chehra pehchan mein. The GPT version will be marked tested here once its run is done.</p>\n<p>Is prompt ka v2 version hai, pehla version halka raha tha, yeh durust karke dobara parakha gaya hai. PAUSE aur timecode jaisay nishan is look ka hissa hain.</p>\n<script src=\"/assets/zuban.js\" defer></script>")


TOOLS["classic-film-scene-prompt"] = _tool(
    "classic-film-scene-prompt", "ai-prompts", "Classic Film Romantic Scene", "💐",
    "Is prompt mein doosra koi shakhs nahi aayega, manzar sirf aap ke gird bane ga.",
    "Classic Film Romantic Scene: a tested AI prompt in two versions, one for Gemini and one for GPT, with a copy button. Is prompt mein doosra koi shakhs nahi aayega, manzar sirf aap ke gird bane ga. Bagh wala manzar pasand na ho to 'garden' ki jagah 'old Lahore street' likh kar bhi chala sakte hain.",
    "\n<div class=\"zv-tabs\" role=\"group\" aria-label=\"Choose your AI app\">\n<button class=\"zv-tab on\" type=\"button\" data-zv-tab=\"gem\">Gemini ke liye</button>\n<button class=\"zv-tab\" type=\"button\" data-zv-tab=\"gpt\">GPT ke liye</button>\n</div>\n<div class=\"zv-panel\" data-zv-panel=\"gem\">\n<div class=\"zv-prompt\">Place me, with my face completely unchanged, into a classic Pakistani film romantic scene: a beautiful garden at golden hour, soft dreamy light, gentle film colours of the golden era, cinematic and tasteful. I remain the only person in the frame, photorealistic, like a song sequence still.</div>\n<button class=\"btn\" type=\"button\" data-zv-copy>📋 Gemini Prompt Copy Karein</button>\n</div>\n<div class=\"zv-panel\" data-zv-panel=\"gpt\" hidden>\n<div class=\"zv-prompt\">Put me into a golden-era Pakistani film song scene while keeping my face 100% identical to the photo. Setting: garden, golden-hour light, soft classic film colours, dreamy but photorealistic. Only me in the frame, no other people, no text.</div>\n<button class=\"btn\" type=\"button\" data-zv-copy>📋 GPT Prompt Copy Karein</button>\n</div>\n",
    ["Open Gemini or ChatGPT and upload a clear, front-facing photo of yourself.", "Come back here, pick the Gemini or GPT version above, and press the copy button.", "Paste the prompt with your photo and run it.", "If the face changes too much, run it again, keeping your identity is the first rule of this prompt."],
    "This prompt was written for how Gemini and GPT actually edit photos: it locks your face and identity first, then changes only the styling, light and setting around you. It was tested on a real photo before being published here, and the tested result is shown below.",
    "The portrait below was made with this exact prompt and a single ordinary photo.",
    [("Will the AI change my face?", "The prompt instructs the AI to keep your face 100% identical. If a result still changes you, run it again, and prefer a clear front-facing photo."), ("Is this prompt free?", "Yes. The prompt is free, and both Gemini and ChatGPT have free tiers you can use it on."), ("Why are there two versions?", "Gemini and GPT respond to wording differently, so each prompt is written and adjusted separately for the two apps.")], False,
    "<h2>Tested result</h2>\n<img class=\"zv-result\" src=\"/assets/prompts/A5-romantic-scene.jpg\" alt=\"Classic Film Romantic Scene tested result\" width=\"900\" height=\"900\" loading=\"lazy\">\n<p class=\"note\">✓ TESTED: Gemini par test: PASS, bagh aur golden hour wala song-sequence look, frame mein sirf aik shakhs. The GPT version will be marked tested here once its run is done.</p>\n<p>Is prompt mein doosra koi shakhs nahi aayega, manzar sirf aap ke gird bane ga. Bagh wala manzar pasand na ho to 'garden' ki jagah 'old Lahore street' likh kar bhi chala sakte hain.</p>\n<script src=\"/assets/zuban.js\" defer></script>")


TOOLS["mehndi-card-prompt"] = _tool(
    "mehndi-card-prompt", "ai-prompts", "Mehndi Card · Marigold & Dholki", "🌼",
    "AI se card par naam/lafz na likhwain, woh bigad jata hai.",
    "Mehndi Card · Marigold & Dholki: a tested AI prompt in two versions, one for Gemini and one for GPT, with a copy button. AI se card par naam/lafz na likhwain, woh bigad jata hai. Yeh sirf background/design hai, tafseel baad mein PakToolkit Wedding Maker ya Canva mein likhein.",
    "\n<div class=\"zv-tabs\" role=\"group\" aria-label=\"Choose your AI app\">\n<button class=\"zv-tab on\" type=\"button\" data-zv-tab=\"gem\">Gemini ke liye</button>\n<button class=\"zv-tab\" type=\"button\" data-zv-tab=\"gpt\">GPT ke liye</button>\n</div>\n<div class=\"zv-panel\" data-zv-panel=\"gem\">\n<div class=\"zv-prompt\">Design a Pakistani Mehndi invitation card background, vertical portrait format. Marigold flowers, dholki and colourful bunting, festive yellow-green theme, rich traditional patterns. Keep the centre area clean and empty for invitation text. No words, no letters, no people. High quality, print-ready look.</div>\n<button class=\"btn\" type=\"button\" data-zv-copy>📋 Gemini Prompt Copy Karein</button>\n</div>\n<div class=\"zv-panel\" data-zv-panel=\"gpt\" hidden>\n<div class=\"zv-prompt\">Create a vertical Pakistani Mehndi invitation design: marigold garlands, a decorated dholki, bright festive colours (yellow, green, orange), traditional motifs around the borders. The middle must stay clean and empty for text to be added later. No text, no typography, no faces.</div>\n<button class=\"btn\" type=\"button\" data-zv-copy>📋 GPT Prompt Copy Karein</button>\n</div>\n",
    ["Open Gemini or ChatGPT, no photo needed.", "Pick the Gemini or GPT version above and press the copy button.", "Paste the prompt and run it, the card design is generated with an empty centre.", "Add names, date and venue yourself in any editor, for a full invitation try our Wedding Invitation Maker."],
    "This prompt designs the card background only, and deliberately keeps the centre empty and free of AI-written words, because AI lettering comes out garbled. It was tested on Gemini before publishing, and the tested result is shown below.",
    "The card below was generated with this exact prompt, ready for real names and details to be added.",
    [("Why is the centre empty?", "AI-generated Urdu and English lettering usually comes out wrong. The design leaves the centre clean so you can add correct names and dates yourself."), ("Can I get the design in other colours?", "Yes, change the colour words in the prompt, for example 'ivory and gold' to 'maroon and gold', and run it again."), ("Is this prompt free?", "Yes. The prompt is free, and both Gemini and ChatGPT have free tiers you can use it on.")], False,
    "<h2>Tested result</h2>\n<img class=\"zv-result\" src=\"/assets/prompts/B1-mehndi-card.jpg\" alt=\"Mehndi Card · Marigold & Dholki tested result\" width=\"502\" height=\"900\" loading=\"lazy\">\n<p class=\"note\">✓ TESTED: Gemini par test: PASS, beech khaali, koi text nahi, full-bleed vertical design. The GPT version will be marked tested here once its run is done.</p>\n<p>AI se card par naam/lafz na likhwain, woh bigad jata hai. Yeh sirf background/design hai, tafseel baad mein PakToolkit Wedding Maker ya Canva mein likhein.</p>\n<script src=\"/assets/zuban.js\" defer></script>")


TOOLS["nikah-card-prompt"] = _tool(
    "nikah-card-prompt", "ai-prompts", "Nikah Card · Ivory & Gold", "🤲",
    "Nikah card ki khoobsurti sadgi mein hai, is liye prompt rang halka rakhta hai.",
    "Nikah Card · Ivory & Gold: a tested AI prompt in two versions, one for Gemini and one for GPT, with a copy button. Nikah card ki khoobsurti sadgi mein hai, is liye prompt rang halka rakhta hai. Zyada chamak chahiye to 'soft gold' ki jagah 'rich gold' likh dein.",
    "\n<div class=\"zv-tabs\" role=\"group\" aria-label=\"Choose your AI app\">\n<button class=\"zv-tab on\" type=\"button\" data-zv-tab=\"gem\">Gemini ke liye</button>\n<button class=\"zv-tab\" type=\"button\" data-zv-tab=\"gpt\">GPT ke liye</button>\n</div>\n<div class=\"zv-panel\" data-zv-panel=\"gem\">\n<div class=\"zv-prompt\">Design an elegant Pakistani Nikah invitation card background as a FLAT DIGITAL DESIGN that fills the entire image edge to edge, not a photograph of a physical card, no table, no fabric, no surface, no background scene around the card, no shadows, no perspective. Vertical portrait. Ivory and soft gold theme, delicate Islamic geometric patterns, a subtle arch (mehrab) frame, minimal and graceful. Centre kept empty for text. No words, no calligraphy, no people.</div>\n<button class=\"btn\" type=\"button\" data-zv-copy>📋 Gemini Prompt Copy Karein</button>\n</div>\n<div class=\"zv-panel\" data-zv-panel=\"gpt\" hidden>\n<div class=\"zv-prompt\">Generate a vertical Nikah invitation background as a FLAT DIGITAL DESIGN filling the entire image edge to edge (not a photograph of a physical card, no surface or backdrop), in ivory and gold: fine Islamic geometric border, a soft mehrab arch framing an empty centre, premium minimal look suitable for a Pakistani wedding. No text, no Arabic calligraphy, no human figures.</div>\n<button class=\"btn\" type=\"button\" data-zv-copy>📋 GPT Prompt Copy Karein</button>\n</div>\n",
    ["Open Gemini or ChatGPT, no photo needed.", "Pick the Gemini or GPT version above and press the copy button.", "Paste the prompt and run it, the card design is generated with an empty centre.", "Add names, date and venue yourself in any editor, for a full invitation try our Wedding Invitation Maker."],
    "This prompt designs the card background only, and deliberately keeps the centre empty and free of AI-written words, because AI lettering comes out garbled. It was tested on Gemini before publishing, and the tested result is shown below.",
    "The card below was generated with this exact prompt, ready for real names and details to be added.",
    [("Why is the centre empty?", "AI-generated Urdu and English lettering usually comes out wrong. The design leaves the centre clean so you can add correct names and dates yourself."), ("Can I get the design in other colours?", "Yes, change the colour words in the prompt, for example 'ivory and gold' to 'maroon and gold', and run it again."), ("Is this prompt free?", "Yes. The prompt is free, and both Gemini and ChatGPT have free tiers you can use it on.")], False,
    "<h2>Tested result</h2>\n<img class=\"zv-result\" src=\"/assets/prompts/B2-nikah-card-v2.jpg\" alt=\"Nikah Card · Ivory & Gold tested result\" width=\"502\" height=\"900\" loading=\"lazy\">\n<p class=\"note\">✓ TESTED: Gemini par test: PASS (v2), koi nakli calligraphy nahi aayi, beech khaali, flat full-frame design. The GPT version will be marked tested here once its run is done.</p>\n<p>Nikah card ki khoobsurti sadgi mein hai, is liye prompt rang halka rakhta hai. Zyada chamak chahiye to 'soft gold' ki jagah 'rich gold' likh dein.</p>\n<script src=\"/assets/zuban.js\" defer></script>")


TOOLS["baraat-card-prompt"] = _tool(
    "baraat-card-prompt", "ai-prompts", "Baraat Card · Royal Red & Gold", "🎉",
    "Yeh sab se rang-bharpoor design hai, Baraat wale din ke liye.",
    "Baraat Card · Royal Red & Gold: a tested AI prompt in two versions, one for Gemini and one for GPT, with a copy button. Yeh sab se rang-bharpoor design hai, Baraat wale din ke liye. Walima ke liye yehi prompt rang badal kar (Walima wala prompt) istemal karein.",
    "\n<div class=\"zv-tabs\" role=\"group\" aria-label=\"Choose your AI app\">\n<button class=\"zv-tab on\" type=\"button\" data-zv-tab=\"gem\">Gemini ke liye</button>\n<button class=\"zv-tab\" type=\"button\" data-zv-tab=\"gpt\">GPT ke liye</button>\n</div>\n<div class=\"zv-panel\" data-zv-panel=\"gem\">\n<div class=\"zv-prompt\">Design a grand Pakistani Baraat invitation card background, vertical portrait. Deep red and gold, royal traditional motifs, elegant lanterns and floral corners, festive and rich. Keep the centre clean and empty for the invitation text. No words, no letters, no people.</div>\n<button class=\"btn\" type=\"button\" data-zv-copy>📋 Gemini Prompt Copy Karein</button>\n</div>\n<div class=\"zv-panel\" data-zv-panel=\"gpt\" hidden>\n<div class=\"zv-prompt\">Create a vertical Baraat invitation design: deep red with gold traditional Pakistani patterns, ornate corners, lanterns, a luxurious wedding feel. Empty clean centre for text added later. No typography, no text, no faces.</div>\n<button class=\"btn\" type=\"button\" data-zv-copy>📋 GPT Prompt Copy Karein</button>\n</div>\n",
    ["Open Gemini or ChatGPT, no photo needed.", "Pick the Gemini or GPT version above and press the copy button.", "Paste the prompt and run it, the card design is generated with an empty centre.", "Add names, date and venue yourself in any editor, for a full invitation try our Wedding Invitation Maker."],
    "This prompt designs the card background only, and deliberately keeps the centre empty and free of AI-written words, because AI lettering comes out garbled. It was tested on Gemini before publishing, and the tested result is shown below.",
    "The card below was generated with this exact prompt, ready for real names and details to be added.",
    [("Why is the centre empty?", "AI-generated Urdu and English lettering usually comes out wrong. The design leaves the centre clean so you can add correct names and dates yourself."), ("Can I get the design in other colours?", "Yes, change the colour words in the prompt, for example 'ivory and gold' to 'maroon and gold', and run it again."), ("Is this prompt free?", "Yes. The prompt is free, and both Gemini and ChatGPT have free tiers you can use it on.")], False,
    "<h2>Tested result</h2>\n<img class=\"zv-result\" src=\"/assets/prompts/B3-baraat-card.jpg\" alt=\"Baraat Card · Royal Red & Gold tested result\" width=\"502\" height=\"900\" loading=\"lazy\">\n<p class=\"note\">✓ TESTED: Gemini par test: PASS, surkh/sunehra, lanterns dono taraf, beech khaali, koi text nahi. The GPT version will be marked tested here once its run is done.</p>\n<p>Yeh sab se rang-bharpoor design hai, Baraat wale din ke liye. Walima ke liye yehi prompt rang badal kar (Walima wala prompt) istemal karein.</p>\n<script src=\"/assets/zuban.js\" defer></script>")


TOOLS["walima-card-prompt"] = _tool(
    "walima-card-prompt", "ai-prompts", "Walima Card · Pastel Elegance", "🌸",
    "Walima ka mood halka rakha gaya hai taake Mehndi/Baraat se farq saaf lage.",
    "Walima Card · Pastel Elegance: a tested AI prompt in two versions, one for Gemini and one for GPT, with a copy button. Walima ka mood halka rakha gaya hai taake Mehndi/Baraat se farq saaf lage. Chaaron cards aik hi set ki tarah istemal karne ke liye banaye gaye hain.",
    "\n<div class=\"zv-tabs\" role=\"group\" aria-label=\"Choose your AI app\">\n<button class=\"zv-tab on\" type=\"button\" data-zv-tab=\"gem\">Gemini ke liye</button>\n<button class=\"zv-tab\" type=\"button\" data-zv-tab=\"gpt\">GPT ke liye</button>\n</div>\n<div class=\"zv-panel\" data-zv-panel=\"gem\">\n<div class=\"zv-prompt\">Design a soft, elegant Pakistani Walima invitation card background as a FLAT DIGITAL DESIGN that fills the entire image edge to edge, not a photograph of a physical card, no table, no fabric, no surface, no background scene around the card, no shadows, no perspective. Vertical portrait. Pastel shades with silver and white accents, gentle florals, modern minimal border, calm premium mood. Centre empty for text. No words, no letters, no people.</div>\n<button class=\"btn\" type=\"button\" data-zv-copy>📋 Gemini Prompt Copy Karein</button>\n</div>\n<div class=\"zv-panel\" data-zv-panel=\"gpt\" hidden>\n<div class=\"zv-prompt\">Generate a vertical Walima invitation background as a FLAT DIGITAL DESIGN filling the entire image edge to edge (not a photograph of a physical card, no surface or backdrop): pastel colours, white and silver details, soft floral frame, modern elegant Pakistani wedding style. Keep the middle clean and empty for later text. No text, no people, no calligraphy.</div>\n<button class=\"btn\" type=\"button\" data-zv-copy>📋 GPT Prompt Copy Karein</button>\n</div>\n",
    ["Open Gemini or ChatGPT, no photo needed.", "Pick the Gemini or GPT version above and press the copy button.", "Paste the prompt and run it, the card design is generated with an empty centre.", "Add names, date and venue yourself in any editor, for a full invitation try our Wedding Invitation Maker."],
    "This prompt designs the card background only, and deliberately keeps the centre empty and free of AI-written words, because AI lettering comes out garbled. It was tested on Gemini before publishing, and the tested result is shown below.",
    "The card below was generated with this exact prompt, ready for real names and details to be added.",
    [("Why is the centre empty?", "AI-generated Urdu and English lettering usually comes out wrong. The design leaves the centre clean so you can add correct names and dates yourself."), ("Can I get the design in other colours?", "Yes, change the colour words in the prompt, for example 'ivory and gold' to 'maroon and gold', and run it again."), ("Is this prompt free?", "Yes. The prompt is free, and both Gemini and ChatGPT have free tiers you can use it on.")], False,
    "<h2>Tested result</h2>\n<img class=\"zv-result\" src=\"/assets/prompts/B4-walima-card-v2.jpg\" alt=\"Walima Card · Pastel Elegance tested result\" width=\"502\" height=\"900\" loading=\"lazy\">\n<p class=\"note\">✓ TESTED: Gemini par test: PASS (v2), pastel halka look, beech khaali, flat full-frame design. The GPT version will be marked tested here once its run is done.</p>\n<p>Walima ka mood halka rakha gaya hai taake Mehndi/Baraat se farq saaf lage. Chaaron cards aik hi set ki tarah istemal karne ke liye banaye gaye hain.</p>\n<script src=\"/assets/zuban.js\" defer></script>")


TOOLS["save-the-date-card-prompt"] = _tool(
    "save-the-date-card-prompt", "ai-prompts", "Save-the-Date · WhatsApp Card", "💌",
    "Yeh WhatsApp par bhejne wale size ke liye hai.",
    "Save-the-Date · WhatsApp Card: a tested AI prompt in two versions, one for Gemini and one for GPT, with a copy button. Yeh WhatsApp par bhejne wale size ke liye hai. Tareekh aur naam khud likhein, AI ke likhe hue number aksar ultay ho jate hain.",
    "\n<div class=\"zv-tabs\" role=\"group\" aria-label=\"Choose your AI app\">\n<button class=\"zv-tab on\" type=\"button\" data-zv-tab=\"gem\">Gemini ke liye</button>\n<button class=\"zv-tab\" type=\"button\" data-zv-tab=\"gpt\">GPT ke liye</button>\n</div>\n<div class=\"zv-panel\" data-zv-panel=\"gem\">\n<div class=\"zv-prompt\">Design a square digital save-the-date card background for a Pakistani wedding, made for WhatsApp sharing, as a FLAT DIGITAL DESIGN that fills the entire square image edge to edge, not a photograph of a physical card, no backdrop, no surface, no shadows, no perspective. Elegant floral frame, warm festive colours, a clear empty space in the middle for the date and names. No words, no numbers, no people, bright and readable on a phone screen.</div>\n<button class=\"btn\" type=\"button\" data-zv-copy>📋 Gemini Prompt Copy Karein</button>\n</div>\n<div class=\"zv-panel\" data-zv-panel=\"gpt\" hidden>\n<div class=\"zv-prompt\">Create a square, phone-friendly save-the-date background for a Pakistani wedding, as a FLAT DIGITAL DESIGN filling the entire square edge to edge (not a photograph of a physical card, no backdrop): decorative floral border, warm colours, generous empty centre for names and date to be added later. No text, no numbers, no faces. It must stay clear and bright on a small phone screen.</div>\n<button class=\"btn\" type=\"button\" data-zv-copy>📋 GPT Prompt Copy Karein</button>\n</div>\n",
    ["Open Gemini or ChatGPT, no photo needed.", "Pick the Gemini or GPT version above and press the copy button.", "Paste the prompt and run it, the card design is generated with an empty centre.", "Add names, date and venue yourself in any editor, for a full invitation try our Wedding Invitation Maker."],
    "This prompt designs the card background only, and deliberately keeps the centre empty and free of AI-written words, because AI lettering comes out garbled. It was tested on Gemini before publishing, and the tested result is shown below.",
    "The card below was generated with this exact prompt, ready for real names and details to be added.",
    [("Why is the centre empty?", "AI-generated Urdu and English lettering usually comes out wrong. The design leaves the centre clean so you can add correct names and dates yourself."), ("Can I get the design in other colours?", "Yes, change the colour words in the prompt, for example 'ivory and gold' to 'maroon and gold', and run it again."), ("Is this prompt free?", "Yes. The prompt is free, and both Gemini and ChatGPT have free tiers you can use it on.")], False,
    "<h2>Tested result</h2>\n<img class=\"zv-result\" src=\"/assets/prompts/B5-save-the-date-v2.jpg\" alt=\"Save-the-Date · WhatsApp Card tested result\" width=\"900\" height=\"900\" loading=\"lazy\">\n<p class=\"note\">✓ TESTED: Gemini par test: PASS (v2), square, beech khaali, koi lafz ya number nahi. The GPT version will be marked tested here once its run is done.</p>\n<p>Yeh WhatsApp par bhejne wale size ke liye hai. Tareekh aur naam khud likhein, AI ke likhe hue number aksar ultay ho jate hain.</p>\n<script src=\"/assets/zuban.js\" defer></script>")
