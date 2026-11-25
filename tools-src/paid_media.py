"""Paid media + measurement tools: content, widget markup and logic for each tool page.

Each tool is a dict used by build_tools.py:
  slug, name, category, short (card text), title (<title>), meta (meta description), h1, lead,
  widget (HTML inside the tool panel), script (JS run after tool-common.js),
  sections [(h2, html)], faqs [(question, answer)], related [slugs]
"""

ROAS = dict(
    slug="roas-calculator",
    name="ROAS calculator",
    category="Paid media",
    short="Return on ad spend, your break-even ROAS and profit after ads, from three numbers.",
    title="ROAS Calculator & Break-Even ROAS | Allura Media",
    meta="Free ROAS calculator. Enter ad revenue, ad spend and gross margin to get your return on ad spend, break-even ROAS and profit after ad costs.",
    h1="ROAS calculator",
    lead="Work out your return on ad spend, the ROAS you need just to break even at your margin, and what's actually left after ads.",
    widget=r'''
<div class="cols">
  <div>
    <h3>Your numbers</h3>
    <div class="fields">
      <label>Revenue from ads<span class="affix" data-affix="$"><input type="number" min="0" step="any" id="rev" value="25000" inputmode="decimal"></span></label>
      <label>Ad spend<span class="affix" data-affix="$"><input type="number" min="0" step="any" id="spend" value="6000" inputmode="decimal"></span></label>
      <label>Gross margin<span class="affix pct" data-affix="%"><input type="number" min="0" max="100" step="any" id="margin" value="45" inputmode="decimal"></span><span class="hint">Revenue minus cost of goods, as a % of revenue.</span></label>
    </div>
  </div>
  <div>
    <h3>Results</h3>
    <div class="results">
      <div class="stat"><small>ROAS</small><strong id="roas">–</strong></div>
      <div class="stat"><small>Break-even ROAS</small><strong id="be">–</strong></div>
      <div class="stat"><small>Profit after ad spend</small><strong id="profit">–</strong></div>
      <div class="stat accent"><small>Ad spend as % of revenue</small><strong id="share">–</strong></div>
    </div>
    <p class="verdict" id="verdict"></p>
  </div>
</div>''',
    script=r'''
bind(["rev", "spend", "margin"], () => {
  const rev = num("rev"), spend = num("spend"), m = num("margin") / 100;
  const roas = spend > 0 ? rev / spend : NaN, be = m > 0 ? 1 / m : NaN;
  $("roas").textContent = times(roas);
  $("be").textContent = times(be);
  $("profit").textContent = money(rev * m - spend);
  $("share").textContent = pct(rev > 0 ? spend / rev * 100 : NaN);
  if (!Number.isFinite(roas) || !Number.isFinite(be)) verdict("verdict", "", "Enter ad spend and margin to compare.");
  else if (roas >= be) verdict("verdict", "good", `Profitable: your ROAS is ${times(roas - be)} above break-even, so ads are paying for themselves and their products.`);
  else verdict("verdict", "bad", `Losing money on ads: at a ${pct(m * 100)} margin you need at least ${times(be)} to break even.`);
});''',
    sections=[
        ("What is ROAS?", r'''
<p><strong>ROAS (return on ad spend)</strong> tells you how much revenue each dollar of advertising brings back. A ROAS of 4× means every $1 spent on ads returned $4 in sales. It's the headline number in Google Ads, Meta Ads Manager and most ecommerce dashboards.</p>
<p>The catch: ROAS measures <em>revenue</em>, not profit. A 3× ROAS can be excellent for a high-margin brand and a slow leak for a low-margin one. That's why this calculator also gives you your <strong>break-even ROAS</strong>.</p>'''),
        ("How ROAS and break-even ROAS are calculated", r'''
<div class="formula">ROAS = revenue from ads ÷ ad spend<br>Break-even ROAS = 1 ÷ gross margin<br>Profit after ad spend = revenue × gross margin − ad spend</div>
<p>Example: $25,000 of revenue on $6,000 of spend is a <strong>4.17× ROAS</strong>. At a 45% gross margin you keep $11,250 before ads, so you need at least <strong>2.22×</strong> (1 ÷ 0.45) to cover the ad cost. Anything above that is profit before overhead.</p>'''),
        ("How to use this calculator", r'''
<ol>
  <li>Pull <strong>revenue attributed to ads</strong> and <strong>ad spend</strong> for the same date range from your ad platform or analytics.</li>
  <li>Enter your <strong>gross margin</strong>: what's left of revenue after the cost of the product (and shipping, if you pay it).</li>
  <li>Compare your ROAS with the break-even figure. Above it, scale carefully; below it, fix targeting, creative or offer before adding budget.</li>
</ol>'''),
        ("What's a good ROAS?", r'''
<p>There's no universal "good" ROAS: it depends entirely on margin. As a rough guide:</p>
<table>
  <tr><th>Gross margin</th><th>Break-even ROAS</th><th>Healthy target</th></tr>
  <tr><td>25%</td><td>4.0×</td><td>5×+</td></tr>
  <tr><td>40%</td><td>2.5×</td><td>3.5×+</td></tr>
  <tr><td>60%</td><td>1.67×</td><td>2.5×+</td></tr>
  <tr><td>80%</td><td>1.25×</td><td>2×+</td></tr>
</table>
<p>Leave headroom above break-even for overhead, returns and the fact that platform attribution tends to over-credit itself.</p>'''),
        ("Why we built it", r'''
<p>We set ROAS targets from margins for every paid account we run. Too many teams chase a platform's default "good ROAS" without knowing whether it covers their costs. This is the same two-line check we do before any budget call, packaged so anyone can run it.</p>'''),
    ],
    faqs=[
        ("Is ROAS the same as ROI?", "No. ROAS divides revenue by ad spend. ROI divides profit by total investment, so it accounts for product costs, fees and other expenses. Use our PPC ROI calculator for the full picture."),
        ("Should I use platform ROAS or analytics ROAS?", "Use the same source consistently. Ad platforms usually report higher numbers because of view-through and longer attribution windows; analytics tools are usually more conservative. Comparing blended numbers (see the MER calculator) helps keep both honest."),
        ("What margin should I enter?", "Gross margin: revenue minus the direct cost of what you sold (product, packaging, payment fees, and shipping if you cover it), divided by revenue."),
        ("Does this tool store my data?", "No. Everything is calculated in your browser and nothing is sent anywhere."),
    ],
    related=["ppc-roi-calculator", "mer-calculator", "google-ads-budget-calculator"],
)

PPC_ROI = dict(
    slug="ppc-roi-calculator",
    name="PPC ROI calculator",
    category="Paid media",
    short="See whether your pay-per-click campaigns are profitable once product costs and fees are counted.",
    title="PPC ROI Calculator: Is Paid Search Profitable? | Allura Media",
    meta="Free PPC ROI calculator. Enter ad spend, conversions, order value, margin and fees to see net profit, ROI, ROAS, cost per acquisition and break-even CPA.",
    h1="PPC ROI calculator",
    lead="ROAS tells you about revenue. This tells you about profit: what your pay-per-click campaigns actually earn after product costs, agency fees and tools.",
    widget=r'''
<div class="cols">
  <div>
    <h3>Campaign numbers</h3>
    <div class="fields">
      <label>Ad spend<span class="affix" data-affix="$"><input type="number" min="0" step="any" id="spend" value="5000" inputmode="decimal"></span></label>
      <label>Conversions<input type="number" min="0" step="1" id="conv" value="120" inputmode="numeric"></label>
      <label>Average order / conversion value<span class="affix" data-affix="$"><input type="number" min="0" step="any" id="aov" value="90" inputmode="decimal"></span></label>
      <label>Gross margin<span class="affix pct" data-affix="%"><input type="number" min="0" max="100" step="any" id="margin" value="40" inputmode="decimal"></span></label>
      <label class="wide">Management fees &amp; other costs<span class="affix" data-affix="$"><input type="number" min="0" step="any" id="fees" value="1000" inputmode="decimal"></span><span class="hint">Agency or freelancer fees, tools, landing page costs for the same period. Leave 0 if none.</span></label>
    </div>
  </div>
  <div>
    <h3>Results</h3>
    <div class="results">
      <div class="stat"><small>Net profit</small><strong id="net">–</strong></div>
      <div class="stat"><small>ROI</small><strong id="roi">–</strong></div>
      <div class="stat"><small>Revenue</small><strong id="revOut">–</strong></div>
      <div class="stat"><small>ROAS</small><strong id="roas">–</strong></div>
      <div class="stat accent"><small>Cost per conversion</small><strong id="cpa">–</strong></div>
      <div class="stat accent"><small>Break-even CPA</small><strong id="beCpa">–</strong></div>
    </div>
    <p class="verdict" id="verdict"></p>
  </div>
</div>''',
    script=r'''
bind(["spend", "conv", "aov", "margin", "fees"], () => {
  const spend = num("spend"), conv = num("conv"), aov = num("aov"), m = num("margin") / 100, fees = num("fees");
  const rev = conv * aov, gross = rev * m, cost = spend + fees, net = gross - cost;
  const roi = cost > 0 ? net / cost * 100 : NaN;
  const cpa = conv > 0 ? spend / conv : NaN;
  const beCpa = aov * m - (conv > 0 ? fees / conv : 0);
  $("net").textContent = money(net);
  $("roi").textContent = pct(roi);
  $("revOut").textContent = money(rev);
  $("roas").textContent = times(spend > 0 ? rev / spend : NaN);
  $("cpa").textContent = money(cpa);
  $("beCpa").textContent = money(beCpa);
  if (!Number.isFinite(roi)) verdict("verdict", "", "Enter your spend to see ROI.");
  else if (net >= 0) verdict("verdict", "good", `Profitable: every $1 invested returns $${(1 + roi / 100).toFixed(2)}. You can pay up to ${money(beCpa)} per conversion before losing money.`);
  else verdict("verdict", "bad", `Losing ${money(-net)}. Your cost per conversion (${money(cpa)}) needs to drop below ${money(beCpa)}, or order value / margin needs to rise.`);
});''',
    sections=[
        ("What is PPC ROI?", r'''
<p><strong>PPC ROI (return on investment)</strong> measures the profit your pay-per-click advertising produces compared with everything it costs. Unlike ROAS, it subtracts the cost of the products you sold and the costs of running the campaigns, such as agency fees, software and landing pages.</p>
<p>It answers the question that matters to the business: <em>"If we spent $6,000 on paid search last month, how much richer are we?"</em></p>'''),
        ("How PPC ROI is calculated", r'''
<div class="formula">Revenue = conversions × average order value<br>Net profit = revenue × gross margin − ad spend − fees<br>ROI = net profit ÷ (ad spend + fees) × 100<br>Break-even CPA = order value × margin − fees per conversion</div>
<p>Example: 120 conversions at $90 is $10,800 of revenue. At a 40% margin that's $4,320 of gross profit. Subtract $5,000 of ad spend and $1,000 of fees and you're at <strong>−$1,680</strong>: a negative ROI even though the ROAS (2.16×) looks reasonable on a dashboard.</p>'''),
        ("How to read the results", r'''
<ul>
  <li><strong>ROI above 0%</strong>: the campaign is creating profit. Higher is better, but very high ROI on a small budget often means there's room to scale.</li>
  <li><strong>ROI below 0%</strong>: you're buying revenue at a loss. That can be deliberate (new customers with high lifetime value) but should be a decision, not a surprise.</li>
  <li><strong>Break-even CPA</strong> is the most you can pay for a conversion before losing money. Use it as a hard ceiling for target CPA bidding.</li>
</ul>'''),
        ("Why we built it", r'''
<p>Ad platforms report ROAS because it's flattering and easy to measure. Clients sign off budgets on profit. We use this calculation in every monthly report so the conversation is about money the business keeps, not just revenue the platform claims.</p>'''),
    ],
    faqs=[
        ("Should repeat purchases count?", "This calculator looks at a single period. If customers reliably buy again, compare your break-even CPA with customer lifetime value (margin × expected orders) instead of a single order."),
        ("What counts as a conversion?", "Whatever creates value: a purchase for ecommerce, or a qualified lead for lead generation. For leads, enter the average value of a lead (deal value × close rate)."),
        ("Why is my ROI negative when ROAS looks fine?", "ROAS ignores product costs and fees. A 2× ROAS on a 40% margin means ads cost more than the gross profit they generated."),
    ],
    related=["roas-calculator", "google-ads-budget-calculator", "mer-calculator"],
)

ADS_BUDGET = dict(
    slug="google-ads-budget-calculator",
    name="Google Ads budget calculator",
    category="Paid media",
    short="Work back from a revenue or lead goal to the clicks, budget and max CPC you need.",
    title="Google Ads Budget Calculator | Allura Media",
    meta="Free Google Ads budget calculator. Work back from a revenue or lead goal to the clicks, monthly and daily budget, max CPC and expected ROAS you need.",
    h1="Google Ads budget calculator",
    lead="Plan a Google Ads budget around the result you want, not a number someone picked. Works for online stores and for lead generation.",
    widget=r'''
<div class="seg" data-target="mode" role="group" aria-label="Business type">
  <button type="button" data-value="ecom">Ecommerce</button>
  <button type="button" data-value="lead">Lead generation</button>
</div>
<div class="cols">
  <div>
    <div class="mode-ecom">
      <h3>Ecommerce goal</h3>
      <div class="fields">
        <label>Monthly revenue goal<span class="affix" data-affix="$"><input type="number" min="0" step="any" id="eRev" value="50000"></span></label>
        <label>Average order value<span class="affix" data-affix="$"><input type="number" min="0" step="any" id="eAov" value="85"></span></label>
        <label>Conversion rate<span class="affix pct" data-affix="%"><input type="number" min="0" max="100" step="any" id="eCr" value="2.5"></span></label>
        <label>Average cost per click<span class="affix" data-affix="$"><input type="number" min="0" step="any" id="eCpc" value="1.20"></span></label>
        <label>Target ROAS<span class="affix pct" data-affix="×"><input type="number" min="0" step="any" id="eTroas" value="4"></span></label>
      </div>
    </div>
    <div class="mode-lead">
      <h3>Lead generation goal</h3>
      <div class="fields">
        <label>Leads per month<input type="number" min="0" step="1" id="lLeads" value="100"></label>
        <label>Landing page conversion rate<span class="affix pct" data-affix="%"><input type="number" min="0" max="100" step="any" id="lCr" value="4"></span></label>
        <label>Average cost per click<span class="affix" data-affix="$"><input type="number" min="0" step="any" id="lCpc" value="3.50"></span></label>
        <label>Lead-to-customer rate<span class="affix pct" data-affix="%"><input type="number" min="0" max="100" step="any" id="lClose" value="20"></span></label>
        <label>Value of a customer<span class="affix" data-affix="$"><input type="number" min="0" step="any" id="lValue" value="1500"></span></label>
      </div>
    </div>
  </div>
  <div>
    <h3>What it takes</h3>
    <div class="results mode-ecom">
      <div class="stat"><small>Monthly budget</small><strong id="eBudget">–</strong></div>
      <div class="stat"><small>Daily budget</small><strong id="eDaily">–</strong></div>
      <div class="stat"><small>Clicks needed</small><strong id="eClicks">–</strong></div>
      <div class="stat"><small>Orders needed</small><strong id="eOrders">–</strong></div>
      <div class="stat accent"><small>Projected ROAS</small><strong id="eRoas">–</strong></div>
      <div class="stat accent"><small>Max CPC for target ROAS</small><strong id="eMaxCpc">–</strong></div>
    </div>
    <div class="results mode-lead">
      <div class="stat"><small>Monthly budget</small><strong id="lBudget">–</strong></div>
      <div class="stat"><small>Daily budget</small><strong id="lDaily">–</strong></div>
      <div class="stat"><small>Clicks needed</small><strong id="lClicks">–</strong></div>
      <div class="stat"><small>Cost per lead</small><strong id="lCpl">–</strong></div>
      <div class="stat accent"><small>New customers</small><strong id="lCust">–</strong></div>
      <div class="stat accent"><small>Customer acquisition cost</small><strong id="lCac">–</strong></div>
      <div class="stat accent"><small>Revenue</small><strong id="lRev">–</strong></div>
      <div class="stat accent"><small>ROAS</small><strong id="lRoas">–</strong></div>
    </div>
    <p class="verdict" id="verdict"></p>
  </div>
</div>''',
    script=r'''
const DAYS = 30.4;
let mode = "ecom";
function calc() {
  if (mode === "ecom") {
    const goal = num("eRev"), aov = num("eAov"), cr = num("eCr") / 100, cpc = num("eCpc"), troas = num("eTroas");
    const orders = aov > 0 ? goal / aov : NaN, clicks = cr > 0 ? orders / cr : NaN, budget = clicks * cpc;
    const roas = budget > 0 ? goal / budget : NaN, maxCpc = troas > 0 ? aov * cr / troas : NaN;
    $("eOrders").textContent = count(orders); $("eClicks").textContent = count(clicks);
    $("eBudget").textContent = money(budget); $("eDaily").textContent = money(budget / DAYS);
    $("eRoas").textContent = times(roas); $("eMaxCpc").textContent = money(maxCpc);
    if (!Number.isFinite(roas)) verdict("verdict", "", "Fill in every field to see the plan.");
    else if (!troas || roas >= troas) verdict("verdict", "good", `On track: at ${money(cpc)} per click the plan returns ${times(roas)}, meeting your ${times(troas)} target.`);
    else verdict("verdict", "bad", `Below target: to hit ${times(troas)} you need CPCs under ${money(maxCpc)}, a higher conversion rate, or a higher order value.`);
  } else {
    const leads = num("lLeads"), cr = num("lCr") / 100, cpc = num("lCpc"), close = num("lClose") / 100, value = num("lValue");
    const clicks = cr > 0 ? leads / cr : NaN, budget = clicks * cpc, cust = leads * close, rev = cust * value;
    $("lClicks").textContent = count(clicks); $("lBudget").textContent = money(budget); $("lDaily").textContent = money(budget / DAYS);
    $("lCpl").textContent = money(leads > 0 ? budget / leads : NaN); $("lCust").textContent = Number.isFinite(cust) ? cust.toLocaleString("en-US", { maximumFractionDigits: 1 }) : "–";
    $("lCac").textContent = money(cust > 0 ? budget / cust : NaN); $("lRev").textContent = money(rev); $("lRoas").textContent = times(budget > 0 ? rev / budget : NaN);
    if (!(budget > 0)) verdict("verdict", "", "Fill in every field to see the plan.");
    else if (rev >= budget) verdict("verdict", "good", `Each new customer costs ${money(budget / cust)} and is worth ${money(value)}.`);
    else verdict("verdict", "bad", `Customers cost ${money(budget / cust)} to win but are worth ${money(value)}. Improve close rate or landing page conversion before scaling.`);
  }
}
initSeg(document.querySelector(".seg"), v => { mode = v; calc(); });
bind(["eRev", "eAov", "eCr", "eCpc", "eTroas", "lLeads", "lCr", "lCpc", "lClose", "lValue"], calc);''',
    sections=[
        ("How much should you spend on Google Ads?", r'''
<p>The honest answer is: <strong>whatever it takes to reach your goal profitably</strong>, and no more. Instead of picking a budget and hoping, this calculator works backwards from the outcome you want (revenue for a store, leads for a service business) using four numbers you already know or can estimate: order value, conversion rate, cost per click and, for lead gen, how many leads become customers.</p>'''),
        ("How the budget is calculated", r'''
<h3>Ecommerce</h3>
<div class="formula">Orders needed = revenue goal ÷ average order value<br>Clicks needed = orders ÷ conversion rate<br>Monthly budget = clicks × cost per click<br>Max CPC for target ROAS = order value × conversion rate ÷ target ROAS</div>
<h3>Lead generation</h3>
<div class="formula">Clicks needed = leads ÷ landing page conversion rate<br>Monthly budget = clicks × cost per click<br>Customer acquisition cost = budget ÷ (leads × lead-to-customer rate)</div>
<p>Daily budget is the monthly figure divided by 30.4, the average number of days in a month, which is how Google Ads paces monthly spend.</p>'''),
        ("Where to find your inputs", r'''
<ul>
  <li><strong>Cost per click</strong>: your Google Ads account history, or Keyword Planner's top-of-page bid range for new accounts.</li>
  <li><strong>Conversion rate</strong>: Google Analytics, for paid traffic specifically. If you have no data, plan conservatively (1–2% for ecommerce, 2–5% for lead forms).</li>
  <li><strong>Order value and close rate</strong>: your store or CRM.</li>
</ul>'''),
        ("Why we built it", r'''
<p>Budget conversations go better when everyone can see the chain from clicks to revenue. We use this model in every paid search proposal, then replace the estimates with real account data after the first few weeks.</p>'''),
    ],
    faqs=[
        ("Will Google spend exactly this budget?", "Roughly. Google can spend up to twice your daily budget on a single day but won't exceed your daily budget × 30.4 over a month."),
        ("What if my max CPC is lower than actual CPCs?", "Then the target ROAS isn't achievable with current conversion rates. Improve the landing page, raise order value with bundles, or target cheaper long-tail keywords."),
        ("Does this work for Microsoft Ads or paid social?", "Yes. The maths is the same for any channel you pay for by the click."),
    ],
    related=["roas-calculator", "ppc-roi-calculator", "ctr-cpc-calculator"],
)

CTR_CPC = dict(
    slug="ctr-cpc-calculator",
    name="CTR & CPC calculator",
    category="Paid media",
    short="Turn impressions, clicks, spend and conversions into CTR, CPC, CPM, conversion rate and CPA.",
    title="CTR, CPC & CPM Calculator for Ad Campaigns | Allura Media",
    meta="Free CTR and CPC calculator. Enter impressions, clicks, spend and conversions to get click-through rate, cost per click, CPM, conversion rate and CPA.",
    h1="CTR & CPC calculator",
    lead="Turn raw campaign stats into the five rates every ad platform reports, so you can compare channels, campaigns and time periods on equal terms.",
    widget=r'''
<div class="cols">
  <div>
    <h3>Campaign stats</h3>
    <div class="fields">
      <label>Impressions<input type="number" min="0" step="1" id="imp" value="120000"></label>
      <label>Clicks<input type="number" min="0" step="1" id="clicks" value="2400"></label>
      <label>Spend<span class="affix" data-affix="$"><input type="number" min="0" step="any" id="spend" value="3600"></span></label>
      <label>Conversions<input type="number" min="0" step="1" id="conv" value="96"></label>
    </div>
  </div>
  <div>
    <h3>Rates</h3>
    <div class="results">
      <div class="stat"><small>CTR</small><strong id="ctr">–</strong></div>
      <div class="stat"><small>CPC</small><strong id="cpc">–</strong></div>
      <div class="stat"><small>CPM</small><strong id="cpm">–</strong></div>
      <div class="stat accent"><small>Conversion rate</small><strong id="cr">–</strong></div>
      <div class="stat accent"><small>Cost per conversion</small><strong id="cpa">–</strong></div>
    </div>
  </div>
</div>''',
    script=r'''
bind(["imp", "clicks", "spend", "conv"], () => {
  const imp = num("imp"), clicks = num("clicks"), spend = num("spend"), conv = num("conv");
  $("ctr").textContent = pct(imp > 0 ? clicks / imp * 100 : NaN);
  $("cpc").textContent = money(clicks > 0 ? spend / clicks : NaN);
  $("cpm").textContent = money(imp > 0 ? spend / imp * 1000 : NaN);
  $("cr").textContent = pct(clicks > 0 ? conv / clicks * 100 : NaN);
  $("cpa").textContent = money(conv > 0 ? spend / conv : NaN);
});''',
    sections=[
        ("What these metrics mean", r'''
<table>
  <tr><th>Metric</th><th>Formula</th><th>What it tells you</th></tr>
  <tr><td><strong>CTR</strong> (click-through rate)</td><td>clicks ÷ impressions × 100</td><td>How compelling your ad is to the people who see it.</td></tr>
  <tr><td><strong>CPC</strong> (cost per click)</td><td>spend ÷ clicks</td><td>What each visit costs.</td></tr>
  <tr><td><strong>CPM</strong> (cost per mille)</td><td>spend ÷ impressions × 1,000</td><td>The price of reaching 1,000 people: how competitive the auction is.</td></tr>
  <tr><td><strong>Conversion rate</strong></td><td>conversions ÷ clicks × 100</td><td>How well the landing page and offer turn visits into results.</td></tr>
  <tr><td><strong>CPA</strong> (cost per acquisition)</td><td>spend ÷ conversions</td><td>What each result costs. The number to compare with your break-even CPA.</td></tr>
</table>'''),
        ("How to use the numbers together", r'''
<p>Read them as a chain: <strong>CPM</strong> (cost to be seen) → <strong>CTR</strong> (ad appeal) → <strong>CPC</strong> (cost per visit) → <strong>conversion rate</strong> (page and offer) → <strong>CPA</strong> (cost per result). When CPA is too high, the chain shows where to look: a low CTR points at creative or targeting, a low conversion rate at the landing page.</p>'''),
        ("Why we built it", r'''
<p>Exports from different platforms label and round these metrics differently. Recalculating them from raw counts is the only way to compare Google, Meta, LinkedIn and others on the same basis. We do it constantly, so we made it one step.</p>'''),
    ],
    faqs=[
        ("What's a good CTR?", "It varies by channel and intent. Search ads often see several percent; social and display ads are usually well under 1%. Compare against your own history and your industry rather than a universal benchmark."),
        ("Why does my platform show a different CTR?", "Platforms may use 'link clicks' versus 'all clicks', or exclude certain impressions. Make sure you enter the same type of clicks you want to measure."),
        ("Is a lower CPC always better?", "No. Cheap clicks that don't convert cost more per result than expensive clicks that do. Judge by CPA."),
    ],
    related=["roas-calculator", "google-ads-budget-calculator", "meta-ads-audit"],
)

ADS_PREVIEW = dict(
    slug="google-ads-preview",
    name="Google Ads preview tool",
    category="Paid media",
    short="Write a responsive search ad and see it as it would appear on Google, with character limits checked.",
    title="Google Ads Preview Tool | Allura Media",
    meta="Free Google Ads preview tool. Write headlines, descriptions, sitelinks and callouts, then see a live desktop and mobile preview with limits checked.",
    h1="Google Ads preview tool",
    lead="Draft a responsive search ad and see roughly how it will look on Google, on desktop and mobile, with every character limit checked as you type.",
    widget=r'''
<div class="cols">
  <div>
    <h3>Ad text</h3>
    <div class="fields">
      <label class="wide">Final URL<input id="url" value="https://www.alluramedia.com/services"></label>
      <label>Path 1<input id="p1" value="paid-search" data-max="15"></label>
      <label>Path 2<input id="p2" value="agency" data-max="15"></label>
      <label class="wide">Headline 1<input id="h1" value="Paid Search That Pays Off" data-max="30"></label>
      <label class="wide">Headline 2<input id="h2" value="ROAS-Focused Google Ads" data-max="30"></label>
      <label class="wide">Headline 3<input id="h3" value="Book a Free Account Audit" data-max="30"></label>
      <label class="wide">Description 1<textarea id="d1" data-max="90">Campaigns planned around your margins, not vanity metrics. Weekly reporting you can read.</textarea></label>
      <label class="wide">Description 2<textarea id="d2" data-max="90">From keyword strategy to landing pages. One team, one growth plan.</textarea></label>
    </div>
    <h3>Assets (optional)</h3>
    <div class="fields">
      <label>Sitelink 1<input id="s1" value="Services" data-max="25"></label>
      <label>Sitelink 1 text<input id="s1d" value="Search, social and web" data-max="35"></label>
      <label>Sitelink 2<input id="s2" value="Free Tools" data-max="25"></label>
      <label>Sitelink 2 text<input id="s2d" value="Calculators and builders" data-max="35"></label>
      <label>Sitelink 3<input id="s3" value="Case Studies" data-max="25"></label>
      <label>Sitelink 3 text<input id="s3d" value="See results we delivered" data-max="35"></label>
      <label>Sitelink 4<input id="s4" value="Contact Us" data-max="25"></label>
      <label>Sitelink 4 text<input id="s4d" value="Talk to a strategist" data-max="35"></label>
      <label>Callout 1<input id="c1" value="No Long Contracts" data-max="25"></label>
      <label>Callout 2<input id="c2" value="Weekly Reporting" data-max="25"></label>
      <label>Callout 3<input id="c3" value="Certified Specialists" data-max="25"></label>
      <label>Phone<input id="phone" value="" placeholder="(555) 123-4567"></label>
    </div>
  </div>
  <div>
    <div class="seg" data-target="device" role="group" aria-label="Device"><button type="button" data-value="desktop">Desktop</button><button type="button" data-value="mobile">Mobile</button></div>
    <div class="ad" id="ad" aria-live="polite"></div>
    <p class="verdict" id="verdict"></p>
    <p class="hint" style="margin-top:12px">Google combines up to 15 headlines and 4 descriptions automatically and decides which assets to show, so this is one likely combination, not a guarantee.</p>
  </div>
</div>''',
    script=r'''
const ids = ["url", "p1", "p2", "h1", "h2", "h3", "d1", "d2", "s1", "s1d", "s2", "s2d", "s3", "s3d", "s4", "s4d", "c1", "c2", "c3", "phone"];
const v = id => $(id).value.trim();
let device = "desktop";
function render() {
  let host = "example.com";
  try { host = new URL(/^https?:\/\//i.test(v("url")) ? v("url") : "https://" + v("url")).hostname.replace(/^www\./, ""); } catch {}
  const path = [v("p1"), v("p2")].filter(Boolean).map(esc).join(" › ");
  const heads = [v("h1"), v("h2"), v("h3")].filter(Boolean).map(esc).join(" | ");
  const desc = [v("d1"), v("d2")].filter(Boolean).map(esc).join(" ");
  const callouts = [v("c1"), v("c2"), v("c3")].filter(Boolean).map(esc).join(" · ");
  const links = [1, 2, 3, 4].map(i => [v("s" + i), v("s" + i + "d")]).filter(([t]) => t);
  const ad = $("ad");
  ad.className = "ad" + (device === "mobile" ? " mobile" : "");
  ad.innerHTML = `
    <div class="spons">Sponsored</div>
    <div class="site"><span class="fav">${esc(host[0] || "A").toUpperCase()}</span><div>${esc(host)}<small>https://${esc(host)}${path ? " › " + path : ""}</small></div></div>
    <div class="t">${heads || "Your headline"}</div>
    <div class="d">${desc || "Your description"}</div>
    ${callouts ? `<div class="callouts">${callouts}</div>` : ""}
    ${links.length ? `<div class="sitelinks">${links.map(([t, d]) => `<div><b>${esc(t)}</b>${device === "desktop" && d ? `<span>${esc(d)}</span>` : ""}</div>`).join("")}</div>` : ""}
    ${v("phone") ? `<div class="phone">Call ${esc(v("phone"))}</div>` : ""}`;
  const over = ids.filter(id => $(id).dataset.max && $(id).value.length > +$(id).dataset.max);
  if (over.length) verdict("verdict", "bad", `${over.length} field${over.length > 1 ? "s are" : " is"} over Google's character limit and would be rejected.`);
  else verdict("verdict", "good", "All text is within Google's character limits.");
}
initCounters();
initSeg(document.querySelector(".seg"), d => { device = d; render(); });
bind(ids, render);''',
    sections=[
        ("What is a Google Ads preview tool?", r'''
<p>It's a sandbox for writing <strong>responsive search ads</strong>, the standard text ad format on Google Search. Instead of drafting in a spreadsheet and waiting for approval to see the result, you type headlines and descriptions and immediately see something close to the real ad, along with any text that breaks Google's limits.</p>'''),
        ("Google Ads character limits", r'''
<table>
  <tr><th>Field</th><th>Limit</th><th>Tip</th></tr>
  <tr><td>Headline</td><td>30 characters (up to 15)</td><td>Put the keyword in at least one headline and the offer in another.</td></tr>
  <tr><td>Description</td><td>90 characters (up to 4)</td><td>Lead with the benefit; end with a clear next step.</td></tr>
  <tr><td>Display path</td><td>15 characters × 2</td><td>Mirror the search: /paid-search/agency.</td></tr>
  <tr><td>Sitelink text</td><td>25 characters</td><td>Link to pages people actually want next.</td></tr>
  <tr><td>Sitelink description</td><td>35 characters × 2</td><td>Shown mostly on desktop.</td></tr>
  <tr><td>Callout</td><td>25 characters</td><td>Short proof points: free shipping, no contracts.</td></tr>
</table>'''),
        ("How to use it", r'''
<ol>
  <li>Paste the landing page URL and choose two short display paths.</li>
  <li>Write three headlines that could stand alone in any order. Google mixes them.</li>
  <li>Add two descriptions, then sitelinks and callouts to take up more space on the page.</li>
  <li>Switch between desktop and mobile, fix anything flagged red, then copy the text into Google Ads.</li>
</ol>'''),
        ("Why we built it", r'''
<p>Ad copy reviews with clients go faster when everyone looks at the ad, not a spreadsheet row. This is the preview we use in those reviews, and it catches over-length text before it bounces in the Google Ads editor.</p>'''),
    ],
    faqs=[
        ("Is this exactly how Google will show my ad?", "Close, but not exact. Google tests combinations of your headlines and descriptions and decides which assets to show based on device, query and competition."),
        ("Do characters like emoji or capitals count?", "Every character counts, including spaces. Google also restricts excessive capitalisation, repeated punctuation and most emoji."),
        ("Why does mobile hide sitelink descriptions?", "Mobile layouts are tighter, so sitelinks usually appear as tappable titles only."),
    ],
    related=["serp-snippet-preview", "meta-title-description-generator", "ctr-cpc-calculator"],
)

META_AUDIT = dict(
    slug="meta-ads-audit",
    name="Meta ads audit",
    category="Paid media",
    short="Upload a Meta Ads Manager export to find wasted spend, fatigued ads and what to fix first.",
    title="Free Meta Ads Audit: Find Wasted Spend | Allura Media",
    meta="Free Meta (Facebook & Instagram) ads audit. Upload an Ads Manager CSV export to find wasted spend, high-CPA ads, ad fatigue and low CTR. Runs in your browser.",
    h1="Meta ads audit",
    lead="Upload an export from Meta Ads Manager and get a scored audit: where money is being wasted, which ads are tired, and what to fix first. Your file never leaves your browser.",
    widget=r'''
<div class="cols">
  <div>
    <h3>1. Add your export</h3>
    <label class="drop" id="drop">
      <input type="file" id="file" accept=".csv,.tsv,.txt,text/csv">
      <strong>Drop your Ads Manager CSV here</strong>
      <span>or click to choose a file. Ad-level export works best.</span>
    </label>
    <div class="btn-row">
      <button class="btn ghost small" type="button" id="sample">Try with sample data</button>
      <button class="btn ghost small" type="button" id="sampleDl">Download sample CSV</button>
    </div>
    <p class="hint" style="margin-top:14px">In Ads Manager: open the <b>Ads</b> tab, choose a date range (30–90 days), then <b>Reports → Export table data → .csv</b>. Include Amount spent, Results, Impressions, Link clicks, Frequency and, for stores, Purchase conversion value.</p>
  </div>
  <div>
    <h3>2. Your audit</h3>
    <div id="report"><p class="hint">Your report will appear here.</p></div>
  </div>
</div>
<div id="tableWrap"></div>''',
    script=r'''
// ---- CSV parsing (handles quotes, commas/semicolons/tabs) ----
function parseCSV(text) {
  text = text.replace(/^﻿/, "");
  const first = text.split(/\r?\n/)[0];
  const delim = [",", ";", "\t"].sort((a, b) => first.split(b).length - first.split(a).length)[0];
  const rows = []; let row = [], cur = "", q = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (q) { if (c === '"') { if (text[i + 1] === '"') { cur += '"'; i++; } else q = false; } else cur += c; }
    else if (c === '"') q = true;
    else if (c === delim) { row.push(cur); cur = ""; }
    else if (c === "\n" || c === "\r") { if (c === "\r" && text[i + 1] === "\n") i++; row.push(cur); rows.push(row); row = []; cur = ""; }
    else cur += c;
  }
  if (cur || row.length) { row.push(cur); rows.push(row); }
  return rows.filter(r => r.some(x => x.trim()));
}
const toNum = s => { const v = parseFloat(String(s ?? "").replace(/[^0-9.\-]/g, "")); return Number.isFinite(v) ? v : 0; };
const find = (head, patterns) => { for (const p of patterns) { const i = head.findIndex(h => p.test(h.trim())); if (i > -1) return i; } return -1; };

function analyse(rows) {
  const head = rows[0], body = rows.slice(1);
  const col = {
    ad: find(head, [/^ad name$/i]), adset: find(head, [/^ad set name$/i]), camp: find(head, [/^campaign name$/i]),
    spend: find(head, [/amount spent/i, /^spend/i, /^cost$/i]),
    results: find(head, [/^results$/i, /^purchases$/i, /^website purchases$/i, /^leads$/i, /^conversions$/i]),
    value: find(head, [/purchases? conversion value/i, /conversion value/i, /results value/i]),
    imp: find(head, [/^impressions$/i]), clicks: find(head, [/^link clicks$/i, /^clicks/i]),
    ctr: find(head, [/ctr \(link/i, /^ctr/i]), freq: find(head, [/^frequency$/i])
  };
  if (col.spend < 0) throw new Error("Couldn't find an 'Amount spent' column. Export from Ads Manager with Amount spent included.");
  const nameCol = col.ad > -1 ? col.ad : col.adset > -1 ? col.adset : col.camp;
  const level = col.ad > -1 ? "ad" : col.adset > -1 ? "ad set" : "campaign";
  const ads = body.map(r => {
    const imp = toNum(r[col.imp]), clicks = toNum(r[col.clicks]);
    const a = { name: (r[nameCol] || "Unnamed").trim(), spend: toNum(r[col.spend]), results: col.results > -1 ? toNum(r[col.results]) : NaN,
      value: col.value > -1 ? toNum(r[col.value]) : NaN, imp, clicks, freq: col.freq > -1 ? toNum(r[col.freq]) : NaN };
    a.ctr = col.ctr > -1 ? toNum(r[col.ctr]) : imp > 0 ? clicks / imp * 100 : NaN;
    a.cpa = a.results > 0 ? a.spend / a.results : NaN;
    a.flags = [];
    return a;
  }).filter(a => a.spend > 0 && !/^total/i.test(a.name));
  if (!ads.length) throw new Error("No rows with spend found in this file.");

  const sum = k => ads.reduce((s, a) => s + (Number.isFinite(a[k]) ? a[k] : 0), 0);
  const T = { spend: sum("spend"), results: sum("results"), value: sum("value"), imp: sum("imp"), clicks: sum("clicks") };
  T.cpa = T.results > 0 ? T.spend / T.results : NaN;
  T.roas = col.value > -1 && T.spend > 0 ? T.value / T.spend : NaN;
  const hasResults = col.results > -1;

  // 1) spend with no results, 2) CPA far above account average, 3) fatigue, 4) weak CTR
  const zeroFloor = Number.isFinite(T.cpa) ? T.cpa * 1.5 : 50;
  const zero = hasResults ? ads.filter(a => a.results === 0 && a.spend >= zeroFloor) : [];
  zero.forEach(a => a.flags.push(["No results", ""]));
  const highCpa = ads.filter(a => a.results > 0 && Number.isFinite(T.cpa) && a.cpa > T.cpa * 2);
  highCpa.forEach(a => { a.excess = a.spend - a.results * T.cpa; a.flags.push(["High CPA", ""]); });
  const fatigued = ads.filter(a => a.freq > 3.5);
  fatigued.forEach(a => a.flags.push(["Frequency " + a.freq.toFixed(1), "warn"]));
  const lowCtr = ads.filter(a => a.imp >= 1000 && Number.isFinite(a.ctr) && a.ctr < 0.7);
  lowCtr.forEach(a => a.flags.push(["Low CTR", "warn"]));

  const spendOf = list => list.reduce((s, a) => s + a.spend, 0);
  const wasteZero = spendOf(zero), wasteCpa = highCpa.reduce((s, a) => s + a.excess, 0);
  const share = x => T.spend > 0 ? x / T.spend : 0;
  let score = 100;
  score -= Math.min(35, share(wasteZero) * 100 * 0.9);
  score -= Math.min(25, share(wasteCpa) * 100 * 0.7);
  score -= Math.min(15, share(spendOf(fatigued)) * 100 * 0.3);
  score -= Math.min(15, share(spendOf(lowCtr)) * 100 * 0.3);
  if (col.value < 0) score -= 5;
  if (!hasResults) score -= 10;
  score = Math.max(0, Math.round(score));

  const fixes = [], healthy = [];
  const names = list => list.sort((a, b) => b.spend - a.spend).slice(0, 5).map(a => `${esc(a.name)} (${money(a.spend)})`).join(", ");
  if (zero.length) fixes.push([wasteZero, `<b>${money(wasteZero)} spent on ${zero.length} ${level}${zero.length > 1 ? "s" : ""} with zero results.</b><p>Each spent at least 1.5× your average cost per result without converting. Pause them or move budget to proven winners.</p><div class="items">${names(zero)}</div>`]);
  if (highCpa.length) fixes.push([wasteCpa, `<b>${money(wasteCpa)} of excess cost on ${highCpa.length} high-CPA ${level}${highCpa.length > 1 ? "s" : ""}.</b><p>These convert at more than twice your account average of ${money(T.cpa)}. Cut bids, refresh creative or tighten audiences.</p><div class="items">${names(highCpa)}</div>`]);
  if (fatigued.length) fixes.push([spendOf(fatigued) * .2, `<b>${fatigued.length} ${level}${fatigued.length > 1 ? "s show" : " shows"} signs of ad fatigue (frequency above 3.5).</b><p>The same people are seeing them repeatedly, which usually pushes costs up. Rotate in new creative or widen the audience.</p><div class="items">${names(fatigued)}</div>`]);
  if (lowCtr.length) fixes.push([spendOf(lowCtr) * .1, `<b>${lowCtr.length} ${level}${lowCtr.length > 1 ? "s have" : " has"} a link CTR below 0.7%.</b><p>The creative isn't earning the click. Test a new hook in the first second, a clearer offer, or a different format.</p><div class="items">${names(lowCtr)}</div>`]);
  if (col.value < 0) fixes.push([0, `<b>No conversion value column.</b><p>Add "Purchase conversion value" to your export so the audit can measure ROAS, not just cost per result.</p>`]);
  if (!hasResults) fixes.push([0, `<b>No Results column.</b><p>Add Results (or Purchases / Leads) to your export so the audit can judge efficiency.</p>`]);
  if (!zero.length && hasResults) healthy.push("No meaningful spend on ads with zero results.");
  if (!highCpa.length && Number.isFinite(T.cpa)) healthy.push(`No ${level}s with a CPA above twice the account average.`);
  if (!fatigued.length && col.freq > -1) healthy.push("Frequency is under control across the account.");
  if (!lowCtr.length && (col.ctr > -1 || col.clicks > -1)) healthy.push("Click-through rates look healthy.");
  const topShare = (() => { const s = [...ads].sort((a, b) => (b.results || 0) - (a.results || 0)); const n = Math.max(1, Math.round(ads.length * .2)); const top = s.slice(0, n).reduce((x, a) => x + (a.results || 0), 0); return T.results > 0 ? [n, top / T.results] : null; })();
  if (topShare && topShare[1] >= .6) healthy.push(`Clear winners: your top ${topShare[0]} ${level}${topShare[0] > 1 ? "s" : ""} drive ${Math.round(topShare[1] * 100)}% of results. Make sure they get enough budget.`);

  fixes.sort((a, b) => b[0] - a[0]);
  return { ads, T, level, score, fixes: fixes.map(f => f[1]), healthy, waste: wasteZero + wasteCpa, hasValue: col.value > -1 };
}

function render(r) {
  const color = r.score >= 75 ? "#1f9d55" : r.score >= 50 ? "#d68a00" : "#d64545";
  $("report").innerHTML = `
    <div class="score"><div class="ring" style="--p:${r.score};--c:${color}">${r.score}</div>
      <p><b>Account health score</b><br>${r.ads.length} ${r.level}s analysed. Estimated wasted spend: <b>${money(r.waste)}</b> (${pct(r.T.spend ? r.waste / r.T.spend * 100 : 0)} of budget).</p></div>
    <div class="results">
      <div class="stat"><small>Spend</small><strong>${money(r.T.spend)}</strong></div>
      <div class="stat"><small>Results</small><strong>${count(r.T.results)}</strong></div>
      <div class="stat"><small>Cost per result</small><strong>${money(r.T.cpa)}</strong></div>
      ${r.hasValue ? `<div class="stat"><small>ROAS</small><strong>${times(r.T.roas)}</strong></div>` : ""}
    </div>
    <div class="report-group"><h3>What to fix first</h3><ul class="checks">${r.fixes.length ? r.fixes.map(f => `<li class="check bad">${f}</li>`).join("") : `<li class="check good"><b>Nothing urgent.</b><p>No major waste patterns found in this export.</p></li>`}</ul></div>
    ${r.healthy.length ? `<div class="report-group"><h3>What looks healthy</h3><ul class="checks">${r.healthy.map(h => `<li class="check good">${h}</li>`).join("")}</ul></div>` : ""}`;
  const rows = [...r.ads].sort((a, b) => b.spend - a.spend);
  $("tableWrap").innerHTML = `<h3 style="margin-top:32px">All ${r.level}s by spend</h3><div class="table-wrap"><table class="data"><thead><tr>
    <th>${r.level[0].toUpperCase() + r.level.slice(1)}</th><th>Spend</th><th>Results</th><th>Cost / result</th><th>CTR</th><th>Frequency</th>${r.hasValue ? "<th>ROAS</th>" : ""}</tr></thead><tbody>
    ${rows.map(a => `<tr><td>${esc(a.name)}<br>${a.flags.map(([f, k]) => `<span class="flag ${k}">${f}</span>`).join("")}</td><td>${money(a.spend)}</td><td>${Number.isFinite(a.results) ? count(a.results) : "–"}</td><td>${money(a.cpa)}</td><td>${pct(a.ctr)}</td><td>${Number.isFinite(a.freq) ? a.freq.toFixed(2) : "–"}</td>${r.hasValue ? `<td>${times(a.spend ? a.value / a.spend : NaN)}</td>` : ""}</tr>`).join("")}
    </tbody></table></div>`;
}

function run(text) {
  try { render(analyse(parseCSV(text))); }
  catch (e) { $("report").innerHTML = `<p class="verdict bad">${esc(e.message)}</p>`; $("tableWrap").innerHTML = ""; }
}

const SAMPLE = `Campaign name,Ad set name,Ad name,Amount spent (USD),Results,Purchases conversion value,Impressions,Link clicks,Frequency
Prospecting,Broad 25-54,UGC video - unboxing,2140.55,48,6720.00,152300,2290,1.9
Prospecting,Broad 25-54,Static - 20% off,1310.20,9,1080.00,118400,610,2.4
Prospecting,Lookalike 1%,Carousel - bestsellers,1685.00,31,4030.00,97800,1480,2.1
Prospecting,Lookalike 1%,Founder story video,980.40,0,0,64200,395,1.7
Prospecting,Interests - fitness,Static - lifestyle,742.10,0,0,88100,402,2.8
Retargeting,Site visitors 30d,DPA - viewed products,1120.75,42,5460.00,40100,890,4.6
Retargeting,Site visitors 30d,Testimonial video,455.30,6,690.00,25300,190,5.2
Retargeting,Add to cart 14d,Static - free shipping,690.00,22,2640.00,15800,470,3.1
Prospecting,Broad 25-54,Static - product on white,512.90,3,330.00,71200,240,2.2
Prospecting,Lookalike 1%,UGC video - review,1460.00,37,4810.00,90500,1620,1.8`;

const fileInput = $("file"), drop = $("drop");
fileInput.addEventListener("change", () => { const f = fileInput.files[0]; if (f) f.text().then(run); });
["dragenter", "dragover"].forEach(e => drop.addEventListener(e, ev => { ev.preventDefault(); drop.classList.add("drag"); }));
["dragleave", "drop"].forEach(e => drop.addEventListener(e, ev => { ev.preventDefault(); drop.classList.remove("drag"); }));
drop.addEventListener("drop", ev => { const f = ev.dataTransfer.files[0]; if (f) f.text().then(run); });
$("sample").addEventListener("click", () => run(SAMPLE));
$("sampleDl").addEventListener("click", () => {
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([SAMPLE], { type: "text/csv" }));
  a.download = "sample-meta-ads-export.csv"; a.click(); URL.revokeObjectURL(a.href);
});''',
    sections=[
        ("What this Meta ads audit checks", r'''
<p>The audit reads an Ads Manager export and looks for the four patterns that waste the most money in Facebook and Instagram ad accounts:</p>
<table>
  <tr><th>Check</th><th>Rule</th><th>Why it matters</th></tr>
  <tr><td><strong>Spend with no results</strong></td><td>Spent at least 1.5× the account's average cost per result with zero results</td><td>Pure waste. Usually the biggest and easiest saving.</td></tr>
  <tr><td><strong>High cost per result</strong></td><td>CPA more than 2× the account average</td><td>Converts, but so expensively it drags the account down.</td></tr>
  <tr><td><strong>Ad fatigue</strong></td><td>Frequency above 3.5</td><td>The same people see the ad again and again; costs tend to rise.</td></tr>
  <tr><td><strong>Weak creative</strong></td><td>Link CTR below 0.7% (with 1,000+ impressions)</td><td>The ad isn't earning attention, so it's buying expensive clicks.</td></tr>
</table>
<p>These thresholds are practical rules of thumb, not Meta policy. Your own account history is always the best benchmark.</p>'''),
        ("How the score and wasted-spend estimate work", r'''
<p>The score starts at 100 and loses points in proportion to how much of your budget is affected by each issue, weighted by how directly that issue wastes money. Zero-result spend weighs most; fatigue and CTR weigh least.</p>
<div class="formula">Estimated wasted spend = spend on zero-result ads + (spend on high-CPA ads − results × account CPA)</div>
<p>In other words: money that produced nothing, plus the premium paid over your normal cost per result.</p>'''),
        ("How to export your data from Ads Manager", r'''
<ol>
  <li>Open <strong>Meta Ads Manager</strong> and select the <strong>Ads</strong> tab (ad-level data gives the most useful audit).</li>
  <li>Pick a date range of 30–90 days so results aren't just noise.</li>
  <li>Make sure the columns include <strong>Amount spent, Results, Impressions, Link clicks, Frequency</strong>, plus <strong>Purchase conversion value</strong> for ecommerce.</li>
  <li>Click <strong>Reports → Export table data</strong>, choose <strong>.csv</strong>, and drop the file above.</li>
</ol>'''),
        ("What this audit can't see", r'''
<p>An export doesn't include your creative, audience overlap, pixel and Conversions API setup, or what happens after the click. Those need a hands-on review, and that's where our <a href="../services.html#paid-social">paid social team</a> comes in.</p>'''),
        ("Why we built it", r'''
<p>The first hour of every Meta account review is the same: export, sort by spend, find the money that isn't working. Automating that first pass means anyone can find the obvious savings themselves, and our team can spend review time on strategy instead.</p>'''),
    ],
    faqs=[
        ("Is my data uploaded anywhere?", "No. The file is read and analysed entirely in your browser. Nothing is sent to our servers or anyone else's."),
        ("Can I export at campaign or ad set level?", "Yes. The audit adapts to whatever level it finds, but ad-level exports pinpoint problems most precisely."),
        ("My export is in another currency or language.", "Currency symbols are ignored, so any currency works. Column names need to be in English. Switch Ads Manager to English before exporting if needed."),
        ("Does this work for lead generation accounts?", "Yes. 'Results' can be leads. Without a conversion value column the audit simply skips ROAS."),
    ],
    related=["ctr-cpc-calculator", "roas-calculator", "mer-calculator"],
)

MER = dict(
    slug="mer-calculator",
    name="MER calculator",
    category="Measurement",
    short="Measure blended marketing efficiency across every channel and set a MER target from your margins.",
    title="MER Calculator: Marketing Efficiency Ratio | Allura Media",
    meta="Free MER (marketing efficiency ratio) calculator. Compare total revenue with total marketing spend and set a target MER from your margin and profit goal.",
    h1="MER calculator",
    lead="Marketing efficiency ratio (MER) is total revenue divided by total marketing spend. It's the one number every channel's attribution can't argue with.",
    widget=r'''
<div class="cols">
  <div>
    <h3>Last period</h3>
    <div class="fields">
      <label>Total revenue<span class="affix" data-affix="$"><input type="number" min="0" step="any" id="rev" value="200000"></span><span class="hint">All revenue for the period, every channel.</span></label>
      <label>Total marketing spend<span class="affix" data-affix="$"><input type="number" min="0" step="any" id="spend" value="40000"></span><span class="hint">All paid media, plus agency and creative costs if you want a fully loaded MER.</span></label>
    </div>
    <h3>Your targets</h3>
    <div class="fields">
      <label>Gross margin<span class="affix pct" data-affix="%"><input type="number" min="0" max="100" step="any" id="margin" value="55"></span></label>
      <label>Profit goal after marketing<span class="affix pct" data-affix="%"><input type="number" min="0" max="100" step="any" id="goal" value="15"></span><span class="hint">As a % of revenue.</span></label>
    </div>
  </div>
  <div>
    <h3>Results</h3>
    <div class="results">
      <div class="stat"><small>Your MER</small><strong id="mer">–</strong></div>
      <div class="stat"><small>Target MER</small><strong id="target">–</strong></div>
      <div class="stat"><small>Break-even MER</small><strong id="be">–</strong></div>
      <div class="stat accent"><small>Marketing % of revenue</small><strong id="share">–</strong></div>
      <div class="stat accent"><small>Profit after marketing</small><strong id="profit">–</strong></div>
      <div class="stat accent"><small>Max spend at target</small><strong id="maxSpend">–</strong></div>
    </div>
    <p class="verdict" id="verdict"></p>
  </div>
</div>''',
    script=r'''
bind(["rev", "spend", "margin", "goal"], () => {
  const rev = num("rev"), spend = num("spend"), m = num("margin") / 100, g = num("goal") / 100;
  const mer = spend > 0 ? rev / spend : NaN, be = m > 0 ? 1 / m : NaN, target = m > g ? 1 / (m - g) : NaN;
  $("mer").textContent = times(mer); $("be").textContent = times(be); $("target").textContent = times(target);
  $("share").textContent = pct(rev > 0 ? spend / rev * 100 : NaN);
  $("profit").textContent = money(rev * m - spend);
  $("maxSpend").textContent = money(Number.isFinite(target) ? rev / target : NaN);
  if (!Number.isFinite(mer)) verdict("verdict", "", "Enter marketing spend to see your MER.");
  else if (!Number.isFinite(target)) verdict("verdict", "bad", "Your profit goal is higher than your gross margin, so no amount of marketing can reach it.");
  else if (mer >= target) verdict("verdict", "good", `Ahead of target: you could spend up to ${money(rev / target - spend)} more at this revenue and still hit a ${pct(g * 100)} profit.`);
  else if (mer >= be) verdict("verdict", "warn", `Profitable but below target: you're ${pct((target - mer) / target * 100)} short of the ${times(target)} MER your profit goal needs.`);
  else verdict("verdict", "bad", `Below break-even: marketing costs more than the gross profit it brings in. You need at least ${times(be)}.`);
});''',
    sections=[
        ("What is MER?", r'''
<p><strong>MER (marketing efficiency ratio)</strong>, sometimes called blended ROAS, compares <em>all</em> revenue with <em>all</em> marketing spend for the same period. It ignores which channel claims credit for a sale, which makes it the most reliable way to judge whether marketing as a whole is working.</p>
<p>Every ad platform measures its own ROAS with its own attribution rules, and their claims usually add up to more sales than you actually made. MER is the reality check.</p>'''),
        ("How to calculate MER and your MER target", r'''
<div class="formula">MER = total revenue ÷ total marketing spend<br>Break-even MER = 1 ÷ gross margin<br>Target MER = 1 ÷ (gross margin − profit goal)</div>
<p>Example: $200,000 of revenue on $40,000 of marketing is a <strong>5.0× MER</strong>. With a 55% margin and a 15% profit goal, the target is 1 ÷ (0.55 − 0.15) = <strong>2.5×</strong>, so this business has room to spend more.</p>'''),
        ("MER vs ROAS", r'''
<table>
  <tr><th></th><th>ROAS</th><th>MER</th></tr>
  <tr><td>Revenue counted</td><td>Revenue attributed to one channel or campaign</td><td>All revenue</td></tr>
  <tr><td>Spend counted</td><td>That channel's ad spend</td><td>All marketing spend</td></tr>
  <tr><td>Best for</td><td>Optimising inside a platform</td><td>Setting budgets and judging overall health</td></tr>
  <tr><td>Weakness</td><td>Double counting, attribution bias</td><td>Doesn't show which channel drove growth</td></tr>
</table>
<p>Use both: MER to decide <em>how much</em> to spend, ROAS to decide <em>where</em>.</p>'''),
        ("Why we built it", r'''
<p>When a client runs search, social and email at once, each platform claims the same customers. We report MER alongside platform numbers every month so budget decisions are based on the money that actually arrived in the bank.</p>'''),
    ],
    faqs=[
        ("What should count as marketing spend?", "At minimum, all paid media. For a fully loaded MER, add agency fees, creative production and marketing software."),
        ("What's a good MER?", "Anything above your target MER. A business with a 70% margin can thrive at 2×; one with a 30% margin may need 5× or more."),
        ("Should I include repeat-customer revenue?", "Yes. MER uses total revenue. If you want to see the cost of acquiring new customers only, track new-customer revenue separately."),
    ],
    related=["roas-calculator", "ppc-roi-calculator", "utm-builder"],
)

TOOLS = [ROAS, PPC_ROI, ADS_BUDGET, CTR_CPC, ADS_PREVIEW, META_AUDIT, MER]
