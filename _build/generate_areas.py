#!/usr/bin/env python3
"""Builds the town pages under /areas/ plus /areas/index.html and sitemap.xml.

Run from the repository root:  python3 _build/generate_areas.py
GitHub Pages does not publish folders that start with "_", so this script stays private.
To add a town, add an entry to TOWNS and run the script again.
"""
import html, json, os, datetime

SITE = "https://anchoryourproperty.com"
PHONE_DISPLAY = "(508) 685-5658"
PHONE_TEL = "+15086855658"
TODAY = datetime.date.today().isoformat()

# Each town gets its own wording so the pages aren't copies of each other.
TOWNS = [
    dict(slug="attleboro", name="Attleboro", st="MA", county="Bristol County", kind="city",
         intro="From downtown and South Attleboro to the neighborhoods off Route 123 and Route 152, Attleboro is our home base, and we're usually the closest crew to your driveway.",
         homes="Attleboro has everything from older homes with tight, sloped driveways near downtown to newer subdivisions with long, wide ones. Older asphalt here often has years of freeze-thaw cracking that needs filling before it's sealed.",
         winter="Being based right here means we're on Attleboro routes first when a storm starts, and back out for cleanup passes as it winds down.",
         nearby=["north-attleborough", "seekonk", "rehoboth", "norton", "mansfield", "pawtucket"]),
    dict(slug="north-attleborough", name="North Attleborough", st="MA", county="Bristol County", kind="town",
         intro="From the Route 1 retail corridor to the neighborhoods around Attleborough Falls and the I-95/I-295 interchange, we keep North Attleborough driveways and lots in shape all year.",
         homes="North Attleborough mixes older village homes with newer cul-de-sac neighborhoods. Many driveways here get heavy road-salt exposure from nearby main roads, which dries asphalt out faster.",
         winter="Route 1 businesses need lots open before the first customer arrives, so commercial stops are cleared early and re-checked through long storms.",
         nearby=["attleboro", "plainville", "mansfield", "wrentham", "cumberland"]),
    dict(slug="seekonk", name="Seekonk", st="MA", county="Bristol County", kind="town",
         intro="From the busy Route 6 and Route 114A corridors to quiet neighborhoods near the Rhode Island line, we sealcoat and plow all over Seekonk.",
         homes="Seekonk homes tend to sit on larger lots with longer driveways, so crack filling before sealcoating matters: small cracks spread across a long run of asphalt fast.",
         winter="With big retail lots on Route 6 and long residential driveways, Seekonk storms call for both truck plowing and hand shoveling of walkways and steps.",
         nearby=["rehoboth", "attleboro", "pawtucket"]),
    dict(slug="rehoboth", name="Rehoboth", st="MA", county="Bristol County", kind="town",
         intro="Rehoboth's long rural driveways and back roads off Route 44 and Route 118 are exactly the kind of pavement we like protecting, and plowing.",
         homes="Rehoboth driveways are often long, sometimes with farm or equipment traffic, and they take a beating from sun, water and frost. Sealcoating and crack filling add years before a costly repave.",
         winter="Long rural driveways fill in quickly when snow drifts across open fields, so we plan Rehoboth routes to get back for follow-up passes.",
         nearby=["seekonk", "attleboro", "norton", "taunton"]),
    dict(slug="norton", name="Norton", st="MA", county="Bristol County", kind="town",
         intro="From neighborhoods along Route 123 and Route 140 to the I-495 area, Anchor serves homes and businesses across Norton.",
         homes="Norton has a lot of wooded lots where shade and moisture keep driveways damp, which speeds up cracking. Sealcoating seals that moisture out.",
         winter="Shaded Norton driveways hold ice longer after a storm, so we offer salting and ice-melt treatment along with plowing.",
         nearby=["mansfield", "attleboro", "taunton", "rehoboth"]),
    dict(slug="mansfield", name="Mansfield", st="MA", county="Bristol County", kind="town",
         intro="From downtown Mansfield and the Route 140 and Route 106 area to the I-95 and I-495 area, we handle sealcoating and snow plowing all over town.",
         homes="Mansfield's mix of downtown homes and newer neighborhoods means driveways of every size and age. We match the prep, from simple cleaning to full crack filling, to what yours actually needs.",
         winter="Commercial lots need to be clear before the workday starts, so we schedule Mansfield commercial stops for early-morning clearing.",
         nearby=["norton", "foxborough", "north-attleborough", "attleboro"]),
    dict(slug="plainville", name="Plainville", st="MA", county="Norfolk County", kind="town",
         intro="Along Route 1 and Route 106 and in the neighborhoods off I-495, Plainville homeowners and businesses count on us for summer sealcoating and winter plowing.",
         homes="Plainville has plenty of mid-size suburban driveways that are right at the age where sealcoating pays off most: before small cracks become potholes.",
         winter="Route 1 lots and neighborhood driveways are both on our Plainville routes, with commercial lots salted to keep them safe after plowing.",
         nearby=["north-attleborough", "wrentham", "foxborough"]),
    dict(slug="foxborough", name="Foxborough", st="MA", county="Norfolk County", kind="town",
         intro="From the town common to the Route 1 corridor near Patriot Place, Anchor keeps Foxborough pavement sealed in summer and clear in winter.",
         homes="Foxborough driveways range from historic homes near the common to large newer properties, and many see heavy traffic. Regular sealcoating keeps them looking sharp and holding up.",
         winter="Foxborough storms often bring heavy, wet snow, so we plow early and come back to keep driveways and lots from icing over.",
         nearby=["mansfield", "plainville", "wrentham"]),
    dict(slug="wrentham", name="Wrentham", st="MA", county="Norfolk County", kind="town",
         intro="From Route 1 and Route 1A to the neighborhoods around Lake Pearl and the commercial areas near I-495, we sealcoat and plow throughout Wrentham.",
         homes="Wrentham's larger lots and longer driveways benefit from regular sealcoating, which protects a big investment in asphalt for far less than repaving.",
         winter="Longer Wrentham driveways are plowed by truck, with walkways and steps shoveled by hand on request.",
         nearby=["plainville", "foxborough", "north-attleborough", "cumberland"]),
    dict(slug="taunton", name="Taunton", st="MA", county="Bristol County", kind="city",
         intro="From the Taunton Green area to commercial lots along Route 44 and Route 140 and the Route 24 corridor, Anchor serves homes and businesses across the city.",
         homes="Taunton has a lot of older city driveways alongside newer neighborhoods. Older asphalt often needs crack filling and patching before it's ready for sealer, and we handle both.",
         winter="Taunton commercial lots need lanes and spaces cleared fast, and we offer seasonal plans or per-storm service.",
         nearby=["norton", "rehoboth"]),
    dict(slug="pawtucket", name="Pawtucket", st="RI", county="Providence County", kind="city",
         intro="Just over the line from Attleboro, we sealcoat and plow Pawtucket driveways and commercial lots near I-95.",
         homes="Pawtucket has many tightly packed city driveways and shared lots. Clean edges and careful sealing matter when space is tight.",
         winter="City driveways leave little room to pile snow, so in Pawtucket we plow carefully and shovel walkways and steps by hand.",
         nearby=["cumberland", "seekonk", "attleboro"]),
    dict(slug="cumberland", name="Cumberland", st="RI", county="Providence County", kind="town",
         intro="From the Route 114 and Route 120 neighborhoods to the Diamond Hill area's hillside driveways, Anchor serves homes and businesses across Cumberland.",
         homes="Hillside driveways in Cumberland shed a lot of water, which washes out edges and opens cracks. Crack filling plus sealcoating keeps that water out of the base.",
         winter="Sloped Cumberland driveways get slick fast, so plowing is paired with salting or ice melt where you need traction.",
         nearby=["pawtucket", "north-attleborough", "wrentham", "attleboro"]),
]
BY_SLUG = {t["slug"]: t for t in TOWNS}

def esc(s): return html.escape(s, quote=True)
def place(t): return f'{t["name"]}, {t["st"]}'

LOGO_SVG = '<svg viewBox="0 0 64 64" aria-hidden="true"><g fill="none" stroke="#f5b301" stroke-width="5" stroke-linecap="round"><circle cx="32" cy="12" r="5"/><path d="M32 17v35M20 27h24M12 37c2 10 10 16 20 16s18-6 20-16"/><path d="M8 40l4-4 4 4M48 40l4-4 4 4"/></g></svg>'

def head(title, desc, url, extra_schema):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<!-- Google Analytics (G-Z7694HGKLV) + Google Tag Manager (GTM-MG8ZN7DN) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-Z7694HGKLV"></script>
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-MG8ZN7DN"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-Z7694HGKLV');
</script>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow">
<meta name="theme-color" content="#17191c">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="Anchor Sealcoating">
<meta property="og:image" content="{SITE}/images/anchor-sealcoating-attleboro-ma.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="512x512" href="/images/anchor-sealcoating-logo.png">
<link rel="apple-touch-icon" href="/images/anchor-sealcoating-logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;700&family=Inter:wght@400;500;600&display=swap">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;700&family=Inter:wght@400;500;600&display=swap" media="print" onload="this.media='all'">
<noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;700&family=Inter:wght@400;500;600&display=swap"></noscript>
<link rel="stylesheet" href="/css/site.css">
{extra_schema}
</head>
<body>
<header>
  <nav class="wrap nav" aria-label="Main">
    <a href="/" class="brand" aria-label="Anchor Sealcoating home">
      {LOGO_SVG}
      <span class="brand-name">Anchor<small>Sealcoating</small><em class="brand-town">Attleboro, MA</em></span>
    </a>
    <button class="menu-toggle" aria-label="Open menu" aria-expanded="false">☰</button>
    <ul id="menu">
      <li><a href="/sealcoating/">Asphalt</a></li>
      <li><a href="/snow-removal/">Snow Removal</a></li>
      <li><a href="/areas/">Areas</a></li>
      <li><a href="/#faq">FAQ</a></li>
      <li><a href="tel:{PHONE_TEL}" class="btn btn-primary">☎ {PHONE_DISPLAY}</a></li>
    </ul>
  </nav>
</header>
'''

def footer():
    links = " · ".join(f'<a href="/areas/{t["slug"]}/">{esc(t["name"])}</a>' for t in TOWNS)
    return f'''
<a href="tel:{PHONE_TEL}" class="call-bar" aria-label="Call Anchor Sealcoating">☎ Call Now: {PHONE_DISPLAY}</a>

<footer>
  <div class="wrap">
    <span>© <span id="year"></span> Anchor Sealcoating · Attleboro, MA · <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></span>
    <span><b class="trust-foot">✓ Fully Insured &amp; Licensed</b> · Sealcoating · Crack Filling · Patching · Line Striping · 24/7 Snow Removal</span>
    <nav class="footer-towns" aria-label="Towns we serve">{links}</nav>
  </div>
</footer>

<script>
  document.getElementById("year").textContent = new Date().getFullYear();
  const toggle = document.querySelector(".menu-toggle");
  const menu = document.getElementById("menu");
  toggle.addEventListener("click", () => {{
    const open = menu.classList.toggle("open");
    toggle.setAttribute("aria-expanded", open);
  }});
  menu.querySelectorAll("a").forEach(a => a.addEventListener("click", () => menu.classList.remove("open")));
  // Count taps on the phone number (shows up in Google Tag Manager / Analytics as "phone_call_click")
  document.addEventListener("click", e => {{
    const a = e.target.closest('a[href^="tel:"]');
    if (!a) return;
    const data = {{ link_url: a.getAttribute("href"), link_text: a.textContent.trim().slice(0, 60), page_path: location.pathname }};
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push(Object.assign({{ event: "phone_call_click" }}, data));
    if (typeof gtag === "function") gtag("event", "phone_call_click", data);
  }});
</script>
</body>
</html>
'''

def faqs(t):
    n, p = t["name"], place(t)
    return [
        (f"Do you plow driveways in {n}?",
         f"Yes. Anchor Sealcoating handles snow removal for residential driveways and commercial lots in {p}, 24/7 during storms, including plowing, salting and ice control. Choose a seasonal snow management plan so you're cleared automatically every storm, or call {PHONE_DISPLAY} for one-time service."),
        (f"How much does driveway sealcoating cost in {n}?",
         f"It depends on the size and condition of your driveway or lot and how much crack filling or patching it needs. Call {PHONE_DISPLAY} for a free, no-obligation estimate in {n}."),
        (f"When is the best time to sealcoat in {n}?",
         "Sealer needs warm, dry weather to cure, so we sealcoat from late spring through early fall. Most driveways do best with a fresh coat every 2 to 3 years."),
        (f"Are you insured and licensed to work in {n}?",
         f"Yes. Anchor Sealcoating is fully insured and licensed for sealcoating, asphalt work and snow plowing in {p}. Ask for proof of insurance when you call."),
        (f"Do you work on commercial parking lots in {n}?",
         f"Yes. We sealcoat, crack-fill, patch and stripe commercial lots in {n}, and plow and salt them in winter."),
    ]

def town_page(t):
    n, p = t["name"], place(t)
    url = f"{SITE}/areas/{t['slug']}/"
    title = f"Sealcoating & Snow Removal {p} | Anchor"
    desc = f"Sealcoating, crack filling and line striping, plus 24/7 snow removal, salting and ice control in {p}. Free estimates: {PHONE_DISPLAY}."
    fq = faqs(t)
    schema = [
        {"@context": "https://schema.org", "@type": "Service",
         "name": f"Sealcoating and Snow Plowing in {p}",
         "serviceType": ["Asphalt Sealcoating", "Crack Filling", "Line Striping", "Snow Plowing", "Snow Removal", "Snow Management", "Salting", "Ice Control"],
         "provider": {"@type": "HomeAndConstructionBusiness", "@id": f"{SITE}/#business", "name": "Anchor Sealcoating", "telephone": "+1-508-685-5658", "url": f"{SITE}/"},
         "areaServed": {"@type": "City", "name": p, "containedInPlace": {"@type": "AdministrativeArea", "name": f"{t['county']}, {t['st']}"}},
         "url": url},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Areas", "item": f"{SITE}/areas/"},
            {"@type": "ListItem", "position": 3, "name": p, "item": url}]},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in fq]},
    ]
    schema_html = "\n".join(f'<script type="application/ld+json">\n{json.dumps(s, indent=1)}\n</script>' for s in schema)
    nearby = "".join(f'<li><a href="/areas/{s}/">{esc(place(BY_SLUG[s]))}</a></li>' for s in t["nearby"])
    faq_html = "\n".join(f'        <details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in fq)
    return head(title, desc, url, schema_html) + f'''
<main id="top">
  <section class="hero page-hero">
    <div class="wrap">
      <div>
        <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › <a href="/areas/">Areas</a> › <span>{esc(p)}</span></nav>
        <span class="eyebrow">{esc(t["county"])} · Homes &amp; Businesses</span>
        <h1>Sealcoating &amp; Snow Plowing <span>in {esc(p)}</span></h1>
        <p class="lead">{esc(t["intro"])}</p>
        <div class="hero-ctas">
          <a href="tel:{PHONE_TEL}" class="btn btn-primary">☎ Call for a Free Estimate</a>
          <a href="#sealcoating" class="btn btn-ghost">Sealcoating</a>
          <a href="#snow-plowing" class="btn btn-ghost">Snow Plowing</a>
        </div>
        <div class="hero-badges">
          <div><b>✓</b> Fully Insured &amp; Licensed</div>
          <div><b>✓</b> 24/7 Storm Response</div>
          <div><b>✓</b> Free Estimates</div>
        </div>
      </div>
    </div>
  </section>

  <section id="sealcoating">
    <div class="wrap two-col">
      <div>
        <span class="eyebrow">Spring – Fall</span>
        <h2>Driveway &amp; Parking Lot Sealcoating in {esc(n)}</h2>
        <p class="body-text">{esc(t["homes"])}</p>
        <p class="body-text">Every job starts with cleaning and edging, then oil-spot treatment and hot-pour crack filling where it's needed, then sealer applied in even coats for full coverage.</p>
      </div>
      <div class="town-card">
        <h3>Sealcoating services in {esc(n)}</h3>
        <ul class="check-list">
          <li><b>Driveway sealcoating</b>: a deep black finish that blocks sun, water, salt and oil</li>
          <li><b>Crack filling</b>: keeps water out of the base so cracks don't spread</li>
          <li><b>Patching &amp; repair</b>: potholes and broken sections fixed before sealing</li>
          <li><b>Line striping</b>: parking stalls, handicap spaces and arrows for commercial lots</li>
        </ul>
      </div>
    </div>
  </section>

  <section id="snow-plowing" class="snow">
    <div class="wrap two-col">
      <div>
        <span class="badge-247">24/7 Storm Response</span>
        <h2>24/7 Snow Removal &amp; Ice Control in {esc(n)}</h2>
        <p class="body-text light">{esc(t["winter"])}</p>
        <p class="body-text light">We plow commercial parking lots and residential driveways, on seasonal plans or one-time calls.</p>
      </div>
      <div class="snow-grid one">
        <article class="snow-card"><div class="body">
          <h3>Residential</h3>
          <ul>
            <li>Driveway plowing, day or night</li>
            <li>Walkway, step and stair shoveling</li>
            <li>Salting, ice melt and end-of-driveway cleanup</li>
            <li>Seasonal plans or one-time storms</li>
          </ul>
        </div></article>
        <article class="snow-card"><div class="body">
          <h3>Commercial</h3>
          <ul>
            <li>Parking lot plowing before you open</li>
            <li>Salting, sanding and ice control</li>
            <li>Sidewalk and entrance clearing</li>
            <li>Seasonal snow management contracts or per-push pricing</li>
          </ul>
        </div></article>
      </div>
    </div>
  </section>

  <section>
    <div class="wrap two-col">
      <div>
        <span class="eyebrow">FAQ</span>
        <h2>{esc(n)} Sealcoating &amp; Plowing Questions</h2>
{faq_html}
      </div>
      <div>
        <span class="eyebrow">Nearby</span>
        <h2>We also serve</h2>
        <ul class="areas town-links">{nearby}</ul>
        <p class="body-text" style="margin-top:1.2rem"><a href="/areas/">See every town we serve →</a></p>
      </div>
    </div>
  </section>

  <section id="contact" class="quote single">
    <div class="wrap">
      <div>
        <span class="eyebrow">Free Estimate</span>
        <h2>Call for a free estimate in {esc(n)}</h2>
        <p style="opacity:.85;font-size:1.1rem">One quick call gets you a straight answer and a price for sealcoating or snow plowing at your {esc(n)} property.</p>
        <a href="tel:{PHONE_TEL}" class="call-big" aria-label="Call Anchor Sealcoating at 508-685-5658">
          <span class="ic">☎</span>
          <span><small>Tap to call</small>{PHONE_DISPLAY}</span>
        </a>
        <p class="trust-line">✓ Fully insured &amp; licensed &nbsp;·&nbsp; ✓ Free estimates</p>
      </div>
    </div>
  </section>
</main>
''' + footer()

def areas_index():
    url = f"{SITE}/areas/"
    title = "Areas We Serve | Sealcoating & Snow Plowing | Anchor"
    desc = "Anchor Sealcoating serves Attleboro, North Attleborough, Seekonk, Rehoboth, Norton, Mansfield, Plainville, Foxborough, Wrentham, Taunton, Pawtucket and Cumberland."
    groups = {}
    for t in TOWNS: groups.setdefault(f'{t["county"]}, {t["st"]}', []).append(t)
    cards = ""
    for g, ts in groups.items():
        items = "".join(f'''
          <a class="area-card" href="/areas/{t["slug"]}/"><b>{esc(place(t))}</b><span>Sealcoating &amp; snow plowing</span></a>''' for t in ts)
        cards += f'''
      <h2 class="group-title">{esc(g)}</h2>
      <div class="area-grid">{items}
      </div>'''
    schema = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
        {"@type": "ListItem", "position": 2, "name": "Areas", "item": url}]}
    return head(title, desc, url, f'<script type="application/ld+json">\n{json.dumps(schema, indent=1)}\n</script>') + f'''
<main id="top">
  <section class="hero page-hero">
    <div class="wrap">
      <div>
        <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › <span>Areas</span></nav>
        <span class="eyebrow">Massachusetts &amp; Rhode Island</span>
        <h1>Towns We Serve <span>Across New England</span></h1>
        <p class="lead">Sealcoating from spring through fall and 24/7 snow plowing all winter, for homes and businesses in these towns and the communities between them. Don't see yours? Call. We probably cover it.</p>
        <div class="hero-ctas"><a href="tel:{PHONE_TEL}" class="btn btn-primary">☎ Call {PHONE_DISPLAY}</a></div>
        <div class="hero-badges"><div><b>✓</b> Fully Insured &amp; Licensed</div><div><b>✓</b> 24/7 Storm Response</div><div><b>✓</b> Free Estimates</div></div>
      </div>
    </div>
  </section>
  <section>
    <div class="wrap">{cards}
    </div>
  </section>
</main>
''' + footer()


# ---------- Service pages (/snow-removal/ and /sealcoating/) ----------
def town_link_list():
    return "".join(f'<li><a href="/areas/{t["slug"]}/">{esc(place(t))}</a></li>' for t in TOWNS)

def faq_block(items):
    html_items = "\n".join(f'        <details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in items)
    schema = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}
    return html_items, schema

def service_schema(name, types, url, crumb):
    return [
        {"@context": "https://schema.org", "@type": "Service", "name": name, "serviceType": types,
         "provider": {"@type": "HomeAndConstructionBusiness", "@id": f"{SITE}/#business", "name": "Anchor Sealcoating", "telephone": "+1-508-685-5658", "url": f"{SITE}/"},
         "areaServed": [{"@type": "City", "name": place(t)} for t in TOWNS], "url": url},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": crumb, "item": url}]},
    ]

def schema_tags(items):
    return "\n".join(f'<script type="application/ld+json">\n{json.dumps(x, indent=1)}\n</script>' for x in items)

def tiles(items):
    return "".join(f'\n        <article class="service"><h3>{esc(h)}</h3><p>{esc(b)}</p></article>' for h, b in items)

def steps(items):
    return "".join(f'<div class="step"><h3>{esc(h)}</h3><p>{esc(b)}</p></div>' for h, b in items)

def call_section(heading, text):
    return (
        '\n  <section id="contact" class="quote single">\n    <div class="wrap">\n      <div>\n'
        '        <span class="eyebrow">Free Estimate</span>\n'
        f'        <h2>{esc(heading)}</h2>\n'
        f'        <p style="opacity:.85;font-size:1.1rem">{esc(text)}</p>\n'
        f'        <a href="tel:{PHONE_TEL}" class="call-big" aria-label="Call Anchor Sealcoating at 508-685-5658">\n'
        '          <span class="ic">☎</span>\n'
        f'          <span><small>Tap to call</small>{PHONE_DISPLAY}</span>\n'
        '        </a>\n'
        '        <p class="trust-line">✓ Fully insured &amp; licensed &nbsp;·&nbsp; ✓ Free estimates</p>\n'
        '      </div>\n    </div>\n  </section>')

def page_hero(crumb, eyebrow, h1a, h1b, lead, buttons):
    btns = "".join(f'\n          <a href="{h}" class="btn btn-ghost">{esc(l)}</a>' for l, h in buttons)
    return (
        '\n  <section class="hero page-hero">\n    <div class="wrap">\n      <div>\n'
        f'        <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › <span>{esc(crumb)}</span></nav>\n'
        f'        <span class="eyebrow">{esc(eyebrow)}</span>\n'
        f'        <h1>{esc(h1a)} <span>{esc(h1b)}</span></h1>\n'
        f'        <p class="lead">{esc(lead)}</p>\n'
        '        <div class="hero-ctas">\n'
        f'          <a href="tel:{PHONE_TEL}" class="btn btn-primary">☎ Call {PHONE_DISPLAY}</a>{btns}\n'
        '        </div>\n'
        '        <div class="hero-badges">\n'
        '          <div><b>✓</b> Fully Insured &amp; Licensed</div>\n'
        '          <div><b>✓</b> 24/7 Storm Response</div>\n'
        '          <div><b>✓</b> Free Estimates</div>\n'
        '        </div>\n'
        '      </div>\n    </div>\n  </section>')

def towns_section(title):
    return (
        '\n  <section>\n    <div class="wrap">\n'
        '      <span class="eyebrow">Service Area</span>\n'
        f'      <h2>{esc(title)}</h2>\n'
        f'      <ul class="areas town-links">{town_link_list()}</ul>\n'
        f'      <p class="body-text" style="margin-top:1.2rem">Don\'t see your town? Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>. We probably cover it.</p>\n'
        '    </div>\n  </section>')

def snow_page():
    url = f"{SITE}/snow-removal/"
    title = "Snow Removal, Salting & Ice Control | Anchor Sealcoating"
    desc = f"24/7 snow plowing, shoveling, salting and ice control for homes and businesses in Attleboro and surrounding towns. Seasonal plans or one-time storms: {PHONE_DISPLAY}."
    faq_items = [
        ("When should I sign up for seasonal snow plowing?",
         "Late summer through early fall is the best time, before the first storm. Seasonal routes are planned ahead and fill up, so signing up early secures your spot and gives us time to walk your property."),
        ("When do you come out during a storm?",
         "When you sign up we agree on how much snow should be on the ground before we start, and whether you want salting or ice control afterward. Then we watch the forecast and come out on that plan, day or night."),
        ("What's included in snow management?",
         "Snow management covers the whole storm: plowing as the snow falls, cleanup passes when it ends, salting and sanding, and ice control afterward so driveways, lots and walkways stay safe."),
        ("Do you offer one-time snow removal?",
         f"Yes. If you're not on a seasonal plan, call {PHONE_DISPLAY} during or after a storm and we'll fit you in as soon as our route allows."),
        ("Do you plow both homes and businesses?",
         "Yes. We plow residential driveways and commercial parking lots, with walkway shoveling, salting and ice control available for both."),
    ]
    faq_html, faq_schema = faq_block(faq_items)
    schema = schema_tags(service_schema("Snow Removal & Ice Management",
        ["Snow Plowing", "Snow Removal", "Snow Management", "Salting", "Ice Control", "Shoveling"], url, "Snow Removal") + [faq_schema])
    services = tiles([
        ("Snow Plowing", "Driveways and parking lots plowed as the snow falls, with cleanup passes once the storm ends."),
        ("Shoveling & Snow Blowing", "Walkways, front steps, stairs and entrances cleared by hand or snow blower."),
        ("Salting & Sanding", "Salt and sand spread on driveways, lots and walkways for traction after plowing."),
        ("Ice Control", "Follow-up treatment when temperatures drop and melted snow refreezes overnight."),
    ])
    how = steps([
        ("Before the Season", "Call to sign up. We walk your property, note curbs, islands and drainage, and agree on when service starts."),
        ("Watching the Forecast", "We track every storm ahead of time so trucks and crews are ready before the snow starts."),
        ("During the Storm", "We plow on your plan, day or night, and come back during long storms to keep up."),
        ("After the Storm", "Cleanup passes, salting and ice control so everything stays safe as it melts and refreezes."),
    ])
    body = page_hero("Snow Removal", "Snow & Ice Management · Homes & Businesses", "Snow Removal &", "Ice Control",
        "24/7 plowing, shoveling, salting and ice control across Attleboro and the surrounding towns. Sign up for the season and you're covered every storm, or call when you need us.",
        [("How it works", "#how-it-works"), ("Plans", "#plans")])
    body += f"""

  <section id="services">
    <div class="wrap">
      <div class="section-head">
        <span class="eyebrow">What We Do</span>
        <h2>Snow &amp; Ice Services</h2>
        <p>Everything it takes to keep your driveway, lot and walkways open and safe, from the first flake to the last patch of ice.</p>
      </div>
      <div class="services-grid">{services}
      </div>
    </div>
  </section>

  <section id="how-it-works" style="padding-top:0">
    <div class="wrap">
      <div class="section-head">
        <span class="eyebrow">How It Works</span>
        <h2>How Our Storm Service Works</h2>
        <p>A plan made before the season means no phone calls at 3 AM. You just wake up to a cleared driveway or lot.</p>
      </div>
      <div class="steps">{how}</div>
    </div>
  </section>

  <section id="plans" class="snow">
    <div class="wrap">
      <div class="section-head">
        <span class="badge-247">24/7 Storm Response</span>
        <h2>Seasonal Plans or One-Time Storms</h2>
        <p>Choose what fits. Seasonal customers are on our route automatically; one-time customers can call any time.</p>
      </div>
      <div class="snow-grid">
        <article class="snow-card"><div class="body">
          <h3>Seasonal Snow Management</h3>
          <p class="sub">Best for most homes and businesses</p>
          <ul>
            <li>Cleared automatically every storm all winter</li>
            <li>A plan made for your property before the first storm</li>
            <li>Salting and ice control included or added on</li>
            <li>Sign up late summer to early fall to secure a spot</li>
          </ul>
        </div></article>
        <article class="snow-card"><div class="body">
          <h3>One-Time Storm Service</h3>
          <p class="sub">When you only need us once</p>
          <ul>
            <li>Call or text during or after any storm</li>
            <li>Driveway or lot plowing, shoveling and salting</li>
            <li>Scheduled as soon as our route allows</li>
            <li>No season-long commitment</li>
          </ul>
        </div></article>
      </div>
      <div class="snow-cta">
        <a href="tel:{PHONE_TEL}" class="btn btn-primary">Call 24/7: {PHONE_DISPLAY}</a>
        <p>Spots on our seasonal route fill up before winter, so book early.</p>
      </div>
    </div>
  </section>

  <section>
    <div class="wrap two-col">
      <div>
        <span class="eyebrow">FAQ</span>
        <h2>Snow Removal Questions</h2>
{faq_html}
      </div>
      <div class="town-card">
        <h3>Also from Anchor: asphalt care</h3>
        <ul class="check-list">
          <li><b>Sealcoating</b> in spring through fall protects the pavement we plow all winter.</li>
          <li><b>Crack filling</b> stops winter freeze-thaw damage from spreading.</li>
          <li><b>Line striping</b> for commercial lots once the snow is gone.</li>
        </ul>
        <p class="body-text" style="margin-top:1rem"><a href="/sealcoating/">See asphalt services →</a></p>
      </div>
    </div>
  </section>
"""
    body += towns_section("Snow Removal Across Our Service Area")
    body += call_section("Reserve your spot for this winter", "One quick call gets you a price for seasonal snow management or a one-time storm visit.")
    return head(title, desc, url, schema) + '\n<main id="top">' + body + "\n</main>\n" + footer()

def asphalt_page():
    url = f"{SITE}/sealcoating/"
    title = "Sealcoating, Crack Filling & Line Striping | Anchor"
    desc = f"Driveway and parking lot sealcoating, hot-pour crack filling, patching and line striping in Attleboro and surrounding towns. Free estimates: {PHONE_DISPLAY}."
    faq_items = [
        ("How often should I sealcoat my driveway?",
         "With Massachusetts freeze-thaw cycles, most driveways do best with a fresh coat every 2 to 3 years. Busy commercial lots may need it more often."),
        ("When is sealcoating season?",
         "Sealer needs warm, dry weather to cure, so we sealcoat from late spring through early fall. Booking early gets you the best dates."),
        ("How long before I can drive on it?",
         "You can usually walk on it after a few hours and drive on it after 24 to 48 hours, depending on the weather."),
        ("Do you fill cracks before sealcoating?",
         "Yes. Cracks are cleaned and filled first so water can't get under the sealer and into the base. Sealing over open cracks just hides them for a season."),
        ("How much does sealcoating cost?",
         f"It depends on the size and condition of your driveway or lot and how much crack filling or patching it needs. Call {PHONE_DISPLAY} for a free, no-obligation estimate."),
    ]
    faq_html, faq_schema = faq_block(faq_items)
    schema = schema_tags(service_schema("Asphalt Sealcoating & Repair",
        ["Asphalt Sealcoating", "Crack Filling", "Asphalt Patching", "Line Striping"], url, "Sealcoating") + [faq_schema])
    services = tiles([
        ("Sealcoating", "A commercial-grade sealer applied in even coats that blocks sun, water, salt and oil and restores a deep black finish."),
        ("Crack Filling", "Hot-pour rubberized filler keeps water out of the base so small cracks don't spread into potholes."),
        ("Patching & Repair", "Potholes and broken sections cut out and patched so the surface is safe and smooth again."),
        ("Line Striping", "Crisp parking stalls, handicap spaces, arrows and curb markings for commercial lots."),
    ])
    how = steps([
        ("Free Estimate", "We look at your pavement, measure it and give you a clear price with no pressure."),
        ("Clean & Prep", "We clean and edge the surface and treat oil and gas stains so the sealer bonds."),
        ("Fill & Repair", "Cracks are filled and damaged spots patched before any sealer goes down."),
        ("Seal & Cure", "Sealer goes on in even coats. Stay off it for about 24 to 48 hours while it cures."),
    ])
    body = page_hero("Sealcoating", "Asphalt Care · Homes & Businesses", "Sealcoating, Crack Filling &", "Line Striping",
        "Protect your driveway or parking lot from sun, water, salt and freeze-thaw damage, and make it look new again, for a fraction of what repaving costs.",
        [("Our process", "#process"), ("Before & after", "#before-after")])
    body += f"""

  <section id="services">
    <div class="wrap">
      <div class="section-head">
        <span class="eyebrow">What We Do</span>
        <h2>Asphalt Services</h2>
        <p>Every service it takes to keep asphalt sealed, smooth and looking sharp, for driveways and commercial lots.</p>
      </div>
      <div class="services-grid">{services}
      </div>
    </div>
  </section>

  <section id="before-after" class="compare" aria-label="Before and after sealcoating photos">
    <div class="wrap">
      <div class="pane before"><img src="/images/cracked-asphalt-before-sealcoating.webp" alt="Cracked, faded asphalt pavement before sealcoating" width="820" height="548" loading="lazy" decoding="async"><h3>Before Sealcoating</h3><p>Faded, gray and cracking: open to water and stains.</p></div>
      <div class="pane after"><img src="/images/sealcoated-driveway-after.webp" alt="Freshly sealcoated black asphalt driveway" width="1000" height="691" loading="lazy" decoding="async"><h3>After Sealcoating</h3><p>Deep black and sealed tight against water, salt and sun.</p></div>
    </div>
  </section>

  <section id="process">
    <div class="wrap">
      <div class="section-head">
        <span class="eyebrow">Our Process</span>
        <h2>How We Sealcoat Your Driveway or Lot</h2>
        <p>Good sealcoating is mostly prep. We do it right so the sealer bonds and lasts.</p>
      </div>
      <div class="steps">{how}</div>
    </div>
  </section>

  <section style="padding-top:0">
    <div class="wrap two-col">
      <div>
        <span class="eyebrow">FAQ</span>
        <h2>Sealcoating Questions</h2>
{faq_html}
      </div>
      <div class="town-card">
        <h3>Why sealcoat?</h3>
        <ul class="check-list">
          <li><b>Blocks UV rays</b> that fade and dry out asphalt</li>
          <li><b>Seals out water</b> before it turns into cracks and potholes</li>
          <li><b>Resists</b> gas, oil and road salt</li>
          <li><b>Restores</b> a rich, like-new black finish</li>
          <li><b>Costs far less</b> than repaving down the road</li>
        </ul>
        <p class="body-text" style="margin-top:1rem">In winter, we keep that pavement clear too. <a href="/snow-removal/">See snow removal →</a></p>
      </div>
    </div>
  </section>
"""
    body += towns_section("Sealcoating Across Our Service Area")
    body += call_section("Call for a free sealcoating estimate", "One quick call gets you a straight answer and a price for your driveway or parking lot.")
    return head(title, desc, url, schema) + '\n<main id="top">' + body + "\n</main>\n" + footer()

def sitemap():
    urls = [(f"{SITE}/", "1.0", True), (f"{SITE}/sealcoating/", "0.9", False), (f"{SITE}/snow-removal/", "0.9", False), (f"{SITE}/areas/", "0.8", False)] + [(f"{SITE}/areas/{t['slug']}/", "0.7", False) for t in TOWNS]
    imgs = ["sealcoated-driveway-after.webp", "cracked-asphalt-before-sealcoating.webp", "commercial-snow-plowing-attleboro-ma.webp",
            "residential-driveway-snow-plowing-attleboro-ma.webp", "anchor-sealcoating-attleboro-ma.jpg"]
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
    for loc, pri, home in urls:
        out.append(f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>{TODAY}</lastmod>\n    <priority>{pri}</priority>")
        if home:
            out += [f"    <image:image><image:loc>{SITE}/images/{i}</image:loc></image:image>" for i in imgs]
        out.append("  </url>")
    out.append("</urlset>\n")
    return "\n".join(out)

if __name__ == "__main__":
    os.makedirs("areas", exist_ok=True)
    for t in TOWNS:
        os.makedirs(f"areas/{t['slug']}", exist_ok=True)
        open(f"areas/{t['slug']}/index.html", "w").write(town_page(t))
    open("areas/index.html", "w").write(areas_index())
    for folder, fn in [("snow-removal", snow_page), ("sealcoating", asphalt_page)]:
        os.makedirs(folder, exist_ok=True)
        open(f"{folder}/index.html", "w").write(fn())
    open("sitemap.xml", "w").write(sitemap())
    print(f"Built {len(TOWNS)} town pages, areas/index.html and sitemap.xml")
