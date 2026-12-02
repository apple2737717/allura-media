"""Case studies: one entry per project. Used by build_cases.py for the Case studies page cards and each detail page.

PLACEHOLDERS: these three projects (Northwind, Lumen Studios, Halo Audio) are sample content that matches the home
page's Case studies cards. Replace them with real projects before the site goes live. "results" is deliberately empty:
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
]
