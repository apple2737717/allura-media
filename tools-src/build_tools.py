"""Build the Allura Media tool pages and service section pages.

Generates, inside ../allura-media:
  tools/<slug>.html      one SEO page per tool (own title, meta, canonical, Open Graph, JSON-LD, FAQ)
  tools.html             the tools hub
  services/<page>.html   one page per service section
  sitemap.xml, robots.txt
and refreshes the services and tools lists inside menu.js (between the "services:/tools:" markers).

Edit content in paid_media.py / seo_cro.py / services.py, then run:  python tools-src/build_tools.py
"""
import datetime
import html
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import paid_media  # noqa: E402
import seo_cro  # noqa: E402
import services  # noqa: E402

SITE = "https://www.alluramedia.com"   # change to the live domain before launch
BRAND = "Allura Media"
VERSION = "14"                          # cache-busting tag for shared CSS/JS
SECTIONS = services.SECTIONS
OUT = pathlib.Path(__file__).resolve().parent.parent / "allura-media"
TODAY = datetime.date.today().isoformat()

TOOLS = paid_media.TOOLS + seo_cro.TOOLS
BY_SLUG = {t["slug"]: t for t in TOOLS}
CATEGORIES = ["Paid media", "Measurement", "SEO", "CRO"]
TOOLS.sort(key=lambda t: CATEGORIES.index(t["category"]))

e = html.escape


def glue(title):
    """Headline text that wraps by meaning: "&" stays with the word after it, product names stay whole."""
    keep = {"CTR &amp; CPC": "CTR&nbsp;&amp;&nbsp;CPC", "Google Ads": "Google&nbsp;Ads", "Google SERP": "Google&nbsp;SERP"}
    out = e(title)
    for k, v in keep.items():
        out = out.replace(k, v)
    return out.replace("&amp; ", "&amp;&nbsp;")



def header(prefix, active):
    def link(href, text, extra=""):
        cls = ' class="active"' if text == active else ""
        return f'<a{cls} href="{prefix}{href}"{extra}>{text}</a>'
    return f'''<header class="site">
  <span class="brand-slot" aria-hidden="true"></span>
  <nav aria-label="Main">
    {link("index.html", "Home")}
    {link("case-studies.html", "Case studies")}
    {link("services.html", "Services", ' data-menu="services"')}
    {link("tools.html", "Tools", ' data-menu="tools"')}
    {link("blog.html", "Blog")}
  </nav>
  <a class="cta" href="{prefix}index.html#contact">Let's talk ↗</a>
</header>
<a class="site-logo" href="{prefix}index.html" aria-label="Allura Media home"><img class="on-light" src="{prefix}brand/allura-media-logo.png" alt="Allura Media" width="618" height="150"><img class="on-dark" src="{prefix}brand/allura-media-logo-light.png" alt="" width="618" height="150"></a>'''


def footer(prefix=""):
    return ('<footer class="site-foot">\n  <div class="foot-top">\n    <a class="foot-brand" href="' + prefix + 'index.html" aria-label="Allura Media home"><img src="' + prefix + 'brand/allura-media-logo-light.png" alt="Allura Media" width="618" height="150"></a>\n    <a class="foot-cta" href="' + prefix + 'index.html#contact">Let\'s talk <span aria-hidden="true">↗</span></a>\n  </div>\n  <div class="foot-grid">\n    <div class="foot-about">\n      <p>Agentic marketing &amp; automation, performance marketing, growth marketing, web and analytics, run by one team that works off your numbers.</p>\n    </div>\n    <nav aria-label="Services"><h4>Services</h4><div data-foot-services></div></nav>\n    <nav aria-label="Company"><h4>Company</h4><a href="' + prefix + 'case-studies.html">Case studies</a><a href="' + prefix + 'services.html">All services</a><a href="' + prefix + 'tools.html">Free tools</a><a href="' + prefix + 'blog.html">Blog</a></nav>\n    <div class="foot-contact"><h4>Get in touch</h4><a class="foot-social" href="https://www.linkedin.com/company/allura-global/" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" aria-hidden="true"><path d="M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13zM7.12 20.45H3.56V9h3.56v11.45zM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0z"/></svg><span>LinkedIn</span></a></div>\n  </div>\n  <div class="foot-bar"><span>© <span data-year>2026</span> Allura Media. All rights reserved.</span><a href="https://www.alluraglobal.com/" target="_blank" rel="noopener">An Allura Global company <span class="arr">↗</span></a></div>\n</footer>')


def head(title, meta, canonical, prefix, ld, extra_css=()):
    css_links = "".join(f'<link rel="stylesheet" href="{prefix}{c}?v={VERSION}">\n' for c in extra_css)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<link rel="icon" href="{prefix}favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="{prefix}brand/icon/favicon-32.png">
<link rel="apple-touch-icon" href="{prefix}brand/icon/apple-touch-icon.png">
<meta name="theme-color" content="#171717">
<meta name="description" content="{e(meta)}">
<link rel="canonical" href="{canonical}">
<meta name="robots" content="index, follow">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(meta)}">
<meta property="og:url" content="{canonical}">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(meta)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{prefix}site.css?v={VERSION}">
<link rel="stylesheet" href="{prefix}menu.css?v={VERSION}">
<link rel="stylesheet" href="{prefix}tools/tool.css?v={VERSION}">
{css_links}<script type="application/ld+json">
{json.dumps(ld, indent=2, ensure_ascii=False)}
</script>
</head>
<body>
'''


def scripts(prefix, extra=""):
    return f'''<script src="{prefix}menu.js?v={VERSION}"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/lenis@1.1.13/dist/lenis.min.js"></script>
<script src="{prefix}site.js?v={VERSION}"></script>
{extra}
<script>
gsap.utils.toArray(".tool-content section, .related").forEach(el =>
  gsap.from(el, {{ y: 30, opacity: 0, duration: 1.2, ease: "expo.out", clearProps: "transform,opacity", scrollTrigger: {{ trigger: el, start: "top 92%" }} }}));
gsap.from(".tool-hero > *, .tool-app", {{ y: 30, opacity: 0, duration: 1.3, ease: "expo.out", stagger: .08, clearProps: "transform,opacity" }});
</script>
</body>
</html>
'''


def card(t, prefix):
    return (f'<li class="tool-card" data-cat="{e(t["category"])}"><a href="{prefix}{t["slug"]}.html">'
            f'<small>{e(t["category"])}</small><strong>{e(t["name"])}</strong><span>{e(t["short"])}</span><em>Open tool <span class="arr">→</span></em></a></li>')


def tool_page(t):
    url = f"{SITE}/tools/{t['slug']}.html"
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebApplication", "name": t["name"], "url": url, "description": t["meta"],
                "applicationCategory": "BusinessApplication", "operatingSystem": "Any (runs in a web browser)",
                "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
                "publisher": {"@type": "Organization", "name": BRAND, "url": SITE + "/"},
            },
            {
                "@type": "BreadcrumbList", "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                    {"@type": "ListItem", "position": 2, "name": "Tools", "item": SITE + "/tools.html"},
                    {"@type": "ListItem", "position": 3, "name": t["name"], "item": url},
                ],
            },
            {
                "@type": "FAQPage", "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faqs"]
                ],
            },
        ],
    }
    sections = "\n".join(f'  <section>\n    <h2>{e(h)}</h2>{body}\n  </section>' for h, body in t["sections"])
    faqs = "\n".join(f'    <details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in t["faqs"])
    related = "\n".join(card(BY_SLUG[s], "") for s in t["related"] if s in BY_SLUG)
    return head(t["title"], t["meta"], url, "../", ld) + header("../", "Tools") + f'''
<main>
  <section class="tool-hero">
    <div>
      <p class="cat">{e(t["category"])} tool</p>
      <h1>{glue(t["h1"])}</h1>
    </div>
    <div>
      <p class="lead">{e(t["lead"])}</p>
      <div class="tool-hero-actions">
        <a class="pill-btn" href="#tool">Use the tool <span aria-hidden="true">↓</span></a>
        <ul class="facts"><li>Free</li><li>No sign-up</li><li>Runs in your browser</li></ul>
      </div>
    </div>
  </section>

  <section class="tool-app" id="tool" aria-label="{e(t["name"])}">
    <h2 class="app-title">{e(t["name"])}</h2>
{t["widget"].strip()}
  </section>

  <article class="tool-content tone-light">
{sections}
  <section class="faq">
    <h2>Frequently asked questions</h2>
{faqs}
  </section>
  </article>

  <section class="related">
    <h2>Related tools</h2>
    <ul class="tool-cards">
{related}
    </ul>
  </section>

  <section class="cta-band">
    <h2><span class="mask"><span>Want us to run</span></span><span class="mask"><span>the numbers for you?</span></span></h2>
    <a class="button" href="../index.html#contact">Let's talk ↗</a>
  </section>
</main>

{footer('../')}

<script src="tool-common.js?v={VERSION}"></script>
<script>
{t["script"].strip()}
</script>
''' + scripts("../")


HUB_FAQ = [
    ("Are these marketing tools really free?", "Yes. Every tool is free, needs no sign-up and has no usage limits."),
    ("Is my data safe?", "Everything runs in your browser. Numbers you type and files you upload are never sent to our servers."),
    ("Which tool should I start with?", "If you run ads, start with the ROAS or PPC ROI calculator to check profitability. If you're working on organic search, start with the SERP snippet preview and schema generator. If traffic isn't converting, run the CRO page analyzer."),
    ("Can Allura Media do this work for us?", "Yes. These tools come from the checks our performance, search and web teams run for clients every week. Get in touch and we'll take it from here."),
]


def hub():
    url = f"{SITE}/tools.html"
    title = "Free Marketing Tools & Calculators | Allura Media"
    meta = ("12 free marketing tools: ROAS, PPC ROI, MER and Google Ads budget calculators, a Meta ads audit, "
            "UTM builder, SERP preview, schema generator and CRO analyzer. No sign-up.")
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "CollectionPage", "name": "Free marketing tools", "url": url, "description": meta,
             "publisher": {"@type": "Organization", "name": BRAND, "url": SITE + "/"}},
            {"@type": "ItemList", "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": t["name"], "url": f"{SITE}/tools/{t['slug']}.html"}
                for i, t in enumerate(TOOLS)]},
            {"@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in HUB_FAQ]},
        ],
    }
    cards = "\n".join(card(t, "tools/") for t in TOOLS)
    chips = "".join(f'<button type="button" data-cat="{e(c)}" aria-pressed="false">{e(c)} ({sum(t["category"] == c for t in TOOLS)})</button>' for c in CATEGORIES)
    by_cat = "\n".join(
        f'<h3>{e(c)}</h3><ul>' + "".join(f'<li><a href="tools/{t["slug"]}.html">{e(t["name"])}</a>: {e(t["short"])}</li>' for t in TOOLS if t["category"] == c) + "</ul>"
        for c in CATEGORIES)
    faqs = "\n".join(f'    <details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in HUB_FAQ)
    old = {"budget-planner": "google-ads-budget-calculator", "serp-preview": "serp-snippet-preview"}
    return head(title, meta, url, "", ld) + header("", "Tools") + f'''
<main>
  <section class="page-hero photo" style="--hero-img:url('media/slide-prosales.webp')">
    <p class="page-eyebrow">Allura Media</p>
    <h1><span class="mask"><span>Free marketing&nbsp;tools</span></span></h1>
    <div class="sub">
      <p>{len(TOOLS)} calculators, builders and audits our team uses every day: for paid media, measurement, SEO and conversion. Free, no sign-up, and everything runs in your browser.</p>
    </div>
  </section>

  <div class="hub-filter" role="group" aria-label="Filter by category"><button type="button" data-cat="all" aria-pressed="true">All ({len(TOOLS)})</button>{chips}</div>
  <div class="hub-grid"><ul class="tool-cards" id="hubCards">
{cards}
  </ul></div>

  <article class="tool-content tone-light">
  <section>
    <h2>Why we built these tools</h2>
    <p>Every week our paid media, search and web teams run the same checks for clients: is this campaign profitable, how much budget does this goal need, will this ad or page title fit, is this page set up to convert? We turned those checks into tools so you can answer the same questions yourself in seconds.</p>
    <p>They're built on the same formulas and rules of thumb we use in client work, each one explained on its page so you know exactly how the numbers are calculated.</p>
  </section>
  <section>
    <h2>Find the right tool for the job</h2>
{by_cat}
  </section>
  <section class="faq">
    <h2>Frequently asked questions</h2>
{faqs}
  </section>
  </article>

  <section class="cta-band">
    <h2><span class="mask"><span>Want us to run</span></span><span class="mask"><span>the numbers for you?</span></span></h2>
    <a class="button" href="index.html#contact">Let's talk ↗</a>
  </section>
</main>

{footer('')}
''' + scripts("", extra=f'''<script>
// category filter
const chips = [...document.querySelectorAll(".hub-filter button")];
chips.forEach(b => b.addEventListener("click", () => {{
  chips.forEach(c => c.setAttribute("aria-pressed", String(c === b)));
  document.querySelectorAll("#hubCards .tool-card").forEach(card => card.hidden = b.dataset.cat !== "all" && card.dataset.cat !== b.dataset.cat);
  ScrollTrigger.refresh();
}}));
// old links like tools.html#roas-calculator now live on their own pages
const redirectOld = () => {{
  const old = {json.dumps(old)}, slugs = {json.dumps([t["slug"] for t in TOOLS])};
  const h = location.hash.slice(1), slug = old[h] || h;
  if (slugs.includes(slug)) location.replace("tools/" + slug + ".html");
}};
redirectOld();
addEventListener("hashchange", redirectOld);
</script>''')


HOW_WE_WORK = [
    ("Audit", "We review your accounts, site and data to find what's working, what isn't and where the quickest wins are."),
    ("Plan", "Targets are set from your margins and goals, then turned into a plan with budgets, priorities and timelines."),
    ("Launch", "Our team builds and launches, with every change logged so you always know what moved."),
    ("Report & improve", "Plain-language reporting on a fixed rhythm, and a running list of tests to keep results climbing."),
]


def section_page(s):
    url = f"{SITE}/services/{s['page']}.html"
    others = [o for o in SECTIONS if o is not s]
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "Service", "name": s["title"], "url": url, "description": s["meta"], "serviceType": s["title"],
             "provider": {"@type": "Organization", "name": BRAND, "url": SITE + "/"},
             "hasOfferCatalog": {"@type": "OfferCatalog", "name": s["title"], "itemListElement": [
                 {"@type": "Offer", "itemOffered": {"@type": "Service", "name": i["name"], "description": i["blurb"]}} for i in s["items"]]}},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Services", "item": SITE + "/services.html"},
                {"@type": "ListItem", "position": 3, "name": s["title"], "item": url}]},
            {"@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s["faqs"]]},
        ],
    }
    title = s["title"]
    # one line if it is short; otherwise the "&" starts the second line instead of hanging at the end of the first
    if " & " in title:
        lines = [title] if len(title) <= 16 else [title.split(" & ")[0], "&\u00a0" + title.split(" & ")[1]]
    else:
        lines = title.split(" ", 1)
    h1 = "".join(f'<span class="mask"><span>{e(l)}</span></span>' for l in lines)
    rows = "\n".join(
        f'      <li class="sv-row" id="{i["slug"]}"><span class="n">{s["num"]}.{n:02d}</span><h3>{e(i["name"])}</h3><p>{e(i["blurb"])}</p>'
        f'<a class="go" href="../index.html#contact" aria-label="Ask about {e(i["name"])}">↗</a></li>'
        for n, i in enumerate(s["items"], 1))
    outcomes = "\n".join(f'      <li class="sv-card"><span class="big">{n:02d}</span><p>{e(o)}</p></li>' for n, o in enumerate(s["outcomes"], 1))
    signals = "".join(f'<li><span class="tick" aria-hidden="true">✓</span><span>{e(x)}</span></li>' for x in s["signals"])
    steps = "\n".join(f'      <li class="sv-step"><small>Step {n:02d}</small><h3>{e(h)}</h3><p>{e(b)}</p></li>' for n, (h, b) in enumerate(HOW_WE_WORK, 1))
    faqs = "\n".join(f'      <details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in s["faqs"])
    tools = "\n".join(card(BY_SLUG[t], "../tools/") for t in s["tools"] if t in BY_SLUG)
    other = "\n".join(
        f'      <li><a href="{o["page"]}.html"><small>{o["num"]}</small><strong>{e(o["title"])}</strong><span>{e(o["intro"])}</span><em aria-hidden="true">→</em></a></li>'
        for o in others)
    script = SECTION_SCRIPT
    return head(s["title_tag"], s["meta"], url, "../", ld, extra_css=("services/service.css",)) + header("../", "Services") + f'''
<main>
  <section class="sv-hero photo" style="--hero-img:url('../media/{s["img"]}')">
    <div class="sv-hero-grid">
      <div>
        <a class="page-eyebrow sv-eyebrow" href="../services.html">Services</a>
        <h1 aria-label="{e(title)}">{h1}</h1>
      </div>
      <div class="sv-hero-side">
        <p class="lead">{e(s["lead"])}</p>
        <div class="btn-row"><a class="pill-btn" href="../index.html#contact">Talk to our team ↗</a><a class="sv-ghost" href="#included">See what's included</a></div>
      </div>
    </div>
    <nav class="sv-jump" aria-label="On this page">
      <a href="#included">What's included</a><a href="#outcomes">Outcomes</a><a href="#fit">Who it's for</a><a href="#process">How we work</a><a href="#faq">FAQ</a>
    </nav>
  </section>

  <section class="sv-sec sv-light" id="included">
    <div class="sv-head"><h2 class="sv-h2">What's included</h2><span class="sv-kicker">{len(s["items"])} services</span></div>
    <ol class="sv-rows">
{rows}
    </ol>
  </section>

  <section class="sv-sec" id="outcomes">
    <div class="sv-head"><h2 class="sv-h2">What you can expect</h2><span class="sv-kicker">Outcomes</span></div>
    <ul class="sv-cards">
{outcomes}
    </ul>
  </section>

  <section class="sv-sec sv-light" id="fit">
    <div class="sv-fit">
      <div>
        <h2 class="sv-h2">Who it's for</h2>
        <p class="copy">{e(s["fit"])}</p>
      </div>
      <div>
        <p class="sv-signals-title">You're a good fit if…</p>
        <ul class="sv-signals">{signals}</ul>
      </div>
    </div>
  </section>

  <section class="sv-sec" id="process">
    <div class="sv-head"><h2 class="sv-h2">How we work</h2><span class="sv-kicker">Four steps</span></div>
    <ol class="sv-steps">
{steps}
    </ol>
  </section>

  <section class="sv-sec sv-light tone-light" id="faq">
    <div class="sv-faq">
      <div class="aside">
        <h2 class="sv-h2">FAQ</h2>
        <p>Still have questions? <a href="../index.html#contact">Talk to our team</a>. We usually reply within one business day.</p>
      </div>
      <div class="faq">
{faqs}
      </div>
    </div>
  </section>


  <section class="sv-sec" id="other">
    <div class="sv-head"><h2 class="sv-h2">Other services</h2><a class="sv-kicker" href="../services.html">All services <span class="arr">→</span></a></div>
    <ul class="sv-others">
{other}
    </ul>
  </section>

  <section class="cta-band tone-light">
    <h2><span class="mask"><span>Ready to talk</span></span><span class="mask"><span>{e(" ".join(w if w.isupper() else w.lower() for w in s["short"].split()))}?</span></span></h2>
    <a class="button" href="../index.html#contact">Let's talk ↗</a>
  </section>
</main>

{footer('../')}
''' + scripts("../", extra=script)


SECTION_SCRIPT = """<script>
// hero: title lines rise, then the rest fades up
gsap.from(".sv-hero h1 .mask > span", { yPercent: 110, duration: 1.6, ease: "expo.out", stagger: .08, delay: .1 });
gsap.from(".sv-hero .lead, .sv-hero .btn-row, .sv-jump > *", { y: 20, opacity: 0, duration: 1.2, ease: "expo.out", stagger: .05, delay: .4, clearProps: "transform,opacity" });
// section headings, rows, cards and signals reveal as they enter
gsap.utils.toArray(".sv-head, .sv-fit > div:first-child, .sv-faq .aside").forEach(el =>
  gsap.from(el, { y: 30, opacity: 0, duration: 1.2, ease: "expo.out", clearProps: "transform,opacity", scrollTrigger: { trigger: el, start: "top 88%" } }));
[".sv-row", ".sv-card", ".sv-signals li", ".sv-step", ".sv-others li", ".faq details"].forEach(sel =>
  ScrollTrigger.batch(sel, { start: "top 92%", once: true,
    onEnter: b => gsap.from(b, { y: 26, opacity: 0, duration: 1.1, ease: "expo.out", stagger: .07, clearProps: "transform,opacity" }) }));
// timeline line draws across as the steps scroll through
gsap.fromTo(".sv-steps", { "--line": 0 }, { "--line": 1, ease: "none", scrollTrigger: { trigger: ".sv-steps", start: "top 80%", end: "bottom 60%", scrub: true } });
// highlight a service row linked from the menu or home page (#slug)
addEventListener("load", () => setTimeout(() => {
  const el = location.hash.length > 1 && document.getElementById(location.hash.slice(1));
  if (el && el.classList.contains("sv-row")) el.classList.add("flash");
}, 1200));
</script>"""


def sitemap():
    pages = (["", "case-studies.html", "services.html", "tools.html", "blog.html"]
             + [f"services/{s['page']}.html" for s in SECTIONS]
             + [f"tools/{t['slug']}.html" for t in TOOLS]
             + [f"case-study-{c['slug']}.html" for c in __import__("cases").CASES])
    urls = "\n".join(f"  <url><loc>{SITE}/{p}</loc><lastmod>{TODAY}</lastmod></url>" for p in pages)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n'


def update_menu():
    path = OUT / "menu.js"
    src = path.read_text(encoding="utf-8")
    svc = ",\n".join("    " + json.dumps({k: s[k] for k in ("key", "page", "title", "short", "num", "detail", "intro", "items") if k in s}, ensure_ascii=False)
                     for s in SECTIONS)
    tools = ",\n".join(
        "    " + json.dumps({"slug": t["slug"], "name": t["name"], "category": t["category"], "blurb": t["short"]}, ensure_ascii=False)
        for t in TOOLS)
    for name, data in (("services", svc), ("tools", tools)):
        block = f"// {name}:start (generated by tools-src/build_tools.py)\n  {name}: [\n{data}\n  ]" + ("," if name == "services" else "") + f"\n  // {name}:end"
        src, n = re.subn(rf"// {name}:start.*?// {name}:end", lambda m: block, src, flags=re.S)
        if not n:
            raise SystemExit(f"menu.js is missing the '// {name}:start' / '// {name}:end' markers")
    path.write_text(src, encoding="utf-8")


def main():
    (OUT / "tools").mkdir(exist_ok=True)
    for t in TOOLS:
        # a literal </script> inside inline JS would end the <script> element early
        if "</script" in t["script"].lower():
            raise SystemExit(t["slug"] + r": escape '</script>' as '<\/script>' in its script")
        (OUT / "tools" / f"{t['slug']}.html").write_text(tool_page(t), encoding="utf-8")
        for label, limit, val in (("title", 65, t["title"]), ("meta", 160, t["meta"])):
            if len(val) > limit:
                print(f"  warning: {t['slug']} {label} is {len(val)} chars (> {limit})")
    (OUT / "tools.html").write_text(hub(), encoding="utf-8")
    (OUT / "services").mkdir(exist_ok=True)
    for s in SECTIONS:
        (OUT / "services" / f"{s['page']}.html").write_text(section_page(s), encoding="utf-8")
        for label, limit, val in (("title", 65, s["title_tag"]), ("meta", 160, s["meta"])):
            if len(val) > limit:
                print(f"  warning: services/{s['page']} {label} is {len(val)} chars (> {limit})")
    (OUT / "sitemap.xml").write_text(sitemap(), encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    update_menu()
    print(f"Built {len(TOOLS)} tool pages, {len(SECTIONS)} service pages, tools.html, sitemap.xml, robots.txt and refreshed menu.js")


if __name__ == "__main__":
    main()
