"""Service sections: the single source for the home page index, services.html, the navbar menu
and the per-section pages (services/<page>.html). build_tools.py writes the menu.js copy.

Fields used on every page: key (anchor on services.html), page (file name), title, short, num, intro, items.
Fields used only on the section page: title_tag, meta, lead, outcomes, fit, faqs, tools.
"""

SECTIONS = [
    dict(
        key="performance", page="performance-marketing", title="Performance Marketing", short="Performance", num="01",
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
        key="content-growth", page="content-growth", title="Content & Growth", short="Content & Growth", num="02",
        intro="Owned channels that build an audience you don't have to rent.",
        items=[
            dict(slug="social-media", name="Social media management", blurb="Always-on organic social: content calendars, community management and creator partnerships."),
            dict(slug="email-marketing", name="Email marketing & automation", blurb="Lifecycle flows, newsletters and segmentation that turn subscribers into repeat buyers."),
            dict(slug="content-marketing", name="Content marketing", blurb="Editorial, blog and thought-leadership content that earns attention and search traffic."),
            dict(slug="growth-marketing", name="Growth marketing", blurb="Funnel experiments across acquisition, activation and retention, prioritized by impact."),
        ],
        title_tag="Content, Social & Email Marketing Services | Allura Media",
        meta="Content and growth marketing from Allura Media: social media management, email automation, content marketing and growth experiments that build owned audiences.",
        lead="Social, email and content that compound over time, so every new customer costs less than the last.",
        outcomes=[
            "A content calendar tied to what your customers search for and share.",
            "Email flows that turn first-time buyers into repeat customers automatically.",
            "A steady test-and-learn program across your funnel, ranked by expected impact.",
        ],
        fit="Brands that rely heavily on paid ads and want owned channels to carry more of the load, or that have an audience but aren't turning it into revenue.",
        signals=[
            'Most of your revenue depends on paid ads.',
            'You have an email list or followers but they rarely buy.',
            'Content gets made, but nobody can say what it achieves.',
        ],
        faqs=[
            ("Do you create the content or just plan it?", "Both. Our team plans, writes and produces content, and works with your team or creators where that's a better fit."),
            ("Which email platforms do you work with?", "Klaviyo, Mailchimp, HubSpot and most other major platforms. We'll work in the tools you already have."),
        ],
        tools=["utm-builder", "mer-calculator", "meta-title-description-generator"],
    ),
    dict(
        key="automation", page="marketing-automation", title="Marketing Automation & AI", short="Automation & AI", num="03",
        intro="Automation and AI agents that take the repetitive work off your team, with people in control.",
        items=[
            dict(slug="agentic-marketing", name="Agentic marketing", blurb="AI agents that research audiences, draft and test campaign variations and adjust budgets, with a person approving what goes live."),
            dict(slug="automation-workflows", name="Marketing automation workflows", blurb="Lead scoring, routing and nurture sequences built in HubSpot, Klaviyo or the tools you already use."),
            dict(slug="ai-content-operations", name="AI content operations", blurb="Brand-trained AI pipelines that turn one brief into on-brand ads, emails and posts, reviewed before anything publishes."),
            dict(slug="automated-reporting", name="Automated reporting & alerts", blurb="Dashboards and alerts that pull spend, leads and revenue together and flag what changed, so nobody builds reports by hand."),
        ],
        title_tag="Marketing Automation & Agentic AI Marketing | Allura Media",
        meta="Marketing automation and agentic AI from Allura Media: AI marketing agents, lead scoring and nurture workflows, AI content operations and automated reporting.",
        lead="Automation and AI agents that handle the repetitive work, so campaigns launch faster, leads never wait and your team spends its time on decisions.",
        outcomes=[
            "Leads scored, routed and followed up in minutes, not days.",
            "Campaign variations drafted, tested and reported on automatically.",
            "Hours of manual reporting and data entry handed to automation.",
        ],
        fit="Teams with more leads, channels and data than people to manage them, or who want to use AI without putting their brand at risk.",
        signals=[
            'Leads wait days for a follow-up.',
            'Your team spends hours copying data between tools.',
            "You know AI could help but don't know where to start safely.",
        ],
        faqs=[
            ("What is agentic marketing?", "Using AI agents that can plan and carry out multi-step marketing tasks, like researching an audience, drafting ad variations and adjusting budgets, rather than only answering prompts. We set clear limits and keep a person approving anything that goes live."),
            ("Will AI replace our marketing team?", "No. Automation takes over the repetitive work so your team can spend more time on strategy, creative and customers."),
            ("Which tools do you work with?", "HubSpot, Klaviyo, Zapier, Make, GA4 and the major ad platforms, plus AI models connected through their APIs. Where we can, we build on the tools you already have."),
        ],
        tools=["utm-builder", "meta-ads-audit", "mer-calculator"],
    ),
    dict(
        key="web", page="web-ecommerce", title="Web & Ecommerce", short="Web & Ecommerce", num="04",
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
        key="search-analytics", page="search-analytics", title="Search & Analytics", short="Search & Analytics", num="05",
        intro="Get found, load fast, and measure what actually drives revenue.",
        items=[
            dict(slug="seo-aeo-geo", name="SEO, AEO & GEO", blurb="Search, answer-engine and generative-engine optimization so you show up in Google and in AI answers."),
            dict(slug="site-speed", name="Site speed & Core Web Vitals", blurb="Performance audits and fixes that get pages loading in under a second."),
            dict(slug="analytics-site-tracking", name="Analytics & site tracking", blurb="GA4, tag management, server-side tracking and dashboards you can trust."),
        ],
        title_tag="SEO, AEO, GEO & Analytics Services | Allura Media",
        meta="Search and analytics from Allura Media: SEO, answer-engine and generative-engine optimization, Core Web Vitals and GA4 tracking you can trust.",
        lead="Show up where people search, in Google and in AI answers, on a fast site with tracking accurate enough to make decisions on.",
        outcomes=[
            "Technical SEO fixed first, then content built around what your customers search.",
            "Pages structured so AI assistants can understand and cite them.",
            "Clean analytics and tracking, so every channel's results can be trusted.",
        ],
        fit="Brands with little organic traffic, sites that are slow, or teams who don't trust their analytics numbers.",
        signals=[
            'Competitors outrank you for the searches that matter.',
            "Your pages don't show up in AI answers or rich results.",
            'Reports from different tools never agree.',
        ],
        faqs=[
            ("What are AEO and GEO?", "Answer-engine optimization (AEO) and generative-engine optimization (GEO) make your content easy for AI tools and answer boxes to understand, trust and cite."),
            ("How long does SEO take to work?", "Technical fixes can help within weeks; content and authority usually take three to six months to show meaningful growth."),
        ],
        tools=["serp-snippet-preview", "schema-markup-generator", "meta-title-description-generator", "utm-builder"],
    ),
]
