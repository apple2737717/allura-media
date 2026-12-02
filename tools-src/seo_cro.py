"""Measurement, SEO and CRO tools. Same structure as paid_media.py."""

UTM = dict(
    slug="utm-builder",
    name="UTM builder",
    category="Measurement",
    short="Tag campaign links with UTM parameters so every click lands in the right analytics report.",
    title="UTM Builder: Free Campaign URL Generator | Allura Media",
    meta="Free UTM builder. Add utm_source, utm_medium, utm_campaign, utm_term and utm_content to any link so campaigns are tracked correctly in Google Analytics.",
    h1="UTM builder",
    lead="Add UTM tags to any link so visits from emails, social posts, ads and partners show up under the right source and campaign in Google Analytics.",
    widget=r'''
<div class="cols">
  <div>
    <h3>Link details</h3>
    <div class="fields">
      <label class="wide">Website URL<input type="url" id="url" value="https://www.alluramedia.com/landing"></label>
      <label>Source <span class="hint">utm_source · required</span><input id="source" value="instagram" list="sources" placeholder="google, newsletter"></label>
      <label>Medium <span class="hint">utm_medium · required</span><input id="medium" value="paid-social" list="mediums" placeholder="cpc, email"></label>
      <label class="wide">Campaign <span class="hint">utm_campaign · required</span><input id="campaign" value="spring-launch" placeholder="spring-sale"></label>
      <label>Term <span class="hint">utm_term · optional</span><input id="term" placeholder="running shoes"></label>
      <label>Content <span class="hint">utm_content · optional</span><input id="content" placeholder="video-a"></label>
    </div>
    <datalist id="sources"><option value="google"><option value="facebook"><option value="instagram"><option value="linkedin"><option value="tiktok"><option value="newsletter"><option value="youtube"><option value="partner"></datalist>
    <datalist id="mediums"><option value="cpc"><option value="paid-social"><option value="social"><option value="email"><option value="display"><option value="affiliate"><option value="referral"><option value="video"></datalist>
  </div>
  <div>
    <h3>Your tagged link</h3>
    <div class="output"><code id="out">–</code></div>
    <div class="btn-row"><button class="btn" type="button" id="copy">Copy link</button><button class="btn ghost" type="button" id="reset">Clear</button></div>
    <p class="verdict" id="verdict"></p>
    <p class="hint" style="margin-top:12px">Values are lower-cased and spaces become dashes, so "Spring Sale" and "spring sale" don't end up as two campaigns.</p>
  </div>
</div>''',
    script=r'''
const fields = ["url", "source", "medium", "campaign", "term", "content"];
bind(fields, () => {
  const raw = $("url").value.trim();
  let url;
  try { url = new URL(/^https?:\/\//i.test(raw) ? raw : "https://" + raw); } catch { $("out").textContent = "–"; return verdict("verdict", "bad", "Enter a valid website URL."); }
  const tidy = s => s.trim().toLowerCase().replace(/\s+/g, "-");
  fields.slice(1).forEach(k => { const v = tidy($(k).value); v ? url.searchParams.set("utm_" + k, v) : url.searchParams.delete("utm_" + k); });
  $("out").textContent = raw ? url.toString() : "–";
  const missing = ["source", "medium", "campaign"].filter(k => !$(k).value.trim());
  if (missing.length) verdict("verdict", "warn", `Add ${missing.join(", ")}. Google Analytics needs source, medium and campaign to group traffic properly.`);
  else verdict("verdict", "good", "Ready to use. Paste this link wherever the campaign runs.");
});
$("copy").addEventListener("click", e => copyText(e.target, $("out").textContent));
$("reset").addEventListener("click", () => { fields.slice(1).forEach(k => $(k).value = ""); $("url").dispatchEvent(new Event("input")); });''',
    sections=[
        ("What are UTM parameters?", r'''
<p><strong>UTM parameters</strong> are short tags added to the end of a URL, like <code>?utm_source=newsletter&amp;utm_medium=email</code>. When someone clicks the link, analytics tools such as Google Analytics read the tags and record exactly where the visit came from. Without them, traffic from emails, PDFs, social bios and many apps shows up as "direct" or "referral" and the campaign gets no credit.</p>'''),
        ("The five UTM parameters", r'''
<table>
  <tr><th>Parameter</th><th>What it describes</th><th>Example</th></tr>
  <tr><td><code>utm_source</code></td><td>Where the traffic comes from</td><td>google, instagram, newsletter</td></tr>
  <tr><td><code>utm_medium</code></td><td>The type of channel</td><td>cpc, paid-social, email</td></tr>
  <tr><td><code>utm_campaign</code></td><td>The campaign or promotion</td><td>spring-launch</td></tr>
  <tr><td><code>utm_term</code></td><td>Keyword (mostly for paid search)</td><td>running-shoes</td></tr>
  <tr><td><code>utm_content</code></td><td>Which ad or link variation</td><td>video-a, header-button</td></tr>
</table>'''),
        ("UTM best practices", r'''
<ul>
  <li><strong>Be consistent.</strong> Pick one spelling per source and medium and write it down. "Facebook", "facebook" and "fb" become three sources.</li>
  <li><strong>Use lowercase and dashes.</strong> This builder does it for you.</li>
  <li><strong>Never tag internal links</strong> on your own site; it overwrites the visitor's original source.</li>
  <li><strong>Let Google Ads auto-tag</strong> (gclid) and use UTMs everywhere else: email, social, partners, QR codes and offline.</li>
</ul>'''),
        ("Why we built it", r'''
<p>Messy UTMs are the most common reason marketing reports don't add up. We give every client a naming convention and this builder so the whole team tags links the same way.</p>'''),
    ],
    faqs=[
        ("Do UTM parameters affect SEO?", "No, as long as you don't use them on internal links. Search engines generally ignore them, and your canonical tag tells Google which URL to index."),
        ("Can I use UTMs with Google Ads?", "You can, but Google Ads auto-tagging is usually better. Use UTMs for Meta, LinkedIn, email and other channels."),
        ("Are the tags case-sensitive?", "Yes. Google Analytics treats 'Email' and 'email' as different values, which is why this tool lower-cases everything."),
    ],
    related=["mer-calculator", "serp-snippet-preview", "ctr-cpc-calculator"],
)

SERP = dict(
    slug="serp-snippet-preview",
    name="Google SERP snippet preview",
    category="SEO",
    short="See how your page title, URL and meta description will look in Google search results.",
    title="Google SERP Snippet Preview Tool | Allura Media",
    meta="Free Google SERP snippet preview. Check how your page title and meta description look in search results on desktop and mobile, with length warnings.",
    h1="Google SERP snippet preview",
    lead="Check how your page title, URL and meta description will read in Google's search results before you publish, on desktop and mobile.",
    widget=r'''
<div class="cols">
  <div>
    <h3>Page details</h3>
    <div class="fields">
      <label class="wide">Page URL<input id="url" value="https://www.alluramedia.com/services/seo"></label>
      <label class="wide">Site name<input id="site" value="Allura Media"></label>
      <label class="wide">Title tag<input id="title" value="SEO, AEO & GEO Services That Drive Revenue | Allura Media" data-max="60"></label>
      <label class="wide">Meta description<textarea id="desc" data-max="160">Get found on Google and in AI answers. Allura Media plans, builds and measures search programs that turn rankings into revenue. Book a free audit.</textarea></label>
    </div>
  </div>
  <div>
    <div class="seg" data-target="device" role="group" aria-label="Device"><button type="button" data-value="desktop">Desktop</button><button type="button" data-value="mobile">Mobile</button></div>
    <div class="serp" id="serp" aria-live="polite"></div>
    <div class="counts"><span id="tCount"></span><span id="dCount"></span></div>
    <p class="verdict" id="verdict"></p>
  </div>
</div>''',
    script=r'''
let device = "desktop";
const cut = (s, n) => s.length > n ? s.slice(0, n - 1).trimEnd() + " …" : s;
function render() {
  const u = $("url").value.trim(), t = $("title").value.trim(), d = $("desc").value.trim(), site = $("site").value.trim();
  let host = u, crumbs = "";
  try { const p = new URL(/^https?:\/\//i.test(u) ? u : "https://" + u); host = p.hostname; crumbs = p.pathname.replace(/\/$/, "").split("/").filter(Boolean).join(" › "); } catch {}
  const tMax = device === "mobile" ? 70 : 60, dMax = device === "mobile" ? 120 : 160;
  $("serp").style.maxWidth = device === "mobile" ? "380px" : "620px";
  $("serp").innerHTML = `
    <div class="site"><span class="fav">${esc((site || host)[0] || "A").toUpperCase()}</span><div>${esc(site || host)}<small>https://${esc(host)}${crumbs ? " › " + esc(crumbs) : ""}</small></div></div>
    <div class="t">${esc(cut(t || "Page title", tMax))}</div>
    <div class="d">${esc(cut(d || "Meta description", dMax))}</div>`;
  $("tCount").innerHTML = `Title: <span class="${t.length > 60 ? "over" : ""}">${t.length} characters</span>`;
  $("dCount").innerHTML = `Description: <span class="${d.length > 160 ? "over" : ""}">${d.length} characters</span>`;
  const issues = [];
  if (t.length > 60) issues.push("the title will likely be cut off");
  if (t.length < 30) issues.push("the title is short; there's room to add a benefit or your brand");
  if (d.length > 160) issues.push("the description will likely be truncated");
  if (d.length && d.length < 70) issues.push("the description is short; Google may replace it with text from the page");
  issues.length ? verdict("verdict", "warn", "Heads up: " + issues.join("; ") + ".") : verdict("verdict", "good", "Title and description are a good length for search results.");
}
initCounters();
initSeg(document.querySelector(".seg"), v => { device = v; render(); });
bind(["url", "site", "title", "desc"], render);''',
    sections=[
        ("What is a SERP snippet?", r'''
<p>A <strong>SERP snippet</strong> is the listing your page gets on a search engine results page: the site name and URL, a blue clickable <strong>title</strong>, and a short <strong>description</strong> underneath. It's the first impression most visitors have of your page, and a better snippet can win more clicks from the same ranking position.</p>'''),
        ("How long should titles and meta descriptions be?", r'''
<p>Google truncates by pixel width rather than characters, so these are practical guides:</p>
<table>
  <tr><th>Element</th><th>Aim for</th><th>Notes</th></tr>
  <tr><td>Title tag</td><td>50–60 characters</td><td>Lead with the main keyword; put your brand at the end.</td></tr>
  <tr><td>Meta description</td><td>120–160 characters</td><td>Summarise the page and give a reason to click. Mobile often shows less.</td></tr>
</table>
<p>Google rewrites titles and descriptions it considers unhelpful or mismatched with the page, so keep them accurate and specific.</p>'''),
        ("How to write snippets that get clicked", r'''
<ul>
  <li>Match the <strong>search intent</strong>: if people want prices, mention pricing; if they want a guide, say it's a guide.</li>
  <li>Use the <strong>primary keyword</strong> early in the title; Google bolds matching words in descriptions.</li>
  <li>Give a <strong>concrete benefit or proof</strong>: a number, a guarantee, a time saving.</li>
  <li>Make every page's snippet <strong>unique</strong>.</li>
</ul>
<p>Need ideas? Try our <a href="meta-title-description-generator.html">meta title and description generator</a>.</p>'''),
        ("Why we built it", r'''
<p>Every SEO project we run includes rewriting titles and descriptions for key pages. Seeing them in context, at the right length, makes reviews with clients faster and avoids publishing snippets that get cut off mid-word.</p>'''),
    ],
    faqs=[
        ("Why doesn't Google show my meta description?", "Google often generates its own snippet from page content when it thinks that better matches the search. A clear, relevant description makes it more likely yours is used."),
        ("Does the meta description affect rankings?", "Not directly. It affects click-through rate, which affects how much traffic a ranking brings."),
        ("Should every page have a unique title?", "Yes. Duplicate titles make it harder for search engines and people to tell pages apart."),
    ],
    related=["meta-title-description-generator", "schema-markup-generator", "cro-page-analyzer"],
)

SCHEMA = dict(
    slug="schema-markup-generator",
    name="Schema markup generator",
    category="SEO",
    short="Generate JSON-LD structured data for organizations, local businesses, articles, products, FAQs and more.",
    title="Schema Markup Generator (JSON-LD) | Allura Media",
    meta="Free schema markup generator. Create JSON-LD structured data for Organization, LocalBusiness, Article, Product, FAQ, Breadcrumb and Event pages, ready to paste.",
    h1="Schema markup generator",
    lead="Fill in a short form and get valid JSON-LD structured data, the format Google recommends, ready to paste into your page.",
    widget=r'''
<div class="cols">
  <div>
    <div class="fields"><label class="wide">Schema type
      <select id="type">
        <option value="Organization">Organization</option>
        <option value="LocalBusiness">Local business</option>
        <option value="Article">Article / blog post</option>
        <option value="Product">Product</option>
        <option value="FAQPage">FAQ page</option>
        <option value="BreadcrumbList">Breadcrumbs</option>
        <option value="Event">Event</option>
      </select></label></div>
    <div id="form" style="margin-top:18px"></div>
  </div>
  <div>
    <h3>Your JSON-LD</h3>
    <pre class="code" id="out"></pre>
    <div class="btn-row">
      <button class="btn" type="button" id="copy">Copy code</button>
      <a class="btn ghost" href="https://search.google.com/test/rich-results" target="_blank" rel="noopener">Test in Google ↗</a>
    </div>
    <p class="hint" style="margin-top:12px">Paste the code inside your page's &lt;head&gt; or anywhere in the &lt;body&gt;. Only mark up information that's visible on the page.</p>
  </div>
</div>''',
    script=r'''
// Field spec per type: [key, label, default, kind, options]
const F = (k, l, d = "", kind = "text", opt) => ({ k, l, d, kind, opt });
const TYPES = {
  Organization: [F("name", "Organization name", "Allura Media"), F("url", "Website URL", "https://www.alluramedia.com"), F("logo", "Logo URL", "https://www.alluramedia.com/logo.png"),
    F("description", "Description", "Marketing agency: agentic marketing and automation, performance marketing, growth marketing, web and analytics.", "textarea"), F("email", "Email", "hello@alluramedia.com"), F("telephone", "Phone"),
    F("sameAs", "Social profile URLs (one per line)", "https://www.linkedin.com/company/allura-global/", "textarea")],
  LocalBusiness: [F("subtype", "Business type", "ProfessionalService", "select", ["LocalBusiness", "ProfessionalService", "Restaurant", "Store", "MedicalBusiness", "HomeAndConstructionBusiness", "AutomotiveBusiness", "FinancialService", "LegalService"]),
    F("name", "Business name", "Allura Media"), F("url", "Website URL", "https://www.alluramedia.com"), F("image", "Image or logo URL"), F("telephone", "Phone", "+1-555-123-4567"),
    F("street", "Street address", "123 Main St"), F("city", "City", "Cincinnati"), F("region", "State / region", "OH"), F("postal", "Postal code", "45202"), F("country", "Country code", "US"),
    F("priceRange", "Price range", "$$"), F("hours", "Opening hours (one per line)", "Mo-Fr 09:00-17:00", "textarea"), F("lat", "Latitude"), F("lng", "Longitude")],
  Article: [F("subtype", "Article type", "BlogPosting", "select", ["Article", "BlogPosting", "NewsArticle"]), F("headline", "Headline", "How to Calculate Your Break-Even ROAS"),
    F("url", "Article URL", "https://www.alluramedia.com/blog/break-even-roas"), F("image", "Image URL"), F("author", "Author name", "Allura Media Team"), F("authorUrl", "Author URL"),
    F("publisher", "Publisher name", "Allura Media"), F("publisherLogo", "Publisher logo URL"), F("datePublished", "Date published", new Date().toISOString().slice(0, 10), "date"), F("dateModified", "Date modified", "", "date")],
  Product: [F("name", "Product name", "Growth Audit"), F("image", "Image URL"), F("description", "Description", "", "textarea"), F("sku", "SKU"), F("brand", "Brand", "Allura Media"),
    F("price", "Price", "499"), F("currency", "Currency", "USD"), F("availability", "Availability", "InStock", "select", ["InStock", "OutOfStock", "PreOrder", "BackOrder", "Discontinued"]),
    F("url", "Product URL"), F("rating", "Average rating (1–5)"), F("reviewCount", "Number of reviews")],
  FAQPage: [F("faq", "Questions & answers", "", "qa")],
  BreadcrumbList: [F("crumbs", "Breadcrumb trail (in order)", "", "pairs")],
  Event: [F("name", "Event name", "Growth Marketing Workshop"), F("description", "Description", "", "textarea"), F("start", "Start", "", "datetime-local"), F("end", "End", "", "datetime-local"),
    F("mode", "Attendance", "OfflineEventAttendanceMode", "select", ["OfflineEventAttendanceMode", "OnlineEventAttendanceMode", "MixedEventAttendanceMode"]),
    F("status", "Status", "EventScheduled", "select", ["EventScheduled", "EventPostponed", "EventCancelled", "EventMovedOnline"]),
    F("venue", "Venue name"), F("address", "Venue address"), F("onlineUrl", "Online URL (if online)"), F("image", "Image URL"), F("url", "Event page URL"),
    F("price", "Ticket price"), F("currency", "Currency", "USD"), F("organizer", "Organizer", "Allura Media")]
};
const REPEAT_DEFAULTS = {
  qa: [["What does Allura Media do?", "We run agentic marketing and automation, performance marketing, growth marketing, web and analytics for growing brands."], ["Do you offer free tools?", "Yes. Our calculators and generators are free and need no sign-up."]],
  pairs: [["Home", "https://www.alluramedia.com/"], ["Tools", "https://www.alluramedia.com/tools.html"], ["Schema markup generator", "https://www.alluramedia.com/tools/schema-markup-generator.html"]]
};

function renderForm(type) {
  $("form").innerHTML = `<div class="fields">${TYPES[type].map(f => {
    if (f.kind === "qa" || f.kind === "pairs") return `<div class="wide repeater" data-kind="${f.kind}" id="rep"><span class="hint">${f.l}</span><div class="rows"></div><div class="btn-row"><button type="button" class="btn ghost small" id="add">+ Add ${f.kind === "qa" ? "question" : "level"}</button></div></div>`;
    const id = "f_" + f.k, wide = ["textarea"].includes(f.kind) ? "wide" : "";
    if (f.kind === "select") return `<label class="${wide}">${f.l}<select id="${id}">${f.opt.map(o => `<option ${o === f.d ? "selected" : ""}>${o}</option>`).join("")}</select></label>`;
    if (f.kind === "textarea") return `<label class="${wide}">${f.l}<textarea id="${id}">${esc(f.d)}</textarea></label>`;
    return `<label>${f.l}<input id="${id}" type="${f.kind}" value="${esc(f.d)}"></label>`;
  }).join("")}</div>`;
  const rep = $("rep");
  if (rep) {
    const kind = rep.dataset.kind;
    const addRow = (a = "", b = "") => {
      const row = document.createElement("div");
      row.className = "row" + (kind === "qa" ? " qa" : "");
      row.innerHTML = kind === "qa"
        ? `<div class="pair"><input placeholder="Question" value="${esc(a)}"><textarea placeholder="Answer" rows="2">${esc(b)}</textarea></div><button type="button" class="btn ghost small" aria-label="Remove">✕</button>`
        : `<input placeholder="Page name" value="${esc(a)}"><input placeholder="URL" value="${esc(b)}"><button type="button" class="btn ghost small" aria-label="Remove">✕</button>`;
      row.querySelector("button").addEventListener("click", () => { row.remove(); build(); });
      rep.querySelector(".rows").appendChild(row);
    };
    REPEAT_DEFAULTS[kind].forEach(([a, b]) => addRow(a, b));
    $("add").addEventListener("click", () => { addRow(); build(); });
  }
  $("form").addEventListener("input", build);
  $("form").addEventListener("change", build);
  build();
}

const val = k => { const el = $("f_" + k); return el ? el.value.trim() : ""; };
const lines = k => val(k).split(/\n+/).map(s => s.trim()).filter(Boolean);
// drop empty strings, empty arrays and objects that only contain @type
function clean(o) {
  if (Array.isArray(o)) { const a = o.map(clean).filter(v => v !== undefined); return a.length ? a : undefined; }
  if (o && typeof o === "object") {
    const r = {}; Object.entries(o).forEach(([k, v]) => { const c = clean(v); if (c !== undefined) r[k] = c; });
    const keys = Object.keys(r).filter(k => k !== "@type");
    return keys.length ? r : undefined;
  }
  return o === "" || o === null || o === undefined ? undefined : o;
}
const rowsOf = () => [...document.querySelectorAll("#rep .row")].map(r => [...r.querySelectorAll("input,textarea")].map(i => i.value.trim()));

function build() {
  const type = $("type").value; let d;
  if (type === "Organization") d = { "@type": "Organization", name: val("name"), url: val("url"), logo: val("logo"), description: val("description"), email: val("email"), telephone: val("telephone"), sameAs: lines("sameAs") };
  if (type === "LocalBusiness") d = { "@type": val("subtype"), name: val("name"), url: val("url"), image: val("image"), telephone: val("telephone"), priceRange: val("priceRange"),
    address: { "@type": "PostalAddress", streetAddress: val("street"), addressLocality: val("city"), addressRegion: val("region"), postalCode: val("postal"), addressCountry: val("country") },
    geo: val("lat") && val("lng") ? { "@type": "GeoCoordinates", latitude: +val("lat"), longitude: +val("lng") } : undefined, openingHours: lines("hours") };
  if (type === "Article") d = { "@type": val("subtype"), headline: val("headline"), mainEntityOfPage: val("url"), image: val("image"),
    author: { "@type": "Person", name: val("author"), url: val("authorUrl") },
    publisher: { "@type": "Organization", name: val("publisher"), logo: { "@type": "ImageObject", url: val("publisherLogo") } },
    datePublished: val("datePublished"), dateModified: val("dateModified") || val("datePublished") };
  if (type === "Product") d = { "@type": "Product", name: val("name"), image: val("image"), description: val("description"), sku: val("sku"), brand: { "@type": "Brand", name: val("brand") },
    offers: { "@type": "Offer", url: val("url"), price: val("price"), priceCurrency: val("currency"), availability: val("availability") ? "https://schema.org/" + val("availability") : "" },
    aggregateRating: val("rating") && val("reviewCount") ? { "@type": "AggregateRating", ratingValue: val("rating"), reviewCount: val("reviewCount") } : undefined };
  if (type === "FAQPage") d = { "@type": "FAQPage", mainEntity: rowsOf().filter(([q, a]) => q && a).map(([q, a]) => ({ "@type": "Question", name: q, acceptedAnswer: { "@type": "Answer", text: a } })) };
  if (type === "BreadcrumbList") d = { "@type": "BreadcrumbList", itemListElement: rowsOf().filter(([n]) => n).map(([n, u], i) => ({ "@type": "ListItem", position: i + 1, name: n, item: u })) };
  if (type === "Event") {
    const online = val("mode") === "OnlineEventAttendanceMode";
    d = { "@type": "Event", name: val("name"), description: val("description"), startDate: val("start"), endDate: val("end"),
      eventAttendanceMode: "https://schema.org/" + val("mode"), eventStatus: "https://schema.org/" + val("status"),
      location: online ? { "@type": "VirtualLocation", url: val("onlineUrl") } : { "@type": "Place", name: val("venue"), address: val("address") },
      image: val("image"), url: val("url"), organizer: { "@type": "Organization", name: val("organizer") },
      offers: val("price") ? { "@type": "Offer", price: val("price"), priceCurrency: val("currency"), url: val("url") } : undefined };
  }
  const json = Object.assign({ "@context": "https://schema.org" }, clean(d) || { "@type": type });
  $("out").textContent = `<script type="application/ld+json">\n${JSON.stringify(json, null, 2)}\n</` + `script>`;
}
$("type").addEventListener("change", e => renderForm(e.target.value));
$("copy").addEventListener("click", e => copyText(e.target, $("out").textContent));
renderForm("Organization");''',
    sections=[
        ("What is schema markup?", r'''
<p><strong>Schema markup</strong> (structured data) is a standard vocabulary, maintained at schema.org, for describing what's on a page in a way machines understand. It tells search engines "this is a product, it costs $49, it has 120 reviews" or "this is an event on 12 May at this venue".</p>
<p>Search engines use it to understand pages more confidently and, for supported types, to show <strong>rich results</strong> such as review stars, event dates, product prices and breadcrumb trails. AI search tools rely on the same clear signals.</p>'''),
        ("Which schema type should you use?", r'''
<table>
  <tr><th>Type</th><th>Use it on</th></tr>
  <tr><td>Organization</td><td>Your homepage or about page: name, logo, social profiles.</td></tr>
  <tr><td>Local business</td><td>Location pages for businesses customers visit or that serve an area.</td></tr>
  <tr><td>Article / BlogPosting</td><td>Blog posts, news and guides.</td></tr>
  <tr><td>Product</td><td>Individual product pages with price and availability.</td></tr>
  <tr><td>FAQ page</td><td>Pages with a list of questions and answers.</td></tr>
  <tr><td>Breadcrumbs</td><td>Any page deeper than the homepage.</td></tr>
  <tr><td>Event</td><td>Event and webinar pages.</td></tr>
</table>'''),
        ("How to add the code to your site", r'''
<ol>
  <li>Choose a type and fill in the fields. Leave anything you don't have blank; empty fields are removed automatically.</li>
  <li>Copy the generated <code>&lt;script type="application/ld+json"&gt;</code> block.</li>
  <li>Paste it into the page's HTML (WordPress and Shopify users can use a header-scripts setting or a code block).</li>
  <li>Run the page through Google's Rich Results Test, then check Search Console's enhancement reports over the next few weeks.</li>
</ol>'''),
        ("Why we built it", r'''
<p>Structured data is one of the quickest technical SEO wins we implement, but hand-writing JSON is error-prone. This generator produces the same clean markup our team ships, without the missing commas.</p>'''),
    ],
    faqs=[
        ("Does schema markup improve rankings?", "It isn't a direct ranking factor, but it helps search engines understand your content and can earn rich results that improve click-through rate."),
        ("Why JSON-LD rather than microdata?", "Google recommends JSON-LD. It sits in one block instead of being woven through your HTML, so it's easier to add and maintain."),
        ("Will Google always show rich results?", "No. Valid markup makes a page eligible; Google decides whether to show the enhancement. Markup must also match what's visible on the page."),
    ],
    related=["serp-snippet-preview", "meta-title-description-generator", "cro-page-analyzer"],
)

META_GEN = dict(
    slug="meta-title-description-generator",
    name="Meta title & description generator",
    category="SEO",
    short="Generate search-ready title tags and meta descriptions from a keyword, brand and benefit.",
    title="Meta Title & Description Generator for SEO | Allura Media",
    meta="Free meta title and description generator. Enter a keyword, brand and key benefit to get search-ready title tags and meta descriptions with length checks.",
    h1="Meta title & description generator",
    lead="Give us the keyword, your brand and why someone should click. We'll draft title tags and meta descriptions in the right length, ready to pick, tweak and paste.",
    widget=r'''
<div class="cols">
  <div>
    <h3>About the page</h3>
    <div class="fields">
      <label class="wide">Main keyword<input id="kw" value="paid social agency"></label>
      <label>Brand<input id="brand" value="Allura Media"></label>
      <label>Page type<select id="ptype"><option value="service">Service page</option><option value="home">Homepage</option><option value="product">Product page</option><option value="category">Category page</option><option value="blog">Blog post / guide</option><option value="local">Local page</option></select></label>
      <label class="wide">Key benefit<input id="benefit" value="campaigns that pay for themselves"><span class="hint">What does the visitor get? Plain language, lower case.</span></label>
      <label>Location <span class="hint">optional</span><input id="loc" value="" placeholder="Cincinnati"></label>
      <label>Call to action<select id="cta"><option>Book a free call</option><option>Get a free audit</option><option>Get a quote</option><option>Shop now</option><option>Learn how</option><option>Read the guide</option><option>See pricing</option></select></label>
    </div>
  </div>
  <div>
    <h3>Title tags <span class="hint">· click one to preview</span></h3>
    <ul class="variants" id="titles"></ul>
    <h3>Meta descriptions</h3>
    <ul class="variants" id="descs"></ul>
    <h3>Preview</h3>
    <div class="serp" id="serp"></div>
    <div class="btn-row"><button class="btn" type="button" id="copyT">Copy title</button><button class="btn" type="button" id="copyD">Copy description</button></div>
  </div>
</div>''',
    script=r'''
const small = new Set(["a", "an", "and", "as", "at", "for", "in", "of", "on", "or", "the", "to", "with", "vs"]);
const titleCase = s => s.trim().split(/\s+/).map((w, i) => i && small.has(w.toLowerCase()) ? w.toLowerCase() : w[0] ? w[0].toUpperCase() + w.slice(1) : w).join(" ");
const sentence = s => { s = s.trim(); return s ? s[0].toUpperCase() + s.slice(1) : s; };
let pickT = 0, pickD = 0;

function generate() {
  const kw = $("kw").value.trim() || "your keyword", K = titleCase(kw), B = $("brand").value.trim(), ben = $("benefit").value.trim(), Ben = titleCase(ben);
  const loc = $("loc").value.trim(), cta = $("cta").value, type = $("ptype").value;
  const inLoc = loc ? ` in ${titleCase(loc)}` : "", b = B ? ` | ${B}` : "";
  const T = {
    service: [`${K}${inLoc}${b}`, `${K}: ${Ben}${b}`, `${K} for Growing Brands${b}`, `${K} That Delivers ${Ben}`, `Expert ${K}${inLoc} – ${cta}`, `${K} Services${inLoc}${b}`],
    home: [`${B ? B + " – " : ""}${K}${inLoc}`, `${K}: ${Ben}${b}`, `${B ? B + " | " : ""}${Ben}`, `${K} for ${Ben}${b}`, `${K}${inLoc} – ${cta}`],
    product: [`${K}${b}`, `${K} – ${Ben}${b}`, `Buy ${K} Online${b}`, `${K}: ${Ben} | ${cta}`, `${K} | Free Shipping${B ? " – " + B : ""}`],
    category: [`${K}${b}`, `Shop ${K}${inLoc}${b}`, `${K}: ${Ben}${b}`, `Best ${K} for ${Ben}`, `${K} Collection${b}`],
    blog: [`${K}: The Complete Guide${b}`, `How to Get ${Ben} With ${K}`, `${K} Explained (${new Date().getFullYear()} Guide)`, `${K}: ${Ben}${b}`, `What Is ${K}? A Practical Guide${b}`],
    local: [`${K}${inLoc || " Near You"}${b}`, `${K}${inLoc} – ${Ben}`, `Trusted ${K}${inLoc}${b}`, `${K}${inLoc} | ${cta}`, `Local ${K} Experts${inLoc}`]
  }[type];
  const brandPart = B ? `${B} ` : "We ";
  const D = [
    `${sentence(ben)}. ${brandPart}${B ? "delivers" : "deliver"} ${kw}${loc ? " in " + loc : ""} with clear reporting and no long contracts. ${cta}.`,
    `Looking for ${kw}${loc ? " in " + loc : ""}? ${brandPart}${B ? "helps" : "help"} brands get ${ben}. ${cta} today.`,
    `${sentence(kw)} built around ${ben}. See how ${B || "we"} plan, launch and measure results. ${cta}.`,
    type === "blog" ? `Learn ${kw} step by step: what it is, how it works and how to get ${ben}. Practical examples inside.` : `${sentence(kw)} from ${B || "a team"} focused on ${ben}. Transparent pricing and fast turnaround. ${cta}.`,
    `Get ${ben} with ${kw}${loc ? " in " + loc : ""}. ${B ? B + " makes" : "We make"} it simple from strategy to results. ${cta}.`
  ];
  const list = (el, arr, max, picked, onPick) => {
    el.innerHTML = arr.map((s, i) => `<li class="${i === picked ? "on" : ""}" data-i="${i}"><span>${esc(s)}</span><small class="${s.length > max ? "over" : ""}">${s.length}/${max}</small></li>`).join("");
    el.onclick = e => { const li = e.target.closest("li"); if (li) onPick(+li.dataset.i); };
  };
  // put in-limit options first
  const T2 = [...T].sort((a, b) => (a.length > 60) - (b.length > 60)), D2 = [...D].sort((a, b) => (a.length > 160) - (b.length > 160));
  pickT = Math.min(pickT, T2.length - 1); pickD = Math.min(pickD, D2.length - 1);
  list($("titles"), T2, 60, pickT, i => { pickT = i; generate(); });
  list($("descs"), D2, 160, pickD, i => { pickD = i; generate(); });
  const host = (B || "example").toLowerCase().replace(/[^a-z0-9]+/g, "") + ".com";
  $("serp").innerHTML = `<div class="site"><span class="fav">${esc((B || "A")[0].toUpperCase())}</span><div>${esc(B || host)}<small>https://www.${esc(host)}</small></div></div>
    <div class="t">${esc(T2[pickT])}</div><div class="d">${esc(D2[pickD])}</div>`;
  $("copyT").onclick = e => copyText(e.target, T2[pickT]);
  $("copyD").onclick = e => copyText(e.target, D2[pickD]);
}
bind(["kw", "brand", "ptype", "benefit", "loc", "cta"], () => { pickT = 0; pickD = 0; generate(); });''',
    sections=[
        ("What are meta titles and descriptions?", r'''
<p>The <strong>title tag</strong> (<code>&lt;title&gt;</code>) names the page for browsers and search engines, and is usually the blue headline in search results. The <strong>meta description</strong> (<code>&lt;meta name="description"&gt;</code>) is a short summary that often appears underneath. Together they're your page's ad in organic search: they don't guarantee rankings, but they heavily influence whether people click.</p>'''),
        ("How this generator works", r'''
<p>The generator combines your keyword, brand, benefit, location and call to action using proven patterns for each page type:</p>
<ul>
  <li><strong>Service and local pages</strong> lead with the keyword and location, then the brand.</li>
  <li><strong>Product and category pages</strong> lead with the product, then a buying reason.</li>
  <li><strong>Blog posts</strong> promise an answer: guides, how-tos and explainers.</li>
</ul>
<p>Options that fit Google's typical display length (about 60 characters for titles, 160 for descriptions) are listed first. It's a starting point. Edit the winner so it sounds like you.</p>'''),
        ("Tips for writing your own", r'''
<ul>
  <li>Put the <strong>main keyword near the start</strong> of the title.</li>
  <li>Write for the <strong>person searching</strong>: what do they want to know or do?</li>
  <li>Include a <strong>specific reason to click</strong>: price, speed, proof, a guarantee.</li>
  <li>Keep every page's title and description <strong>unique</strong>.</li>
  <li>Check the final version in our <a href="serp-snippet-preview.html">SERP snippet preview</a>.</li>
</ul>'''),
        ("Why we built it", r'''
<p>On large sites, writing hundreds of titles from a blank page is slow. We use patterns like these to draft quickly, then edit by hand. This tool gives you the same head start.</p>'''),
    ],
    faqs=[
        ("Does this use AI?", "No. It uses tested templates, so results are predictable and instant, and nothing you type leaves your browser."),
        ("Should I include my brand in every title?", "Usually yes, at the end. On the homepage, the brand can come first. Drop it if the title gets too long."),
        ("Is it OK if a title is slightly over 60 characters?", "Sometimes. Google measures pixel width, so a few extra narrow characters may still fit. Make sure the important words come first in case it's cut."),
    ],
    related=["serp-snippet-preview", "schema-markup-generator", "google-ads-preview"],
)

CRO = dict(
    slug="cro-page-analyzer",
    name="CRO page analyzer",
    category="CRO",
    short="Upload or paste a page's HTML to get a conversion checklist: clarity, CTAs, trust, forms and speed.",
    title="CRO Page Analyzer: Free Conversion Audit | Allura Media",
    meta="Free CRO page analyzer. Upload or paste a page's HTML to check headlines, calls to action, trust signals, forms, images and mobile basics, with clear fixes.",
    h1="CRO page analyzer",
    lead="Check any landing page against the conversion basics: a clear headline, visible calls to action, trust signals, short forms and a fast, mobile-ready build.",
    widget=r'''
<div class="cols">
  <div>
    <h3>1. Add the page</h3>
    <label class="drop" id="drop">
      <input type="file" id="file" accept=".html,.htm,text/html">
      <strong>Drop an .html file here</strong>
      <span>or click to choose. In your browser: right-click the page → "Save as" → Webpage, HTML only.</span>
    </label>
    <div class="fields" style="margin-top:14px">
      <label class="wide">…or paste the page's HTML <span class="hint">(right-click → View page source → copy all)</span><textarea id="html" rows="6" placeholder="<!doctype html>…"></textarea></label>
      <label>Page type<select id="ptype"><option value="landing">Landing page</option><option value="lead">Lead generation</option><option value="product">Product page</option><option value="home">Homepage</option></select></label>
    </div>
    <div class="btn-row"><button class="btn" type="button" id="go">Analyze page</button><button class="btn ghost small" type="button" id="demo">Try a demo page</button></div>
  </div>
  <div>
    <h3>2. Your report</h3>
    <div id="report"><p class="hint">Your score and checklist will appear here.</p></div>
  </div>
</div>''',
    script=r'''
const words = s => (s || "").trim().split(/\s+/).filter(Boolean).length;
const isCta = el => {
  if (el.matches("button, input[type=submit], input[type=button]")) return true;
  if (!el.matches("a")) return false;
  const c = (el.className || "") + " " + (el.getAttribute("role") || "");
  return /btn|button|cta/i.test(c);
};
const ctaText = el => (el.value || el.textContent || "").trim().replace(/\s+/g, " ");
const VAGUE = /^(submit|click here|learn more|more|go|send|read more|continue|ok)$/i;

function analyze(html, type) {
  const doc = new DOMParser().parseFromString(html, "text/html");
  const body = doc.body, text = (body?.textContent || "").replace(/\s+/g, " ");
  const all = [...body.querySelectorAll("*")];
  const h1s = [...doc.querySelectorAll("h1")], ctas = all.filter(isCta);
  const firstCtaPos = ctas.length ? all.indexOf(ctas[0]) / all.length : 1;
  const forms = [...doc.querySelectorAll("form")];
  const fieldsIn = f => [...f.querySelectorAll("input, select, textarea")].filter(i => !/hidden|submit|button|image|reset/i.test(i.type || ""));
  const maxFields = forms.reduce((m, f) => Math.max(m, fieldsIn(f).length), 0);
  const unlabeled = forms.flatMap(fieldsIn).filter(i => !(i.id && doc.querySelector(`label[for="${CSS.escape(i.id)}"]`)) && !i.closest("label") && !i.getAttribute("aria-label") && !i.getAttribute("placeholder"));
  const imgs = [...doc.querySelectorAll("img")];
  const noAlt = imgs.filter(i => !i.hasAttribute("alt")), noSize = imgs.filter(i => !i.getAttribute("width") || !i.getAttribute("height"));
  const notLazy = imgs.slice(3).filter(i => i.getAttribute("loading") !== "lazy");
  const scripts = doc.querySelectorAll("script[src]").length;
  const navLinks = doc.querySelectorAll("nav a, header a").length;
  const title = doc.querySelector("title")?.textContent.trim() || "", desc = doc.querySelector('meta[name="description"]')?.content.trim() || "";
  const kb = Math.round(new Blob([html]).size / 1024);

  const C = []; // [group, status, title, detail, weight]
  const add = (g, ok, title, fix, w = 2, warn) => C.push([g, ok ? "good" : warn ? "warn" : "bad", title, ok ? "" : fix, w]);
  add("Clarity", h1s.length === 1, h1s.length === 1 ? "One clear H1 headline" : `${h1s.length} H1 headlines found`, h1s.length ? "Use a single H1 that states the main promise of the page." : "Add an H1 that says what you offer and who it's for.", 3);
  if (h1s.length) { const w = words(h1s[0].textContent); add("Clarity", w >= 3 && w <= 14, `Headline length: ${w} words`, "Aim for 4–12 words: specific enough to explain the offer, short enough to scan.", 2, true); }
  add("Clarity", title.length >= 20 && title.length <= 65, title ? `Title tag: ${title.length} characters` : "No title tag", "Write a 50–60 character title with the main keyword and benefit.", 1, true);
  add("Clarity", desc.length >= 70 && desc.length <= 170, desc ? `Meta description: ${desc.length} characters` : "No meta description", "Add a 120–160 character description that sells the click.", 1, true);
  add("Calls to action", ctas.length > 0, ctas.length ? `${ctas.length} call-to-action button${ctas.length > 1 ? "s" : ""} found` : "No call-to-action buttons found", "Add a clearly styled button for the main action (buy, book, get a quote).", 3);
  if (ctas.length) {
    add("Calls to action", firstCtaPos < .3, firstCtaPos < .3 ? "Primary CTA appears early on the page" : "First CTA appears late on the page", "Put the main call to action near the top, beside the headline, so visitors don't have to scroll to act.", 3);
    const vague = ctas.filter(c => VAGUE.test(ctaText(c)));
    add("Calls to action", !vague.length, vague.length ? `${vague.length} vague button label${vague.length > 1 ? "s" : ""}` : "Button labels are specific", `Replace generic labels like "${esc(ctaText(vague[0] || {}))}" with the outcome: "Get my free quote", "Start free trial".`, 2, true);
    if (words(text) > 600) add("Calls to action", ctas.length >= 2, ctas.length >= 2 ? "CTA repeated down the page" : "Long page with a single CTA", "Repeat the call to action after key sections so readers can act when they're convinced.", 2, true);
  }
  const trust = /testimonial|review|rated|stars?\b|★|trusted by|case stud|customers|clients/i.test(text);
  add("Trust", trust, trust ? "Social proof found (reviews, testimonials or clients)" : "No social proof found", "Add reviews, star ratings, client logos or a short case study near the CTA.", 3);
  const contact = !!doc.querySelector('a[href^="tel:"], a[href^="mailto:"]') || /\(\d{3}\)\s?\d{3}|\b\d{3}[-.\s]\d{3}[-.\s]\d{4}\b|@[a-z0-9-]+\.[a-z]{2,}/i.test(text);
  add("Trust", contact, contact ? "Contact details are visible" : "No phone number or email found", "Show a phone number or email. It reassures visitors that real people are behind the page.", 2, true);
  const risk = /guarantee|money.back|free returns|no (long-term )?contract|cancel any ?time|secure|privacy|free trial|risk.free/i.test(text);
  add("Trust", risk, risk ? "Risk reducers found (guarantee, returns, security)" : "No risk reducers found", "Address the fear of committing: guarantee, free returns, no contracts, secure checkout.", 2, true);
  if (forms.length) {
    add("Forms", maxFields <= 5, `Longest form has ${maxFields} field${maxFields === 1 ? "" : "s"}`, "Every extra field lowers completion. Ask only what you need now; collect the rest later.", 3, maxFields <= 8);
    add("Forms", !unlabeled.length, unlabeled.length ? `${unlabeled.length} form field${unlabeled.length > 1 ? "s" : ""} without a label` : "All form fields are labeled", "Give every field a visible label so people (and screen readers) know what to enter.", 1, true);
  } else if (type === "lead") add("Forms", false, "No form on a lead generation page", "Add a short form (name, email, one qualifying question) near the top.", 3);
  if (type === "product") {
    add("Page type", /[$€£]\s?\d/.test(text), /[$€£]\s?\d/.test(text) ? "Price is visible" : "No price found", "Show the price near the buy button. Hidden prices cause drop-off.", 3);
    add("Page type", ctas.some(c => /add to (cart|bag)|buy|order/i.test(ctaText(c))), "Buy / add to cart button", "Use an unmistakable 'Add to cart' or 'Buy now' button.", 3);
  }
  if (type === "landing" || type === "lead") add("Page type", navLinks <= 8, `${navLinks} navigation links`, "Landing pages convert better with fewer exits. Trim or remove the main navigation.", 1, true);
  add("Speed & mobile", !!doc.querySelector('meta[name="viewport"]'), doc.querySelector('meta[name="viewport"]') ? "Mobile viewport tag present" : "No mobile viewport tag", 'Add <meta name="viewport" content="width=device-width, initial-scale=1"> so the page scales on phones.', 3);
  add("Speed & mobile", !noAlt.length, noAlt.length ? `${noAlt.length} of ${imgs.length} images missing alt text` : "All images have alt text", "Describe each meaningful image in its alt attribute (use alt=\"\" for decorative ones).", 1, true);
  add("Speed & mobile", !noSize.length, noSize.length ? `${noSize.length} images without width/height` : "Images have dimensions set", "Set width and height on images to stop the layout jumping as they load.", 1, true);
  add("Speed & mobile", !notLazy.length, notLazy.length ? `${notLazy.length} below-the-fold images load eagerly` : "Images below the fold are lazy-loaded", 'Add loading="lazy" to images further down the page.', 1, true);
  add("Speed & mobile", scripts <= 15, `${scripts} external scripts`, "Remove unused tags and plugins; each script slows the first load.", 1, true);
  add("Speed & mobile", kb <= 300, `HTML size: ${kb} KB`, "Very large HTML usually means inline bloat from builders or plugins.", 1, true);

  const total = C.reduce((s, c) => s + c[4], 0), got = C.reduce((s, c) => s + (c[1] === "good" ? c[4] : c[1] === "warn" ? c[4] * .4 : 0), 0);
  return { score: Math.round(got / total * 100), checks: C };
}

function render(r) {
  const color = r.score >= 75 ? "#1f9d55" : r.score >= 50 ? "#d68a00" : "#d64545";
  const groups = [...new Set(r.checks.map(c => c[0]))];
  const fixes = r.checks.filter(c => c[1] !== "good").length;
  $("report").innerHTML = `<div class="score"><div class="ring" style="--p:${r.score};--c:${color}">${r.score}</div><p><b>Conversion readiness score</b><br>${fixes ? `${fixes} thing${fixes > 1 ? "s" : ""} to improve, biggest wins first in each group.` : "This page covers the conversion basics well."}</p></div>` +
    groups.map(g => `<div class="report-group"><h3>${g}</h3><ul class="checks">${r.checks.filter(c => c[0] === g).sort((a, b) => (a[1] === "good") - (b[1] === "good") || b[4] - a[4]).map(([, s, t, f]) => `<li class="check ${s}"><b>${t}</b>${f ? `<p>${f}</p>` : ""}</li>`).join("")}</ul></div>`).join("");
}
function run(html) {
  if (!html.trim()) return $("report").innerHTML = `<p class="verdict bad">Add an HTML file or paste the page source first.</p>`;
  render(analyze(html, $("ptype").value));
}
const DEMO = `<!doctype html><html><head><title>Acme</title></head><body>
<header><nav><a href="/">Home</a><a href="/about">About</a><a href="/services">Services</a><a href="/blog">Blog</a><a href="/careers">Careers</a><a href="/press">Press</a><a href="/faq">FAQ</a><a href="/partners">Partners</a><a href="/contact">Contact</a></nav></header>
<h1>Welcome</h1><p>We are a company that does many things for many people across many industries.</p>
<img src="hero.jpg"><img src="team.jpg"><img src="office.jpg"><img src="award.jpg">
<h2>Our story</h2><p>Founded years ago, we have grown steadily.</p>
<form><input type="text"><input type="email" placeholder="Email"><input type="tel"><input type="text" placeholder="Company"><input type="text" placeholder="Job title"><input type="text" placeholder="Budget"><select><option>Industry</option></select><button>Submit</button></form>
<script src="a.js"><\/script><script src="b.js"><\/script></body></html>`;
const fileInput = $("file"), drop = $("drop");
fileInput.addEventListener("change", () => { const f = fileInput.files[0]; if (f) f.text().then(t => { $("html").value = t; run(t); }); });
["dragenter", "dragover"].forEach(e => drop.addEventListener(e, ev => { ev.preventDefault(); drop.classList.add("drag"); }));
["dragleave", "drop"].forEach(e => drop.addEventListener(e, ev => { ev.preventDefault(); drop.classList.remove("drag"); }));
drop.addEventListener("drop", ev => { const f = ev.dataTransfer.files[0]; if (f) f.text().then(t => { $("html").value = t; run(t); }); });
$("go").addEventListener("click", () => run($("html").value));
$("demo").addEventListener("click", () => { $("html").value = DEMO; $("ptype").value = "lead"; run(DEMO); });''',
    sections=[
        ("What is CRO?", r'''
<p><strong>CRO (conversion rate optimization)</strong> is the practice of getting more of your existing visitors to take the action you want: buy, book, sign up or call. Doubling a page's conversion rate has the same effect on results as doubling its traffic, usually at a fraction of the cost.</p>'''),
        ("What the analyzer checks", r'''
<table>
  <tr><th>Area</th><th>Checks</th></tr>
  <tr><td><strong>Clarity</strong></td><td>One clear H1, headline length, title and meta description.</td></tr>
  <tr><td><strong>Calls to action</strong></td><td>Buttons present, an early primary CTA, specific labels, repeated CTAs on long pages.</td></tr>
  <tr><td><strong>Trust</strong></td><td>Reviews and testimonials, visible contact details, guarantees and risk reducers.</td></tr>
  <tr><td><strong>Forms</strong></td><td>Number of fields, labels on every field.</td></tr>
  <tr><td><strong>Page type</strong></td><td>Price and buy button on product pages; fewer navigation exits on landing pages.</td></tr>
  <tr><td><strong>Speed &amp; mobile</strong></td><td>Viewport tag, image alt text and dimensions, lazy loading, script count, page weight.</td></tr>
</table>
<p>Each check is weighted by its likely impact on conversions, and the score shows how many of the basics the page covers.</p>'''),
        ("How to use it", r'''
<ol>
  <li>Open the page in your browser, right-click and choose <strong>Save as → Webpage, HTML only</strong> (or <strong>View page source</strong> and copy everything).</li>
  <li>Drop the file or paste the code above and choose the page type.</li>
  <li>Work through the red items first, then the amber ones.</li>
</ol>
<p>Why not just enter a URL? Browsers block websites from reading other websites' code for security reasons, and this tool runs entirely in your browser so nothing you upload is sent anywhere.</p>'''),
        ("What an automated check can't tell you", r'''
<p>Code can't judge whether your offer is compelling, your copy speaks to the right person or your design builds confidence. For that you need analytics, session recordings and real tests. That's exactly what our <a href="../services.html#landing-pages">landing page and CRO work</a> covers.</p>'''),
        ("Why we built it", r'''
<p>Most landing pages we audit miss the same handful of basics. Checking them by hand is tedious; checking them with a script takes seconds and frees our reviews for the strategic questions.</p>'''),
    ],
    faqs=[
        ("Is my page's code uploaded anywhere?", "No. The HTML is analysed in your browser and never leaves your device."),
        ("Why might the score differ from what I see?", "Pages built with heavy JavaScript may load content after the HTML arrives. Saving the page from your browser after it has loaded captures the most complete version."),
        ("What's a good score?", "Above 75 means the page covers the basics. Even then, testing headlines, offers and layouts is where the bigger gains come from."),
    ],
    related=["serp-snippet-preview", "meta-title-description-generator", "ppc-roi-calculator"],
)

TOOLS = [UTM, SERP, SCHEMA, META_GEN, CRO]
