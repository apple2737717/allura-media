"""Case studies: one entry per project. Used by build_cases.py for the Case studies page cards and each detail page.

PLACEHOLDERS: every project here is sample content. The first three (Northwind, Lumen Studios, Halo Audio) match the
home page's Case studies cards; Parcel & Pine, Fieldstone Supply, Brightline Clinics and Ridgeway Outfitters were added
so every service has an example. Replace them with real projects before the site goes live. "results" is deliberately empty:
add real figures only (an empty list shows a short "results to be added" note instead of made-up numbers).

Fields
  slug          page file name: case-study-<slug>.html
  client        client / brand name
  type          project type, shown above the title
  colors        three colours for the gradient visual (base, glow 1, glow 2) until a real image is added
  summary       one line for the card and the page intro
  services      service titles exactly as in services.py (used for the filter and tags)
  brief         the overview: who the client is and what they asked for
  challenge     what made it hard
  approach      what the team did: list of (step title, one-line detail)
  deliverables  what was handed over: short list
  outcome       where the client ended up (no figures; put numbers in results)
  results       list of (figure, label) pairs, e.g. ("3.2x", "Return on ad spend"); leave empty until real
"""

CASES = [
    dict(
        slug="northwind", client="Northwind", type="Brand launch",
        colors=["#1d1033", "#6b2cff", "#ff5a7a"],
        summary="Positioning, identity and launch campaign for a new consumer brand.",
        services=["Performance Marketing", "Growth Marketing"],
        brief="Northwind is a new consumer brand going direct to customers online. The founders came to us before launch "
              "with a product they believed in and a short runway, and asked for one team to take them from a name to a "
              "brand people recognise and buy from.",
        challenge="The category is crowded and price-led, and Northwind had no audience, no content and no data to learn "
                  "from. The launch needed to explain why the brand was different in a few seconds, find the first buyers "
                  "quickly, and keep the budget on the channels that were working.",
        approach=[
            ("Positioning and messaging", "Workshops with the founders to define the first customer, the core promise and the three messages every asset would repeat."),
            ("Identity and launch creative", "A visual identity, product photography and a launch set of ads in every format the channels needed."),
            ("Paid launch on social and search", "Campaigns on Meta and Google with creative variations tested from week one and budget moved to the winners each week."),
            ("Always-on content", "A social calendar and email welcome flow so new followers and subscribers kept hearing from the brand after launch."),
            ("Weekly reporting", "One dashboard for spend, sales and creative performance, reviewed with the founders every week."),
        ],
        deliverables=["Brand positioning", "Visual identity", "Launch ad creative", "Paid social and search campaigns",
                      "Social content calendar", "Email welcome flow", "Performance dashboard"],
        outcome="Northwind launched with a clear position, a consistent look across every channel and a tested set of "
                "ads and messages to build on. The founders now run the content calendar in-house, with paid media and "
                "reporting continuing with our team.",
        results=[],
    ),
    dict(
        slug="lumen-studios", client="Lumen Studios", type="Original series",
        colors=["#2a0f12", "#ff5a7a", "#ffb547"],
        summary="Production and distribution of an original video series across social.",
        services=["Growth Marketing"],
        brief="Lumen Studios is an independent production company known for commissioned work. They wanted an original "
              "series of their own that showed what the studio could do, and asked us to help make it and get it seen "
              "beyond the people who already followed them.",
        challenge="Long-form video rarely travels on social on its own. The series had to work as full episodes for the "
                  "people who wanted them and as short, self-contained moments for everyone else, on a schedule a small "
                  "team could actually keep.",
        approach=[
            ("Series concept and format", "A repeatable episode format designed so every episode also produces strong short clips."),
            ("Production planning", "Shoot schedules, shot lists and a capture plan for vertical and horizontal versions in one session."),
            ("Platform-first edits", "Full episodes for YouTube plus vertical cut-downs for Instagram, TikTok and LinkedIn."),
            ("Distribution and community", "A publishing rhythm across platforms, with community management to reply and keep conversations going."),
            ("Learning loop", "A monthly review of what each platform rewarded, fed back into the next episodes' edits."),
        ],
        deliverables=["Series format", "Episode production plans", "Full-length episodes", "Short-form cut-downs",
                      "Publishing calendar", "Community management", "Monthly content review"],
        outcome="Lumen Studios has an ongoing original series, a library of clips for every platform and a production "
                "routine that turns each shoot into a full week of content. The format is now part of how they pitch "
                "new commissioned work.",
        results=[],
    ),
    dict(
        slug="halo-audio", client="Halo Audio", type="Creator campaign",
        colors=["#121c33", "#18d1c5", "#6b2cff"],
        summary="Creator partnerships and paid social built around a product launch.",
        services=["Performance Marketing", "Growth Marketing"],
        brief="Halo Audio makes consumer headphones. For the launch of a new model they wanted creators to drive the first "
              "wave of attention, and asked us to turn that attention into sales rather than just views.",
        challenge="Creator campaigns are easy to measure in views and hard to measure in revenue. Halo Audio needed creators "
                  "whose audiences actually buy headphones, content they could reuse in ads, and reporting that connected "
                  "both back to sales.",
        approach=[
            ("Creator sourcing", "A shortlist of creators in music, tech and everyday-carry chosen for audience fit, not follower count."),
            ("Partnerships and briefs", "Agreements, usage rights and creative briefs that kept each creator's voice while covering the key product points."),
            ("Paid social from creator content", "The best-performing creator posts turned into paid ads on Meta and TikTok, with budget following results."),
            ("Launch landing page", "A focused product page for creator and ad traffic, with codes and links that tracked each source."),
            ("Launch reporting", "Sales tied back to each creator and each ad, so the next launch starts from what worked."),
        ],
        deliverables=["Creator shortlist", "Creator partnerships and briefs", "Usage rights for paid ads",
                      "Paid social campaigns", "Launch landing page", "Attribution and launch report"],
        outcome="Halo Audio launched with a group of creators who fit the brand, a library of creator content cleared for "
                "ads, and reporting that shows which partners and ads drove sales, ready to reuse for the next product.",
        results=[],
    ),
    dict(
        slug="parcel-and-pine", client="Parcel & Pine", type="Marketing automation",
        colors=["#0f1f1a", "#2fbf8f", "#f2884b"],
        summary="AI-assisted lifecycle marketing that runs every week without a big in-house team.",
        services=["Agentic Marketing & Automation", "Performance Marketing"],
        brief="Parcel & Pine sells home goods online with a team of four. Email, ads and reporting were all done by hand, "
              "and the founders asked for a setup that kept customers hearing from them without taking over their week.",
        challenge="Every campaign started from a blank page, product data lived in three places, and nobody had time to "
                  "check what was working. The new setup had to save hours, not add another tool to babysit.",
        approach=[
            ("Process audit", "A map of every recurring marketing task, how long it took and which ones a system could take over."),
            ("Lifecycle flows", "Welcome, browse, cart, post-purchase and win-back flows built on the store's own product and order data."),
            ("AI-assisted drafting", "Agents that draft weekly emails and ad variations from the product catalogue for the team to review and approve."),
            ("Ad feed automation", "Product feeds and rules that keep shopping ads in line with stock and pricing."),
            ("Automated reporting", "A weekly summary that lands in the founders' inbox with what ran, what sold and what to look at next."),
        ],
        deliverables=["Marketing process map", "Lifecycle email flows", "AI drafting workflows with approval steps",
                      "Shopping feed rules", "Automated weekly report"],
        outcome="Parcel & Pine now runs a full lifecycle and paid programme with a small team. Drafts arrive ready to "
                "review, feeds stay current on their own, and the weekly report tells the founders where to spend time.",
        results=[],
    ),
    dict(
        slug="fieldstone-supply", client="Fieldstone Supply", type="Ecommerce rebuild",
        colors=["#1a1512", "#f2884b", "#ffd08a"],
        summary="A faster store and a clearer path from product page to checkout for a B2B supplier.",
        services=["Web & Ecommerce", "Marketing Analytics"],
        brief="Fieldstone Supply sells building materials to contractors and trade buyers. Their store was slow, hard to "
              "search and hid trade pricing behind phone calls, and they asked for a site their customers could actually order from.",
        challenge="Thousands of products, account-specific pricing and buyers ordering from phones on job sites. The rebuild "
                  "had to keep existing accounts working and could not lose search traffic the old site already had.",
        approach=[
            ("Customer interviews", "Calls with trade buyers and the sales team to find where ordering broke down."),
            ("Catalogue and search", "Cleaned product data, clearer categories and search that understands trade terms and part numbers."),
            ("Store rebuild", "A faster storefront with trade accounts, saved lists and quick reorder built for mobile."),
            ("SEO migration", "Redirects, structured data and page-by-page checks so existing rankings carried over."),
            ("Checkout tracking", "Analytics across the whole order path so drop-off points are visible after launch."),
        ],
        deliverables=["Buyer research summary", "Product data clean-up", "New storefront", "Trade account features",
                      "SEO migration plan", "Ecommerce analytics setup"],
        outcome="Fieldstone Supply has a store trade buyers can order from without calling in, a catalogue that is easier "
                "to search, and tracking that shows where to improve next.",
        results=[],
    ),
    dict(
        slug="brightline-clinics", client="Brightline Clinics", type="Analytics overhaul",
        colors=["#101a26", "#4aa3ff", "#f2884b"],
        summary="One source of truth for bookings and ad spend across a group of clinic locations.",
        services=["Marketing Analytics", "Performance Marketing"],
        brief="Brightline Clinics runs several locations, each with its own ads, booking links and spreadsheets. Leadership "
              "asked which locations and campaigns were bringing in patients, and nobody could answer with confidence.",
        challenge="Bookings happened across forms, phone calls and a third-party scheduler, and every location tracked them "
                  "differently. The new setup had to respect patient privacy while still connecting spend to bookings.",
        approach=[
            ("Tracking audit", "A review of every tag, form, call line and booking tool across the locations."),
            ("Privacy-first tracking plan", "One event plan for bookings and calls that keeps patient details out of ad platforms."),
            ("Implementation", "Server-side tagging, call tracking and booking events set up the same way at every location."),
            ("Campaign restructure", "Search and social campaigns reorganised by location so spend lines up with bookings."),
            ("Leadership dashboard", "A single view of spend, bookings and cost per booking by location and channel."),
        ],
        deliverables=["Tracking audit", "Measurement plan", "Server-side tagging", "Call tracking",
                      "Restructured campaigns", "Location dashboard"],
        outcome="Brightline Clinics can now see bookings by location and channel in one place, and budget decisions are "
                "made from the dashboard rather than from each location's spreadsheet.",
        results=[],
    ),
    dict(
        slug="ridgeway-outfitters", client="Ridgeway Outfitters", type="Content & SEO",
        colors=["#141a12", "#8fbf4a", "#f2884b"],
        summary="A content programme that brings outdoor shoppers in through search, not just ads.",
        services=["Growth Marketing", "Web & Ecommerce"],
        brief="Ridgeway Outfitters sells outdoor gear online and relied almost entirely on paid ads for new customers. They "
              "asked for a way to be found by people researching trips and gear before they were ready to buy.",
        challenge="Big retailers own the obvious product searches. Ridgeway needed topics where real expertise would stand "
                  "out, and a way to link that content to products without it reading like an ad.",
        approach=[
            ("Search research", "A map of the questions shoppers ask before a trip, grouped by activity and season."),
            ("Content plan", "Guides, gear lists and comparisons planned around those questions and the store's own range."),
            ("Expert content", "Articles written with the store's staff, who use the gear, and reviewed for accuracy."),
            ("On-site improvements", "Collection pages, internal links and page speed work so content and products support each other."),
            ("Monthly reporting", "Organic traffic, rankings and assisted sales reviewed monthly to steer the next topics."),
        ],
        deliverables=["Search research", "Editorial calendar", "Guides and gear lists", "Collection page updates",
                      "Internal linking", "Monthly SEO report"],
        outcome="Ridgeway Outfitters has a growing library of guides that brings shoppers in through search and points "
                "them to the right products, with a monthly routine to keep it going.",
        results=[],
    ),
]
