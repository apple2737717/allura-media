"""Service sections: the single source for the home page index, services.html, the navbar menu
and the per-section pages (services/<page>.html). build_tools.py writes the menu.js copy.

Fields used on every page: key (anchor on services.html), page (file name), title, short, num, intro, items,
plus an optional detail (a short line shown under the title in the navbar dropdown).
img is the hero photo on the section page (same photo as the service's slide on the home page).
Fields used only on the section page: title_tag, meta, lead, outcomes, fit, faqs, tools.
"""

SECTIONS = [
    dict(
        key="agentic", img="hero-street.webp", page="agentic-marketing-automation", title="Agentic Marketing & Automation", short="Agentic & Automation", num="01",
        intro="AI agents, automated workflows, CRM and lead automation, and AI content pipelines that take the repetitive work off your team, with people in control.",
        items=[
            dict(slug="ai-marketing-agents", name="AI marketing agents", blurb="Agents that research audiences, draft and test campaign variations and adjust budgets, with a person approving what goes live."),
            dict(slug="workflow-automation", name="Workflow automation", blurb="Multi-step workflows in Zapier, Make or n8n that move data between your tools and trigger the next action without anyone copying and pasting."),
            dict(slug="crm-lead-automation", name="CRM & lead automation", blurb="Lead scoring, routing and nurture sequences built in HubSpot, Klaviyo or the CRM you already use, so no lead waits for a reply."),
            dict(slug="ai-content-operations", name="AI content operations", blurb="Brand-trained AI pipelines that turn one brief into on-brand ads, emails and posts, reviewed before anything publishes."),
            dict(slug="ai-integrations", name="Custom AI tools & integrations", blurb="AI assistants and internal tools connected to your data and systems through their APIs, built for one job and tested before rollout."),
            dict(slug="automated-reporting", name="Automated reporting & alerts", blurb="Reports and alerts that pull spend, leads and revenue together and flag what changed, so nobody builds reports by hand."),
        ],
        title_tag="Agentic Marketing & Automation Agency | Allura Media",
        meta="Agentic marketing and automation from Allura Media: AI marketing agents, automated workflows, CRM and lead automation, and AI content operations.",
        lead="AI agents and automated workflows that handle the repetitive work, so campaigns launch faster, leads never wait and your team spends its time on decisions.",
        outcomes=[
            "Leads scored, routed and followed up in minutes, not days.",
            "Campaign variations drafted, tested and reported on by agents, with a person signing off.",
            "Hours of manual reporting, data entry and hand-offs between tools handed to automation.",
        ],
        fit="Teams with more leads, channels and data than people to manage them, or who want to use AI agents without putting their brand at risk.",
        signals=[
            'Leads wait days for a follow-up.',
            'Your team spends hours copying data between tools.',
            "You know AI agents could help but don't know where to start safely.",
        ],
        faqs=[
            ("What is agentic marketing?", "Using AI agents that can plan and carry out multi-step marketing tasks, like researching an audience, drafting ad variations and adjusting budgets, rather than only answering prompts. We set clear limits and keep a person approving anything that goes live."),
            ("What's the difference between an AI agent and an automated workflow?", "A workflow follows fixed steps you define: when a form is filled, score the lead and send it to sales. An agent decides some of the steps itself within limits you set. Most setups use both: workflows for predictable work, agents where judgement helps."),
            ("Will AI replace our marketing team?", "No. Automation takes over the repetitive work so your team can spend more time on strategy, creative and customers."),
            ("Which tools do you work with?", "HubSpot, Klaviyo, Zapier, Make, n8n, GA4 and the major ad platforms, plus AI models connected through their APIs. Where we can, we build on the tools you already have."),
        ],
        tools=["utm-builder", "meta-ads-audit", "mer-calculator"],
    ),
    dict(
        key="performance", img="slide-growth.webp", page="performance-marketing", title="Performance Marketing", short="Performance", num="02",
        intro="Paid media planned, bought and optimized against revenue, not vanity metrics.",
        items=[
            dict(slug="paid-search", name="Paid search (Google Ads)", blurb="Keyword strategy, ad copy testing and bid management that capture high-intent demand on Google."),
            dict(slug="paid-social", name="Paid social (Meta & LinkedIn)", blurb="Audience, creative and bidding tuned per platform: Meta for consumer reach, LinkedIn for B2B."),
            dict(slug="paid-media", name="Paid media buying", blurb="Full-funnel media plans across search, social, display and video, with budgets set by channel ROI."),
            dict(slug="roas-ctr", name="ROAS & CTR optimization", blurb="Return-on-ad-spend targets set from your margins, plus click-through testing on ads and creative until the winner is clear."),
            dict(slug="campaigns", name="Campaign strategy & launches", blurb="Launches and seasonal pushes, from concept to reporting, coordinated across every channel."),
        ],
        title_tag="Performance Marketing Agency: Paid Search & Social | Allura Media",
        meta="Performance marketing from Allura Media: Google Ads, Meta and LinkedIn ads, media buying and ROAS optimization, all planned around your margins.",
        lead="Paid search, paid social and media buying run by one team, with every budget decision tied to profit rather than platform-reported clicks.",
        outcomes=[
            "ROAS and CPA targets set from your real margins before a dollar is spent.",
            "Weekly reporting in plain language: what we changed, why, and what it did.",
            "Budget moved between channels based on blended results, not each platform's own claims.",
        ],
        fit="Brands already spending on ads that want more profit from the same budget, and brands ready to scale paid acquisition without losing control of costs.",
        signals=[
            "You're spending on ads but can't say which campaigns are profitable.",
            "Your ROAS looks fine in-platform but revenue isn't following.",
            'You want to scale spend without your cost per customer climbing.',
        ],
        faqs=[
            ("Which ad platforms do you manage?", "Google Ads (search, shopping, Performance Max and YouTube), Meta (Facebook and Instagram) and LinkedIn, plus display and video buying where it fits the plan."),
            ("How do you measure success?", "Against profit-based targets: break-even and target ROAS from your margins, cost per acquisition, and blended MER across every channel."),
            ("Is there a minimum ad budget?", "No fixed minimum. We'll tell you honestly if a budget is too small to learn from, and how to use it best."),
        ],
        tools=["roas-calculator", "ppc-roi-calculator", "google-ads-budget-calculator", "meta-ads-audit"],
    ),
    dict(
        key="growth", img="slide-prosales.webp", page="growth-marketing", title="Growth Marketing", short="Growth Marketing", num="03",
        intro="SEO, content and email that build demand you own, plus experiments that turn more of it into revenue.",
        items=[
            dict(slug="seo-aeo-geo", name="SEO, AEO & GEO", blurb="Search, answer-engine and generative-engine optimization so you show up in Google and in AI answers."),
            dict(slug="technical-seo", name="Technical SEO & Core Web Vitals", blurb="Crawling, indexing, structured data and page-speed fixes that get pages found and loading in under a second."),
            dict(slug="content-marketing", name="Content marketing", blurb="Editorial, blog and thought-leadership content planned around what your customers search for."),
            dict(slug="email-marketing", name="Email marketing & lifecycle", blurb="Lifecycle flows, newsletters and segmentation that turn subscribers into repeat buyers."),
            dict(slug="growth-experiments", name="Growth experiments", blurb="Funnel experiments across acquisition, activation and retention, prioritized by expected impact."),
        ],
        title_tag="Growth Marketing: SEO, AEO, GEO, Content & Email | Allura Media",
        meta="Growth marketing from Allura Media: SEO, answer-engine and generative-engine optimization, technical SEO, content marketing, email and funnel experiments.",
        lead="Search, content and email that compound over time, so every new customer costs less than the last.",
        outcomes=[
            "Technical SEO fixed first, then content built around what your customers search.",
            "Pages structured so Google and AI assistants can understand and cite them.",
            "Email flows that turn first-time buyers into repeat customers automatically.",
        ],
        fit="Brands that rely heavily on paid ads and want organic search and owned channels to carry more of the load.",
        signals=[
            'Most of your revenue depends on paid ads.',
            'Competitors outrank you for the searches that matter.',
            "Your pages don't show up in AI answers or rich results.",
        ],
        faqs=[
            ("What are AEO and GEO?", "Answer-engine optimization (AEO) and generative-engine optimization (GEO) make your content easy for AI tools and answer boxes to understand, trust and cite."),
            ("How long does SEO take to work?", "Technical fixes can help within weeks; content and authority usually take three to six months to show meaningful growth."),
            ("Do you create the content or just plan it?", "Both. Our team plans and writes content, and works with your team where that's a better fit."),
            ("Which email platforms do you work with?", "Klaviyo, Mailchimp, HubSpot and most other major platforms. We'll work in the tools you already have."),
        ],
        tools=["serp-snippet-preview", "meta-title-description-generator", "schema-markup-generator", "utm-builder"],
    ),
    dict(
        key="web", img="slide-capital.webp", page="web-ecommerce", title="Web & Ecommerce", short="Web & Ecommerce", num="04",
        intro="Sites and stores that are fast, easy to update and built to convert.",
        items=[
            dict(slug="website-design", name="Website design & development", blurb="Strategy, design and build of marketing sites your team can update without a developer."),
            dict(slug="landing-pages", name="Landing pages", blurb="Campaign pages built to launch fast, A/B test and convert paid traffic."),
            dict(slug="ui", name="UI design", blurb="Interface design systems and product UI with clear, consistent patterns."),
            dict(slug="shopify", name="Shopify", blurb="Shopify storefronts, themes and apps, from first launch to replatforming."),
            dict(slug="wordpress", name="WordPress", blurb="Custom WordPress themes and blocks, plus ongoing maintenance without plugin bloat."),
            dict(slug="ecommerce", name="Ecommerce", blurb="Product pages, checkout and merchandising tuned for conversion rate and average order value."),
        ],
        title_tag="Web Design, Shopify & Ecommerce Development | Allura Media",
        meta="Web and ecommerce from Allura Media: website design and development, landing pages, UI design, Shopify, WordPress and conversion-focused ecommerce builds.",
        lead="Websites, stores and landing pages designed to convert the traffic marketing sends them, and simple for your team to run.",
        outcomes=[
            "A fast, mobile-first site your team can update without waiting on developers.",
            "Landing pages ready to test with every new campaign.",
            "Product and checkout pages tuned to lift conversion rate and order value.",
        ],
        fit="Brands outgrowing a template site, replatforming to Shopify or WordPress, or sending paid traffic to pages that don't convert.",
        signals=[
            'Your site is slow, hard to update or looks dated.',
            "Paid traffic lands on pages that don't convert.",
            "You're moving to Shopify or WordPress, or rebuilding your store.",
        ],
        faqs=[
            ("Shopify or WordPress?", "Shopify for most product-led ecommerce; WordPress for content-heavy marketing sites. We'll recommend based on your catalog, team and integrations."),
            ("Can you improve our existing site instead of rebuilding?", "Often, yes. We start with a conversion and speed audit and only recommend a rebuild when fixes won't get you there."),
        ],
        tools=["cro-page-analyzer", "schema-markup-generator", "serp-snippet-preview"],
    ),
    dict(
        key="analytics", img="slide-skyline.webp", page="marketing-analytics", title="Marketing Analytics", short="Marketing Analytics", num="05",
        intro="Tracking you can trust and reporting that shows which channels actually drive revenue.",
        items=[
            dict(slug="analytics-site-tracking", name="Analytics & site tracking", blurb="GA4, Google Tag Manager and server-side tracking set up so every visit and conversion is recorded correctly."),
            dict(slug="conversion-tracking", name="Conversion tracking", blurb="Meta Conversions API, Google enhanced conversions and offline conversions from your CRM, so ad platforms optimize on real results."),
            dict(slug="attribution-measurement", name="Attribution & measurement", blurb="Blended MER, channel contribution and holdout tests that show what each channel adds, not just what it claims."),
            dict(slug="dashboards-kpis", name="Dashboards & KPI reporting", blurb="One agreed set of KPIs in a dashboard everyone uses, from spend through to revenue and margin."),
        ],
        title_tag="Marketing Analytics: GA4, Tracking & Attribution | Allura Media",
        meta="Marketing analytics from Allura Media: GA4 and server-side tracking, conversion tracking, attribution and measurement, and KPI dashboards you can trust.",
        lead="Clean tracking, honest attribution and one set of numbers, so every marketing decision is made on data you trust.",
        outcomes=[
            "Analytics and conversion tracking audited and fixed, so every channel's results can be trusted.",
            "Ad platforms fed accurate conversion data, so their bidding optimizes on real revenue.",
            "One dashboard and one set of KPIs the whole team agrees on.",
        ],
        fit="Teams who don't trust their analytics numbers, can't tell which channels are working, or are about to scale spend.",
        signals=[
            'Reports from different tools never agree.',
            "You can't say which channel brought in last month's customers.",
            'Ad platforms each claim credit for the same sale.',
        ],
        faqs=[
            ("Which analytics tools do you work with?", "GA4, Google Tag Manager, server-side tagging, Looker Studio and the reporting built into HubSpot, Shopify and the major ad platforms."),
            ("Do we need server-side tracking?", "Not always. It helps when browser tracking is losing a meaningful share of conversions or when you're sending conversion data back to ad platforms. We'll check before recommending it."),
        ],
        tools=["mer-calculator", "roas-calculator", "utm-builder", "ctr-cpc-calculator"],
    ),
]
