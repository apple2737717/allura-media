"""Build the case study detail pages (allura-media/case-study-<slug>.html) and refresh the card data on
allura-media/case-studies.html, both from tools-src/cases.py.

    python tools-src/build_cases.py

The page frame (fonts, navbar, logo, footer, scripts) is taken from allura-media/services.html so every page matches.
"""
import html, json, pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from build_tools import VERSION  # one cache tag for every page
from cases import CASES

ROOT = pathlib.Path(__file__).resolve().parent.parent / "allura-media"
e = html.escape


def frame():
    src = (ROOT / "services.html").read_text(encoding="utf-8")
    head_links = src[src.index('<link rel="preconnect"'):src.index("<style>")]
    header = src[src.index('<header class="site">'):src.index("<main>")]
    header = header.replace('<a class="active" href="services.html" data-menu="services">Services</a>',
                            '<a href="services.html" data-menu="services">Services</a>')
    header = header.replace('<a href="case-studies.html">Case studies</a>',
                            '<a class="active" href="case-studies.html">Case studies</a>')
    footer = src[src.index('<footer class="site-foot">'):src.index("</footer>") + len("</footer>")]
    libs = src[src.index('<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap'):src.index('<script src="site.js')]
    libs += f'<script src="site.js?v={VERSION}"></script>'
    return head_links, header, footer, libs


STYLE = """<style>
  /* hero visual: the project's gradient until a real image is added */
  .page-hero.photo .back { display: inline-flex; gap: 8px; margin-bottom: 22px; font-size: 14px; color: rgba(255,255,255,.75); transition: color .2s; }
  .page-hero.photo .back:hover { color: #fff; }

  /* project facts under the hero */
  .case-facts { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); margin: 0 var(--gutter); border-bottom: 1px solid rgba(255,255,255,.14); }
  .case-facts div { padding: 22px 20px 22px 0; }
  .case-facts div + div { padding-left: 20px; border-left: 1px solid rgba(255,255,255,.12); }
  .case-facts dt { font-size: 12px; text-transform: uppercase; letter-spacing: .12em; color: rgba(255,255,255,.55); }
  .case-facts dd { margin-top: 8px; font-size: clamp(16px, 1.3vw, 20px); line-height: 1.35; }

  /* story: numbered label on the left, text on the right */
  .case-story { padding: clamp(48px, 8vh, 96px) var(--gutter) 0; }
  .case-block { display: grid; grid-template-columns: 1fr 2fr; gap: clamp(24px, 5vw, 96px); padding: clamp(28px, 5vh, 48px) 0; border-top: 1px solid rgba(255,255,255,.12); }
  .case-block:first-child { border-top: 0; padding-top: 0; }
  /* the middle band (what we did + deliverables) is light, so the story alternates dark / light / dark */
  .case-story.tone-light { margin-top: clamp(28px, 5vh, 48px); padding-bottom: clamp(48px, 8vh, 96px); }
  .case-story.tone-light + .case-story { padding-top: clamp(56px, 9vh, 104px); }
  .tone-light .case-block { border-top-color: rgba(11,11,11,.12); }
  .tone-light .case-block ul.steps li, .tone-light .deliverables li { background: #fff; border-color: rgba(11,11,11,.08); }
  .tone-light .case-block .steps p { color: rgba(11,11,11,.65) !important; }
  .tone-light .case-tags a { border-color: rgba(11,11,11,.25); }
  .tone-light .case-tags a:hover { background: #272727; color: #fff; }
  .case-block h2 { display: flex; gap: 14px; font-size: clamp(24px, 2.4vw, 36px); font-weight: 400; letter-spacing: -.03em; line-height: 1.1; }
  .case-block h2 span { font-size: 13px; letter-spacing: 0; color: #f2884b; padding-top: .45em; }
  .case-block p { max-width: 60ch; font-size: clamp(17px, 1.35vw, 21px); line-height: 1.55; color: rgba(255,255,255,.82); }
  .case-block ul.steps { list-style: none; display: grid; gap: 10px; }
  .case-block ul.steps li { display: flex; gap: 14px; padding: 16px 20px; border-radius: 14px; background: #272727; border: 1px solid rgba(255,255,255,.1); font-size: 16px; line-height: 1.5; }
  .case-block ul.steps li::before { display: none; content: "→"; color: #f2884b; flex: none; }
  .case-tags { display: flex; flex-wrap: wrap; gap: 8px; list-style: none; margin-top: 18px; }
  .case-tags a { display: inline-block; padding: 8px 14px; border-radius: 999px; border: 1px solid rgba(255,255,255,.25); font-size: 14px; transition: background .3s, color .3s; }
  .case-tags a:hover { background: #fff; color: #000; }
  .case-block .steps .n { flex: none; font-size: 13px; color: #f2884b; padding-top: 3px; }
  .case-block .steps strong { display: block; font-size: 17px; font-weight: 500; letter-spacing: -.01em; }
  .case-block .steps p { margin-top: 4px; font-size: 15px !important; line-height: 1.5; color: rgba(255,255,255,.65) !important; }
  .deliverables { list-style: none; display: flex; flex-wrap: wrap; gap: 8px; }
  .deliverables li { padding: 10px 16px; border-radius: 999px; background: #272727; border: 1px solid rgba(255,255,255,.14); font-size: 15px; }
  .case-block p + .results, .case-block p + .results-note { margin-top: 22px; }
  .results { display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 12px; }
  .result { padding: 24px; border-radius: 18px; background: #272727; border: 1px solid rgba(255,255,255,.1); }
  .result strong { display: block; font-size: clamp(40px, 4vw, 64px); font-weight: 400; letter-spacing: -.04em; line-height: 1; }
  .result span { display: block; margin-top: 10px; font-size: 14px; color: rgba(255,255,255,.65); }
  .results-note { padding: 22px 24px; border-radius: 18px; border: 1px dashed rgba(255,255,255,.25); font-size: 16px !important; color: rgba(255,255,255,.65) !important; }

  /* next project */
  .case-next { display: grid; grid-template-columns: 1fr auto; align-items: center; gap: 20px; margin: clamp(48px, 8vh, 96px) var(--gutter) 0; padding: 14px; border-radius: 20px; background: #272727; border: 1px solid rgba(255,255,255,.1); transition: border-color .4s, background .4s; }
  .case-next:hover { border-color: rgba(255,255,255,.28); background: #272727; }
  .case-next .info { display: flex; align-items: center; gap: 20px; }
  .case-next .swatch { width: clamp(90px, 12vw, 160px); aspect-ratio: 16 / 10; border-radius: 12px; flex: none; }
  .case-next small { font-size: 12.5px; text-transform: uppercase; letter-spacing: .12em; color: rgba(255,255,255,.55); }
  .case-next strong { display: block; margin-top: 6px; font-size: clamp(22px, 2.4vw, 36px); font-weight: 400; letter-spacing: -.03em; }
  .case-next .go { padding: 12px 22px; border-radius: 999px; background: #fff; color: #000; font-size: 15px; white-space: nowrap; margin-right: 10px; }
  @media (max-width: 760px) {
    .case-facts { grid-template-columns: 1fr; }
    .case-facts div + div { padding-left: 0; border-left: 0; border-top: 1px solid rgba(255,255,255,.12); }
    .case-block { grid-template-columns: 1fr; }
    .case-next { grid-template-columns: 1fr; }
    .case-next .go { justify-self: start; margin: 0 0 6px; }
  }
</style>"""


def gradient(c):
    a, b, d = c["colors"]
    return f"radial-gradient(60% 80% at 20% 20%, {b} 0%, transparent 60%), radial-gradient(60% 80% at 85% 85%, {d} 0%, transparent 60%), {a}"


def service_pages():
    sys.path.insert(0, str(pathlib.Path(__file__).parent))
    from services import SECTIONS
    return {s["title"]: s["page"] for s in SECTIONS}


def detail(c, nxt, parts):
    head_links, header, footer, libs = parts
    pages = service_pages()
    tags = "".join(f'<li><a href="services/{pages[s]}.html">{e(s)}</a></li>' if s in pages else f"<li>{e(s)}</li>" for s in c["services"])
    approach = "\n".join(f'          <li><span class="n">{i:02d}</span><div><strong>{e(t)}</strong><p>{e(d)}</p></div></li>'
                         for i, (t, d) in enumerate(c["approach"], 1))
    deliverables = "".join(f"<li>{e(x)}</li>" for x in c["deliverables"])
    if c["results"]:
        results = '<div class="results">' + "".join(f'<div class="result"><strong>{e(v)}</strong><span>{e(k)}</span></div>' for v, k in c["results"]) + "</div>"
    else:
        results = '<p class="results-note">Results for this project will be published here.</p>'
    title = f"{c['client']} {c['type']} Case Study | Allura Media"
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="brand/icon/favicon-32.png">
<link rel="apple-touch-icon" href="brand/icon/apple-touch-icon.png">
<meta name="theme-color" content="#171717">
<meta name="description" content="{e(c['summary'])}">
{head_links}{STYLE}
</head>
<body>

{header}<main>
  <section class="page-hero photo" style="background:{gradient(c)}">
    <a class="back" href="case-studies.html">← All case studies</a>
    <p class="page-eyebrow">Case study</p>
    <h1><span class="mask"><span>{e(c['client'])}</span></span></h1>
    <div class="sub">
      <p>{e(c['summary'])}</p>
    </div>
  </section>

  <dl class="case-facts">
    <div><dt>Client</dt><dd>{e(c['client'])}</dd></div>
    <div><dt>Project</dt><dd>{e(c['type'])}</dd></div>
    <div><dt>Services</dt><dd>{e(", ".join(c['services']))}</dd></div>
  </dl>

  <section class="case-story">
    <div class="case-block">
      <h2><span>01</span>Overview</h2>
      <div><p>{e(c['brief'])}</p></div>
    </div>
    <div class="case-block">
      <h2><span>02</span>The challenge</h2>
      <div><p>{e(c['challenge'])}</p></div>
    </div>
  </section>

  <section class="case-story tone-light">
    <div class="case-block">
      <h2><span>03</span>What we did</h2>
      <div>
        <ul class="steps">
{approach}
        </ul>
        <ul class="case-tags">{tags}</ul>
      </div>
    </div>
    <div class="case-block">
      <h2><span>04</span>Deliverables</h2>
      <div><ul class="deliverables">{deliverables}</ul></div>
    </div>
  </section>

  <section class="case-story">
    <div class="case-block">
      <h2><span>05</span>The outcome</h2>
      <div><p>{e(c['outcome'])}</p>{results}</div>
    </div>
  </section>

  <a class="case-next" href="case-study-{nxt['slug']}.html">
    <span class="info"><span class="swatch" style="background:{gradient(nxt)}"></span><span><small>Next case study</small><strong>{e(nxt['client'])}</strong></span></span>
    <span class="go">View case study →</span>
  </a>

  <section class="cta-band">
    <h2><span class="mask"><span>Have a project</span></span><span class="mask"><span>in mind?</span></span></h2>
    <a class="button" href="index.html#contact">Let's talk ↗</a>
  </section>
</main>

{footer}

<script src="menu.js?v={VERSION}"></script>
{libs}
<script>
gsap.utils.toArray(".case-block, .case-next").forEach(el =>
  gsap.from(el, {{ y: 30, opacity: 0, duration: 1.2, ease: "expo.out", clearProps: "transform,opacity", scrollTrigger: {{ trigger: el, start: "top 90%" }} }}));
</script>
</body>
</html>
'''


def refresh_listing():
    path = ROOT / "case-studies.html"
    s = path.read_text(encoding="utf-8")
    data = [{k: c[k] for k in ("slug", "client", "type", "colors", "summary", "services")} for c in CASES]
    block = "// cases:start (generated by tools-src/build_cases.py from tools-src/cases.py)\nconst CASES = " + json.dumps(data, indent=2) + ";\n// cases:end"
    s2, n = re.subn(r"// cases:start.*?// cases:end", lambda m: block, s, flags=re.S)
    assert n == 1, "case-studies.html is missing the // cases:start ... // cases:end markers"
    path.write_text(s2, encoding="utf-8")


def main():
    parts = frame()
    for i, c in enumerate(CASES):
        nxt = CASES[(i + 1) % len(CASES)]
        (ROOT / f"case-study-{c['slug']}.html").write_text(detail(c, nxt, parts), encoding="utf-8")
    refresh_listing()
    print(f"Built {len(CASES)} case study pages and refreshed case-studies.html")


if __name__ == "__main__":
    main()
