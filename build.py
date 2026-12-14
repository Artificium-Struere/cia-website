#!/usr/bin/env python3
"""Builds the static site into ./docs from the content below.
Edit CONFIG, then run: python3 build.py"""
import html, json, pathlib

ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "docs"

CONFIG = {
    "name": "Community Insurance Advocates",
    "domain": "communityinsuranceadvocates.org",          # e.g. "example.com" (no https://)
    "phone": "",             # e.g. "(412) 555-0100"
    "email": "mgmt@communityinsuranceadvocates.org",           # e.g. "info@example.com"
    "area": "Greater Pittsburgh",
}

PAGES = [  # (file, nav label, title, description)
    ("index.html", "Home", None, "Free storm damage inspections, insurance claim documentation, and vetted, licensed roofing and siding contractors for {area} homeowners."),
    ("how-it-works.html", "How it works", "How it works", "From free inspection to finished roof: the five steps of a storm damage claim with {name}."),
    ("cost.html", "What it costs", "What it costs", "On an approved storm claim, your deductible is your only cost for covered work. If your claim is denied, you owe nothing."),
    ("contractors.html", "Our contractors", "Our contractors", "Every member contractor is registered in Pennsylvania, insured, and signs a written agreement. Or bring a roofer you already trust."),
    ("for-contractors.html", "For contractors", "For contractors", "Retail roofers and siding contractors: join our association and let us run the insurance side of storm work."),
    ("faq.html", "Questions", "Questions homeowners ask", "Answers about storm claims, insurance checks, partial approvals and filing deadlines."),
    ("inspection.html", "Contact", "Book a free inspection", "Request a free roof and siding storm damage inspection in {area}."),
]

E = html.escape
C = CONFIG

def fmt(s):
    return s.format(**C)

LOGO = '<svg width="30" height="30" viewBox="0 0 30 30" aria-hidden="true"><path d="M3 16 15 5l12 11" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M7 15v11h16V15" fill="none" stroke="#ff6a2b" stroke-width="3" stroke-linejoin="round"/></svg>'
CHECK = '<svg width="22" height="22" viewBox="0 0 22 22" aria-hidden="true"><circle cx="11" cy="11" r="11" fill="#ff6a2b"/><path d="M6 11.5l3.2 3.2L16 8" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
HERO_SVG = (ROOT / "src/hero.svg").read_text().strip()

def nav_links(current, cls=""):
    out = []
    for f, label, *_ in PAGES:
        cur = ' aria-current="page"' if f == current else ""
        href = "./" if f == "index.html" else f
        out.append(f'<a href="{href}"{cur}>{E(label)}</a>')
    return "".join(out)

def contact_bits():
    bits = []
    if C["phone"]:
        tel = "".join(ch for ch in C["phone"] if ch.isdigit())
        bits.append(f'<a href="tel:+1{tel}">{E(C["phone"])}</a>')
    if C["email"]:
        bits.append(f'<a href="mailto:{E(C["email"])}">{E(C["email"])}</a>')
    return bits

def page(file, title, desc, body):
    full_title = f'{title} | {C["name"]}' if title else f'{C["name"]} | Storm damage inspections and claims help'
    canon = f'<link rel="canonical" href="https://{C["domain"]}/{"" if file == "index.html" else file}">' if C["domain"] else ""
    ld = ""
    if file == "index.html":
        org = {"@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "name": C["name"],
               "description": fmt(PAGES[0][3]), "areaServed": C["area"]}
        if C["domain"]: org["url"] = f'https://{C["domain"]}/'
        if C["phone"]: org["telephone"] = C["phone"]
        if C["email"]: org["email"] = C["email"]
        ld = f'<script type="application/ld+json">{json.dumps(org)}</script>'
    contact = contact_bits()
    contact_html = "<li>" + "</li><li>".join(contact) + "</li>" if contact else "<li>Phone and email coming soon</li>"
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(full_title)}</title>
<meta name="description" content="{E(fmt(desc))}">
{canon}
<meta property="og:title" content="{E(full_title)}">
<meta property="og:description" content="{E(fmt(desc))}">
<meta property="og:type" content="website">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css">
{ld}
</head>
<body>
<header class="band" style="padding-block:0">
 <div class="wrap">
  <a class="logo" href="./">{LOGO}{E(C["name"])}</a>
  <nav class="main" aria-label="Main">{nav_links(file)}</nav>
  <a class="btn" href="inspection.html">Free inspection</a>
  <details class="menu"><summary aria-label="Menu"><svg width="22" height="22" viewBox="0 0 22 22" aria-hidden="true"><path d="M3 6h16M3 11h16M3 16h16" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/></svg></summary>
   <nav aria-label="Main">{nav_links(file)}<a class="btn" href="inspection.html">Free inspection</a></nav></details>
 </div>
</header>
<main>
{body}
</main>
<footer class="band" style="padding-block:40px">
 <div class="wrap">
  <div><b>{E(C["name"])}</b><p style="margin-top:6px">A for-profit association of licensed, insured roofing and siding contractors serving {E(C["area"])}.</p></div>
  <div><b>Contact</b><ul style="margin-top:6px">{contact_html}<li><a href="inspection.html">Request an inspection</a></li></ul></div>
  <div><p>We are not a public adjuster, law firm or insurance company, and we don't charge homeowners a fee for negotiating a claim. You open and own your claim with your insurer. We're paid by our member contractors. Repairs are done by independent contractors registered under Pennsylvania's Home Improvement Consumer Protection Act, who carry their own insurance.</p></div>
 </div>
</footer>
<script src="assets/config.js"></script>
<script src="assets/site.js"></script>
</body>
</html>
'''

def ptitle(h, p):
    return f'<section class="band ptitle"><div class="wrap"><h1>{h}</h1><p>{p}</p></div></section>'

STEPS = [
    ("Free inspection", "A trained inspector checks your roof, siding, gutters and soft metals for hail and wind damage, and photographs everything. If there's no damage, we tell you so."),
    ("File your claim", "If there is storm damage, you call your insurance company to open the claim, and we give you the date of loss, photos and storm reports you'll need."),
    ("Adjuster meeting", "We're on the roof when the adjuster inspects, so every damaged area gets seen and recorded."),
    ("Pick your contractor", "Choose a vetted member contractor, or bring a roofer you already trust and we'll vet them."),
    ("Build and close out", "Your contractor does the work. We help with the paperwork for any missed items and the release of any held-back depreciation payment."),
]
CHECKS = [
    ("Registered", "Current Pennsylvania home improvement contractor registration."),
    ("Insured", "General liability and workers’ compensation on file with us."),
    ("Bonded", "Bonding confirmed where the contractor carries it."),
    ("Manufacturer-installed", "Installs to the shingle and siding maker’s specs so your warranty holds."),
    ("Accountable", "Signs a written membership agreement covering quality, timelines and conduct."),
]
FAQS = [
    ("Will filing a claim raise my rates?", "A storm claim is usually treated differently from a claim you caused, but some policies have a claim-free discount you could lose. We’ll point it out, and you should ask your agent before you file."),
    ("What if the inspector finds no damage?", "Then we tell you that, and you don’t file a claim. It costs you nothing."),
    ("Who do I sign a contract with?", "With the contractor who does your work. They order the materials, run the crew, and stand behind the job."),
    ("How do you get paid?", "Our member contractors pay us out of the job. You don’t pay us for the inspection or the claim paperwork."),
    ("What if insurance approves only part of the roof?", "We help your contractor document anything the first estimate missed, such as matching problems or damaged decking, and send it to your insurer for review. You decide how to move forward."),
    ("Who gets the insurance checks?", "Your insurer pays you, often with your mortgage company named on the check. You endorse them to your contractor as the work is done, under your contract with them."),
    ("How long do I have to file?", "It depends on your policy and your state. Many policies require prompt notice and set a deadline for legal action, so book an inspection soon after the storm."),
]

def steps_html():
    return '<ol class="steps">' + "".join(f'<li><b>{i}</b><h3>{E(t)}</h3><p>{E(d)}</p></li>' for i, (t, d) in enumerate(STEPS, 1)) + "</ol>"

def checks_html():
    return '<ul class="checks">' + "".join(f'<li>{CHECK}<span><b>{E(a)}.</b> {E(b)}</span></li>' for a, b in CHECKS) + "</ul>"

def faq_html(items):
    return "".join(f'<details class="q"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in items)

LEDGER = '''<div class="ledger" aria-label="Who pays for what">
 <div><span>Roof and siding inspection</span><span>Free</span></div>
 <div><span>Photos, storm data and claim documents</span><span>Included</span></div>
 <div><span>Adjuster meeting at your home</span><span>Included</span></div>
 <div><span>Claim denied</span><span>You owe nothing</span></div>
 <div><span>Your share of an approved claim</span><span>Your deductible</span></div>
</div>'''

def form_html(pro_default=False):
    home_ck, pro_ck = ("", " checked") if pro_default else (" checked", "")
    return f'''<form class="lead" novalidate>
 <div class="full seg" role="radiogroup" aria-label="I am a">
  <label><input type="radio" name="who" id="who-home" value="homeowner"{home_ck}> I'm a homeowner</label>
  <label><input type="radio" name="who" id="who-pro" value="contractor"{pro_ck}> I'm a contractor</label>
 </div>
 <label>Name<input id="f-name" name="name" autocomplete="name" required></label>
 <label>Phone<input id="f-phone" name="phone" type="tel" autocomplete="tel" required></label>
 <label class="full">Email<input id="f-email" name="email" type="email" autocomplete="email"></label>
 <label class="full home-only">Property address<input id="f-address" name="address" autocomplete="street-address"></label>
 <label class="home-only">What got hit?<select id="f-damage" name="damage"><option>Roof</option><option>Siding</option><option>Roof and siding</option><option>Not sure</option></select></label>
 <label class="home-only">Approximate storm date<input id="f-date" name="storm_date" type="date"></label>
 <label class="full pro-only">Company name<input id="f-company" name="company" autocomplete="organization"></label>
 <label class="pro-only">PA HIC registration number<input id="f-hic" name="hic" inputmode="text"></label>
 <label class="pro-only">Trades<select id="f-trades" name="trades"><option>Roofing</option><option>Siding</option><option>Roofing and siding</option><option>General contractor</option></select></label>
 <label class="full">Anything else<textarea id="f-notes" name="notes" rows="3"></textarea></label>
 <label class="hp" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>
 <button class="btn full" type="submit">Send request</button>
 <p class="status" role="status" aria-live="polite"></p>
</form>'''

BODIES = {}

BODIES["index.html"] = f'''<section class="band hero">
 <div class="wrap">
  <div>
   <h1>Storm hit your roof? We'll handle it from the inspection to the finished job.</h1>
   <p>After hail or high wind, we inspect your roof and siding for free, help you document your insurance claim, meet the adjuster at your home, and match you with a licensed, insured contractor to do the work.</p>
   <div class="cta"><a class="btn" href="inspection.html">Book a free inspection</a><a class="btn ghost" href="how-it-works.html">See how it works</a></div>
  </div>
  {HERO_SVG}
 </div>
</section>
<section class="band">
 <div class="wrap">
  <h2>Five steps, one team</h2>
  <p class="muted">You stay in charge of your claim and your contractor. We make each step simple and make sure nothing gets missed.</p>
  {steps_html()}
 </div>
</section>
<section class="band tint">
 <div class="wrap two center">
  <div><h2>What it costs you</h2><div class="big">Your deductible</div><p>On an approved storm claim, your deductible is your only cost for covered work. If your claim is denied, you owe nothing.</p><a class="btn ghost" href="cost.html" style="color:var(--acc)">Cost details</a></div>
  {LEDGER}
 </div>
</section>
<section class="band">
 <div class="wrap">
  <h2>Find what you need</h2>
  <div class="tiles">
   <a href="contractors.html"><h3>Our contractors</h3><p>How we vet every member, and how to bring a roofer you already trust.</p><span class="go">Meet the network</span></a>
   <a href="for-contractors.html"><h3>For contractors</h3><p>Retail roofer? Let us run the insurance side while you build.</p><span class="go">Partner with us</span></a>
   <a href="faq.html"><h3>Questions</h3><p>Rates, insurance checks, partial approvals and filing deadlines.</p><span class="go">Read the answers</span></a>
  </div>
 </div>
</section>'''

BODIES["how-it-works.html"] = ptitle("How it works", "You stay in charge of your claim and your contractor. Our job is to make each step simple and make sure nothing gets missed.") + f'''
<section class="band"><div class="wrap">{steps_html()}</div></section>
<section class="band tint"><div class="wrap two">
 <div><h2>What we do</h2><ul class="checks">
  <li>{CHECK}<span>Inspect and photograph roof, siding, gutters and soft metals.</span></li>
  <li>{CHECK}<span>Verify the storm date with weather and news reports.</span></li>
  <li>{CHECK}<span>Attend the adjuster's inspection at your home.</span></li>
  <li>{CHECK}<span>Help your contractor document missed items for review.</span></li>
 </ul></div>
 <div><h2>What you do</h2><ul class="checks">
  <li>{CHECK}<span>Open the claim with your insurance company.</span></li>
  <li>{CHECK}<span>Choose your contractor and sign with them.</span></li>
  <li>{CHECK}<span>Pay your deductible and endorse insurance checks to your contractor as work is done.</span></li>
 </ul><p style="margin-top:22px"><a class="btn" href="inspection.html">Book a free inspection</a></p></div>
</div></section>'''

BODIES["cost.html"] = ptitle("What it costs", "Free to inspect. Nothing if your claim is denied. Your deductible on an approved claim.") + f'''
<section class="band"><div class="wrap two center">
 <div><div class="big">Your deductible</div><p>On an approved storm claim, your deductible is your only cost for covered work. The inspection is free, and if your claim is denied, you owe nothing.</p>
 <p class="muted">Upgrades you choose beyond what insurance covers are priced separately by your contractor, in writing, before any work starts.</p>
 <p class="muted">We're paid by our member contractors out of the job, not by you.</p></div>
 {LEDGER}
</div></section>'''

BODIES["contractors.html"] = ptitle("Our contractors", "Every member contractor signs a written agreement with us and is checked before they get a single job.") + f'''
<section class="band"><div class="wrap two">
 <div><h2>How we vet members</h2>{checks_html()}</div>
 <div class="panel"><h3>Already have a roofer?</h3>
  <p>If your cousin, neighbor or longtime contractor wants the job, that's fine. We check their registration, insurance and bonding, they join the association, and we run your claim exactly the same way.</p>
  <p>You never have to choose between the person you trust and getting your claim handled right.</p>
  <a class="btn" href="inspection.html" style="margin-top:6px">Start with an inspection</a></div>
</div></section>'''

BODIES["for-contractors.html"] = ptitle("For contractors: we're your insurance division", "Plenty of great retail roofers and siding contractors turn away storm work because insurance claims eat their time. We take that off your plate.") + f'''
<section class="band darkband"><div class="wrap">
 <div class="cols" style="margin-top:0">
  <div><h3>We bring the jobs</h3><p>Our trained reps canvass storm-hit neighborhoods, do the inspections, and walk homeowners through the claim. We pay our own reps.</p></div>
  <div><h3>We handle the paperwork</h3><p>Photos, storm-date verification, adjuster meetings, and documentation for items the first estimate missed.</p></div>
  <div><h3>You build and get paid</h3><p>The homeowner signs with you, you order materials and run your crews, and the insurance checks come to you. We share in the profit under one written membership agreement.</p></div>
 </div>
 <div class="split">
  <div><h3>How the profit share works</h3><p style="margin:0">Materials and labor come off the top, at a labor rate per square we agree on up front. What's left is split by the percentage in your agreement. Got retail leads with storm damage you can't sell for cash? Send them to us and we'll run the claim, at a split set for referred leads.</p></div>
  <div><div class="bar" aria-label="Example job: materials and labor first, then profit split"><span style="background:#4b5a68;width:50%">Materials + labor</span><span style="background:var(--acc);width:50%">Profit, split</span></div>
  <p class="small" style="margin:10px 0 0;color:#8ea0b0">Illustration only. Labor rates and splits are negotiated with each member.</p></div>
 </div>
</div></section>
<section class="band formband"><div class="wrap">
 <div><h2 style="color:#fff">Apply to join</h2><p>Tell us about your company. We'll call to talk through the agreement, your labor rates and your crew capacity.</p><p class="small">Have your PA home improvement registration number and certificate of insurance handy.</p></div>
 {form_html(pro_default=True)}
</div></section>'''

BODIES["faq.html"] = ptitle("Questions homeowners ask", "Straight answers about storm claims. Ask us anything else when we inspect.") + f'''
<section class="band"><div class="wrap faq">{faq_html(FAQS)}<p style="margin-top:28px"><a class="btn" href="inspection.html">Book a free inspection</a></p></div></section>'''

contact_line = " or ".join(contact_bits())
BODIES["inspection.html"] = f'''<section class="band formband"><div class="wrap">
 <div><h1 style="color:#fff">Book a free inspection</h1>
  <p>Tell us where you are and when the storm hit. We'll call to set up a time, usually within a couple of days of a major storm.</p>
  <p>Contractors: choose "I'm a contractor" and we'll reach out about joining.</p>
  {f'<p>Prefer to talk? Reach us at {contact_line}.</p>' if contact_line else ''}</div>
 {form_html()}
</div></section>'''

def main():
    for f, label, title, desc in PAGES:
        (OUT / f).write_text(page(f, title, desc, BODIES[f]))
    (OUT / "404.html").write_text(page("404.html", "Page not found", "That page doesn't exist.",
        ptitle("Page not found", "That page doesn't exist.") + '<section class="band"><div class="wrap"><a class="btn" href="./">Go to the home page</a></div></section>'))
    (OUT / "assets/favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 30 30"><rect width="30" height="30" rx="6" fill="#3f6f96"/>' + LOGO[LOGO.index('<path'):])
    cfg = OUT / "assets/config.js"
    if not cfg.exists():
        cfg.write_text("// Paste the Google Apps Script web app URL between the quotes.\nwindow.SITE_CONFIG = { FORM_ENDPOINT: '' };\n")
    (OUT / ".nojekyll").write_text("")
    if C["domain"]:
        (OUT / "CNAME").write_text(C["domain"] + "\n")
        urls = "".join(f"<url><loc>https://{C['domain']}/{'' if f == 'index.html' else f}</loc></url>" for f, *_ in PAGES)
        (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
        (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: https://{C['domain']}/sitemap.xml\n")
    print("built", len(PAGES) + 1, "pages")

if __name__ == "__main__":
    main()
