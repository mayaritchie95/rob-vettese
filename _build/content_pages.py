"""Page content for the inner pages. Wording is Rob's voice: plain, honest, no hype."""

BUYER_FAQ = [
    ("How much do I need for a down payment in Ontario?",
     "For homes under $1.5 million, the minimum is 5% of the first $500,000 and 10% of the portion above that. At $1.5 million or more, you need at least 20%. With less than 20% down, mortgage default insurance is required. A lender or mortgage broker can confirm what applies to you."),
    ("Does it cost anything to work with a buyer's agent?",
     "In most sales, the seller's brokerage shares its commission with the buyer's brokerage, so many buyers pay nothing directly. Your buyer representation agreement sets out what my brokerage is paid and what happens if a seller offers less. We'll go through it together before you sign anything."),
    ("How much should I budget for closing costs?",
     "Plan on roughly 1.5% to 4% of the purchase price, on top of your down payment. Ontario land transfer tax is usually the largest item, and first-time buyers may qualify for a refund of up to $4,000. Legal fees, title insurance, an inspection and adjustments make up most of the rest."),
    ("How long does it take to buy a home?",
     "The search can take a few weeks or a few months, depending on what you're looking for and the market. Once an offer is accepted and the conditions are removed, closing is usually 30 to 90 days later, set by the date in your offer."),
    ("Should I buy first or sell first?",
     "Selling first means you know your budget, but you may need a short-term place to live. Buying first locks in your next home, but you could carry two properties for a while. We'll weigh your finances, the market and your comfort with risk before you decide."),
    ("Do I need a home inspection?",
     "I recommend one on almost every purchase. An inspection condition gives you time to learn about the home's condition before you're committed. In competitive situations, a pre-offer inspection can be an option. We'll talk through the trade-offs for each home."),
]

SELLER_FAQ = [
    ("How do you decide what my home is worth?",
     "I prepare a comparative market analysis: homes like yours that recently sold, homes on the market now, and listings that expired without selling. Then I adjust for size, condition, lot, upgrades and location, and give you an honest, realistic price range."),
    ("What does it cost to sell a home?",
     "The main costs are commission, as set out in your listing agreement, plus HST; legal fees; any mortgage discharge penalty; and moving and prep costs. In Ontario, the buyer pays land transfer tax, not the seller. I'll prepare a net proceeds sheet with your real numbers so you know what you'll walk away with."),
    ("When is the best time to sell in Niagara?",
     "Spring usually brings the most buyers, but there's also more competition. The best time is when your home is ready and the plan fits your life. I'll share current local data so you can decide with realistic expectations."),
    ("Do I have to leave during showings?",
     "It's strongly recommended. Buyers relax, stay longer and picture themselves living there when the owners are out. Showings are booked through an online system, and you approve each time."),
    ("What if my home doesn't sell?",
     "We review feedback, showing numbers and the market regularly. If something needs to change, whether it's price, presentation or marketing, I'll tell you straight."),
    ("Can I sell a home with a tenant in it?",
     "Yes, but tenants have rights under Ontario law. You need to give proper notice for showings and for any request that the tenant move out. We'll plan the timing around those rules from the start."),
]

INVESTOR_FAQ = [
    ("How much down payment do I need for a rental property?",
     "For a property you won't live in, lenders generally require at least 20% down. If you'll live in one unit of a two- to four-unit property, smaller down payments may be available. Rules and lender policies change, so confirm the current options with your mortgage broker before you shop."),
    ("What's a good first investment property?",
     "It depends on your budget, time and goals. A single-family rental is the simplest to finance and manage. A duplex or a house with a legal second unit spreads the risk across more than one rent. We'll look at what fits your situation and run the numbers on each option."),
    ("Can I add a second or third unit to a property?",
     "Ontario now allows up to three units on many urban residential lots, but zoning, building permits, the Building Code and the Fire Code all apply, and every municipality has its own details. Confirm with the municipality, and get a realistic construction budget, before you buy with a plan to add units."),
    ("How much can I raise the rent?",
     "For most units in Ontario, rent can go up once every 12 months, with at least 90 days' written notice on the proper form, and by no more than the yearly provincial guideline. Units first occupied for residential purposes after November 15, 2018 are generally exempt from the guideline, but the 12-month and notice rules still apply."),
    ("Do you help find and screen tenants?",
     "Yes. I help with leasing: marketing the unit, showings, applications, credit and reference checks, and placing a tenant using consistent, written criteria that follow Ontario's Human Rights Code."),
    ("Is rental income taxable?",
     "Yes. Rental income must be reported, and many expenses can be deducted against it. Selling a rental property can also trigger tax. Talk to an accountant before you buy, so the ownership structure and record-keeping are set up properly from day one."),
]


def run(b):
    legal(b)
    not_found(b)
    A, steps, faq, tools, quote, icards, dots, cta = b.a, b.steps, b.faq, b.tools, b.quote, b.icards, b.dots, b.cta
    tiles, band_steps, band_cards, split, quote_band, faq_section = b.tiles, b.band_steps, b.band_cards, b.split, b.quote_band, b.faq_section
    BTN_CALL = f'<a href="{b.TEL}" class="btn line-light">Call {b.PHONE}</a>'

    # ------------------------------------------------------------ BUYING
    body = f'''<section class="blk prose rv-up">
<h2>Buying a Home in Niagara and Surrounding Areas</h2>
<p>Whether it's your first home, your next home or a move from the GTA, buying should feel exciting, not overwhelming. My job is simple: help you find the right home, negotiate the best possible terms, and guide you with a clear plan at every step.</p>
<p>I work with buyers across the Niagara Region, Hamilton, Burlington and the GTA. As an investor myself, I'll also give you an honest take on resale value, rental potential and the true cost of a home, not just its list price.</p>
</section>
{b.guide_card('buyers', 'My step-by-step handbook for buying a home in Ontario, from budget and pre-approval to closing day. No jargon, no surprises.', 'Budget · Pre-Approval · Searching · Offers · Conditions · Closing Costs · First-Time Buyer Incentives · Common Mistakes')}
<section class="blk"><h2>Buyer Tools</h2>
{tiles([("i-search", "Search Listings", "Every MLS® listing, filtered your way", "recip.html"),
        ("i-pin", "Map Search", "Explore homes neighbourhood by neighbourhood", "map-search.html"),
        ("i-bell", "Home Finder", "Tell me what you want and I'll send matches", "home-finder.html"),
        ("i-calc", "Mortgage Calculator", "Estimate your monthly payment", "mortgage-calculator.html"),
        ("i-home", "Property Tax Calculator", "Annual taxes in Niagara, Hamilton, Burlington or Markham", "mortgage-calculator.html#taxcalc")])}
</section>'''
    split_buying = split('buy.jpg', 'Why Work With Me', 'Honest Advice, Start to Finish', '<p>I\'ll tell you what I really think about every home we see, including the ones that aren\'t right for you.</p><ul class="dots"><li>Pricing guidance based on real comparable sales</li><li>An investor\'s eye for resale value and hidden costs</li><li>Trusted lenders, lawyers, inspectors and trades</li><li>Clear updates at every step, so nothing catches you off guard</li></ul><div class="btns"><a href="contact.html?interest=Buying" class="btn">Book a Consultation<svg><use href="#i-arrow"/></svg></a></div>', alt='Couple looking at a home')
    bands_buying = band_steps('Step by Step', "How We'll Work Together", None, [("Talk About Your Goals", "Budget, must-haves, neighbourhoods and timing. We figure out what really matters to you, and what you can comfortably afford, not just what a bank will approve."),
        ("Get Pre-Approved", "Speak with a lender or mortgage broker so you know your price range before you start touring. I can connect you with trusted local mortgage professionals."),
        ("Search and Tour", "I'll set up listing alerts, send you homes that fit, book showings and give you my honest take on each one, including red flags and resale factors."),
        ("Offer and Negotiate", "We review comparable sales together, decide on price, deposit and conditions, and I negotiate on your behalf."),
        ("Conditions to Closing", "Financing, inspection and paperwork. I keep everything on track with your lender, lawyer and inspector until you get the keys.")]) + split_buying + quote_band('dusk-1.jpg', "Buying a home can be overwhelming, but Rob made it look easy.", "Keydler G. · Buyer") + faq_section(BUYER_FAQ)
    b.build('buying.html', 'Buying a Home in Niagara | Rob Vettese, REALTOR®',
            "Buying a home in Niagara, Hamilton, Burlington or the GTA? Rob Vettese explains every step, from pre-approval to closing day. Free Buyer's Guide.",
            [('Buy', None)], 'Buying a Home', 'Clear guidance from pre-approval to closing day, so you can buy with confidence.',
            'dusk-4.jpg', body, bands=bands_buying, schema=b.faq_schema(BUYER_FAQ),
            after=cta('Ready to Start Your Search?', "Let's sit down, talk about your goals and map out your search. No pressure, no obligation.",
                      A('contact.html?interest=Buying', 'Book a Consultation', 'btn cream') + A('home-finder.html', 'Home Finder', 'btn line-light', False)))

    # ------------------------------------------------------------ SELLING
    body = f'''<section class="blk prose rv-up">
<h2>Selling Your Home, With a Clear Plan</h2>
<p>Selling your home is a big move, financially and personally. My job is to get you the highest possible price, on your timeline, with honest advice and regular updates along the way.</p>
<p>That starts with realistic pricing based on what's actually selling near you, a plan to get your home ready, and marketing built for how buyers search today.</p>
</section>
{b.guide_card('sellers', 'Everything you need to know before you list: pricing, preparation, marketing, offers, costs and closing day.', 'Pricing · Room-by-Room Prep · Marketing · Showings · Offers · Costs to Sell · Documents · Closing')}
<section class="blk"><h2>Seller Tools</h2>
{tiles([("i-val", "Home Evaluation", "Find out what your home could sell for today", "home-evaluation.html"),
        ("i-sold", "What Did My Neighbour Sell For?", "I'll pull the sold data for any address", "neighbour-sold.html"),
        ("i-chart", "Marketing Strategy", "How I market your home, step by step", "marketing-strategy.html"),
        ("i-home", "Property Tax Calculator", "Useful when you're planning your next move", "mortgage-calculator.html#taxcalc")])}
</section>'''
    split_selling = split('sell.jpg', 'Why Work With Me', 'Priced Right, Presented Well', '<p>Much of a sale is decided before the first showing: the price, the preparation and the first impression online.</p><ul class="dots"><li>A 100% list-to-sell ratio in 2026</li><li>A market analysis built on real sales near you</li><li>A room-by-room prep plan, and help finding trades</li><li>Professional photos, video, floor plans and social media</li><li>Honest feedback and regular updates while you\'re listed</li></ul><div class="btns"><a href="marketing-strategy.html" class="btn">See the Marketing Plan<svg><use href="#i-arrow"/></svg></a></div>', alt='Exterior of a modern farmhouse-style home')
    bands_selling = band_steps('Step by Step', 'The Selling Process', None, [("Pricing Consultation", "We walk through your home, talk about your goals and timing, and I prepare a market analysis with a realistic price range for today's market."),
        ("Get Market-Ready", "We decide what's worth doing before you list, and what isn't. If you need trades or a stager, I can connect you with people I trust."),
        ("Launch the Marketing", "A marketing plan tailored to your home, drawing on professional photos and video, floor plans, MLS® and realtor.ca, social media and agent outreach."),
        ("Showings and Feedback", "Buyer agents book through an online system, you approve each time, and I share feedback so we can adjust if needed."),
        ("Offers and Negotiation", "We review every offer together, line by line, and I negotiate the best terms: price, deposit, conditions and closing date."),
        ("Sold to Closed", "Your lawyer takes the lead on closing, and I stay with you through conditions, buyer visits and closing day.")]) + split_selling + quote_band('listing-2.jpg', "One of the things we appreciated most was his honest advice on pricing our home realistically for the current market.", "Teresa B. · Seller, Ridgeway") + faq_section(SELLER_FAQ)
    b.build('selling.html', 'Selling Your Home in Niagara | Rob Vettese, REALTOR®',
            "Selling in Niagara, Hamilton, Burlington or the GTA? Honest pricing, a clear plan and full marketing from Rob Vettese. Free Seller's Guide and home evaluation.",
            [('Sell', None)], 'Selling Your Home', 'Honest pricing, a plan to get your home ready, and regular updates from listing to closing.',
            'listing-3.jpg', body, bands=bands_selling, schema=b.faq_schema(SELLER_FAQ),
            after=cta('Curious What Your Home Is Worth?', "Book a free, no-pressure pricing consultation. I'll come see your home and prepare a market analysis with your numbers.",
                      A('home-evaluation.html', 'Free Home Evaluation', 'btn cream') + A('contact.html?interest=Selling', 'Book a Consultation', 'btn line-light', False)))

    # ------------------------------------------------------------ INVESTING
    body = f'''<section class="blk prose rv-up">
<h2>Part of the Investment Team</h2>
<p>I work as part of the Investment Team, so you get more than a standard real estate service. When you're looking at an income property or a project, you have people around the table who analyze deals, renovate, build and manage property. Every decision starts with the numbers and a clear plan.</p>
<p>I've invested in real estate myself, and I've helped clients buy, lease and sell income properties across Niagara. I'll give you a straight answer on whether a deal works, including when it doesn't.</p>
</section>
{b.guide_card('investors', 'My plain-language guide to buying and running an income property in Ontario: strategy, property types, the numbers, financing, landlord rules and your first 90 days.', 'Strategy · Property Types · Running the Numbers · Financing · Closing Costs · Additional Units · Landlord Rules · Tenants')}
<section class="blk"><h2>What I Can Help With</h2>
{icards([("i-chart", "Deal Analysis", "Realistic rents, expenses, vacancy and cash flow, tested at today's rate and a higher one, before you make an offer."),
         ("i-home", "Property Types", "Single-family rentals, duplexes, houses with legal second units, condos and small multi-unit buildings."),
         ("i-val", "Value-Add and Construction", "Renovation planning, additional dwelling units, conversions and infill, with connections to trusted trades."),
         ("i-bell", "Leasing and Tenants", "Marketing, showings, screening and tenant placement using consistent, written criteria."),
         ("i-sold", "Portfolio Planning", "When to buy, hold, refinance or sell, and how each move fits your long-term goals."),
         ("i-calc", "Selling Investment Property", "Pricing, timing and tenant considerations when it's time to sell.")])}
</section>'''
    split_investing = split('invest.jpg', "An Investor's Perspective", 'Numbers First, Then the Property', '<p>I invest in real estate myself, so I look at every deal the way you will: what it costs to own, what it earns, and what could go wrong.</p><ul class="dots"><li>Realistic rents, vacancy and repairs in every analysis</li><li>Tested at today\'s rate and a higher one</li><li>Unit and renovation potential checked before you buy</li><li>Help finding and screening tenants</li></ul><div class="btns"><a href="#guide" class="btn">Read the Investor\'s Guide<svg><use href="#i-arrow"/></svg></a></div>', alt='Multi-unit residential buildings')
    bands_investing = band_steps('Step by Step', "How We'll Work Together", None, [("Set the Strategy", "Your goals, budget, time and comfort with risk. Cash flow, long-term growth, or a project you'll add value to."),
        ("Get Finance-Ready", "Pre-approval with a lender who understands rental properties, and a clear picture of your down payment, closing costs and reserves."),
        ("Find and Analyze", "I'll send you properties that fit, then we run the numbers on each one the same way, with realistic rents and every cost included."),
        ("Buy with Protection", "We write an offer with the right conditions: financing, inspection, and a review of leases and rental history where there are tenants."),
        ("Lease and Manage", "From marketing the unit to screening and placing a tenant, I help you start on the right foot.")]) + split_investing + quote_band('construction.jpg', "Rob has looked after our investment property for years and ensured that only the best tenants were selected.", "Jim G. · Investment Property Owner") + faq_section(INVESTOR_FAQ)
    b.build('investing.html', 'Real Estate Investing in Niagara | Rob Vettese, Investment Team',
            "Buy, lease and grow income properties in Niagara, Hamilton and the GTA with Rob Vettese and the Investment Team. Deal analysis, tenants and a free Investor's Guide.",
            [('Invest', None)], 'Investing in Real Estate', 'Income properties, value-add projects and long-term plans, built on realistic numbers.',
            'investments.jpg', body, bands=bands_investing, schema=b.faq_schema(INVESTOR_FAQ),
            after=cta("Let's Run the Numbers Together", "Thinking about a rental or a project? Send me the address or the idea, and we'll look at whether it works.",
                      A('contact.html?interest=Investing', 'Talk to Rob', 'btn cream') + A('#guide', "Investor's Guide", 'btn line-light', False)))

    # ------------------------------------------------------------ ABOUT
    body = f'''<section class="blk prose rv-up">
<h2>Hi, I'm Rob</h2>
<p>Buying, selling, or investing in property is one of the biggest decisions you'll make, and you deserve an advisor who brings both experience and perspective.</p>
<p>My real estate career began in 2017, when I started as a Leasing Representative at Orangelist while earning my Business Administration degree from Brock University. I became a licensed REALTOR® in 2020, and since then I've guided over 100 clients through a wide range of transactions, from first homes to luxury sales, earning several awards for my sales achievements.</p>
<p>In 2026, I had a 100% list-to-sell ratio.</p>
</section>
<section class="blk prose rv-up"><h2>How I Work</h2>
<p>As an investor myself, I look at every deal through both a practical and a financial lens. I make sure you understand each step, so you can move forward with confidence.</p>
{dots(["Honest advice grounded in local market data", "Negotiation focused on protecting your interests", "Every detail managed, from first conversation to closing day", "An investor's perspective on numbers and rental potential"])}
</section>
<section class="blk prose rv-up"><h2>Part of the Investment Team</h2>
<p>I work as part of the Investment Team, so clients looking at income properties or projects have people around the table who analyze deals, renovate, build and manage property.</p>
<p><a class="go-link" href="investing.html">Investing with Rob<svg><use href="#i-arrow"/></svg></a></p>
</section>
<section class="blk prose rv-up"><h2>Backed by RE/MAX</h2>
<p>I'm a REALTOR® with RE/MAX Niagara Realty Ltd., Brokerage, at 261 Martindale Rd. in St. Catharines. You get one-on-one service from me, with the reach and resources of the RE/MAX network behind every listing and every search.</p>
<div class="brk-card"><img src="assets/remax-niagara-white.webp" alt="RE/MAX Niagara Realty Ltd., Brokerage. Independently owned and operated." width="900" height="150" loading="lazy" decoding="async"></div>
<div class="btns" style="margin-top:28px">{A('contact.html', "Let's Connect")}{A('testimonials.html', 'Read Client Reviews', 'btn line', False)}</div>
</section>'''
    bands_about = band_cards('What You Can Expect', 'How I Work With Clients', None, [
        ('i-chart', 'Honest, Data-Backed Advice', 'Pricing and recommendations grounded in local sales, not guesswork, even when it isn\'t what you hoped to hear.'),
        ('i-phone', 'Clear Communication', 'Regular updates by phone, text or email, and straight answers to your questions.'),
        ('i-val', 'An Investor\'s Lens', 'A practical and financial look at every property: resale, rental potential and true costs.'),
        ('i-home', 'Every Detail Managed', 'From the first conversation to closing day, and still here when you need help after.')], 4) + split('contact.jpg', 'Local Roots', 'Rooted in Niagara, Connected to the GTA',
        '<p>Originally from Markham, I\'ve called Niagara home for more than 12 years, giving me strong local roots and close ties to the GTA. Outside of work, I stay active with fitness, golf, snowboarding, and cycling, pursuits that reflect the discipline and focus I bring to my business.</p><div class="btns"><a href="areas.html" class="btn">Areas I Serve<svg><use href="#i-arrow"/></svg></a></div>',
        alt='Waterfall and historic mill in autumn, Niagara Escarpment')
    b.build('about.html', 'About Rob Vettese | REALTOR®, RE/MAX Niagara Realty',
            'Meet Rob Vettese: REALTOR® since 2020, Brock University graduate, investor and member of the Investment Team with RE/MAX Niagara Realty Ltd., Brokerage in St. Catharines.',
            [('About', None)], 'About Rob', 'Honest advice, an investor\'s perspective, and service that continues long after closing day.',
            'dusk-1.jpg', body, bands=bands_about,
            schema={"@context": "https://schema.org", "@type": "Person", "name": "Rob Vettese", "jobTitle": "REALTOR®",
                    "worksFor": {"@type": "RealEstateAgent", "name": b.BROK}, "alumniOf": "Brock University", "telephone": "+1-416-540-0175", "email": b.EMAIL,
                    "url": b.DOMAIN + "/about.html", "sameAs": ["https://www.instagram.com/robvettese/", b.GBP]},
            after=cta("I Look Forward to Working With You", "Whether you're months away or ready now, I'm happy to answer your questions.",
                      A('contact.html', "Let's Talk", 'btn cream') + BTN_CALL))

    # ------------------------------------------------------------ TESTIMONIALS
    body = f'''<div class="sh rv-up" style="margin-bottom:40px"><div><span class="eyebrow">Client Reviews</span><h2>In My Clients' Words</h2></div>
<p class="lead">Buyers, sellers and investors I've had the chance to work with, in their own words. You can read more, or leave a review, on Google.</p></div>
<div class="tm-grid" id="rvAll"></div>
<div class="btns" style="margin-top:40px;justify-content:center"><a class="btn" href="{b.GBP}" target="_blank" rel="noopener">See Rob's Google Reviews<svg><use href="#i-arrow"/></svg></a></div>'''
    b.build('testimonials.html', 'Client Reviews | Rob Vettese, REALTOR® in Niagara',
            'Read reviews from buyers, sellers and investors who worked with Rob Vettese, RE/MAX Niagara Realty Ltd., Brokerage.',
            [('About', 'about.html'), ('Testimonials', None)], 'Testimonials', 'What clients say about working with me.',
            'dusk-5.jpg', body, aside=False,
            after=cta("Let's Talk About Your Goals", "Buying, selling or investing, I'd be glad to help.", A('contact.html', 'Book a Consultation', 'btn cream') + BTN_CALL))

    # ------------------------------------------------------------ CONTACT
    old = open(b.ROOT + '/index.html').read()
    ct = old[old.index('<section class="section pt0" id="contact">'):]
    ct = ct[ct.index('<div class="ct">'):ct.index('</section>')]
    ct = ct.rsplit('</div>', 1)[0]  # drop the wrap's closing div
    body = f'<div id="contact">{ct}</div>'
    b.build('contact.html', 'Contact Rob Vettese | REALTOR®, St. Catharines',
            'Call, text, email or send Rob Vettese a message. RE/MAX Niagara Realty Ltd., Brokerage, 261 Martindale Rd., Unit 14C, St. Catharines, ON.',
            [('Contact', None)], "Let's Talk", "Whether you're months away or ready now, I'm happy to answer your questions.",
            'contact.jpg', body, aside=False)

    # ------------------------------------------------------------ HOME EVALUATION
    f = (b.inp('he-addr', 'Property Address', 'Street address', True, True) +
         b.sel('he-city', 'Municipality', ['St. Catharines', 'Niagara Falls', 'Niagara-on-the-Lake', 'Welland', 'Thorold', 'Pelham', 'Fort Erie & Ridgeway', 'Port Colborne', 'Grimsby', 'Lincoln', 'Hamilton', 'Burlington', 'Markham', 'Elsewhere in the GTA', 'Other']) +
         b.sel('he-type', 'Property Type', ['Detached', 'Semi-Detached', 'Townhouse', 'Condo', 'Multi-Unit / Duplex', 'Rural / Acreage', 'Other']) +
         b.sel('he-beds', 'Bedrooms', ['1', '2', '3', '4', '5+']) + b.sel('he-baths', 'Bathrooms', ['1', '1.5', '2', '2.5', '3', '3.5+']) +
         b.sel('he-time', 'When Are You Thinking of Selling?', ['Just curious', 'Within 3 months', '3 to 6 months', '6 to 12 months', 'More than a year']) +
         b.inp('he-sqft', 'Approximate Size (Sq. Ft.)', 'Optional') +
         b.area('he-notes', 'Updates and Details', 'Renovations, roof, furnace, finished basement, anything I should know…') + b.contact_fields('he'))
    body = f'''<section class="blk prose rv-up"><h2>What's My Home Worth?</h2>
<p>Online estimates can be off by a lot, because they can't see your home. I'll look at recent comparable sales, what's on the market near you and your home's condition and upgrades, then send you an honest, realistic price range. No pressure, and no obligation to list.</p></section>
{b.form('evalForm', 'Home Evaluation Request', 'Request Your Free Home Evaluation', "Tell me about your home and I'll get back to you personally.", f, 'Request My Evaluation')}'''
    bands_tool = band_cards('Your Evaluation', "What You'll Get", None, [("i-chart", "Recent Comparable Sales", "Homes like yours that sold nearby, and how long they took."),
         ("i-search", "Current Competition", "What buyers can choose from right now, and how your home compares."),
         ("i-val", "A Realistic Price Range", "An honest range for today's market, not just the number you want to hear."),
         ("i-calc", "Your Net Proceeds", "If you're thinking of selling, an estimate of what you'd walk away with.")], 4)
    b.build('home-evaluation.html', 'Free Home Evaluation | What Is My Home Worth? | Rob Vettese',
            "Find out what your home is worth in today's market. A free, no-obligation home evaluation for Niagara, Hamilton, Burlington and the GTA from Rob Vettese.",
            [('Sell', 'selling.html'), ('Home Evaluation', None)], 'Free Home Evaluation', 'An honest price range for your home, based on real sales near you.',
            'listing-1.jpg', body, bands=bands_tool)

    # ------------------------------------------------------------ NEIGHBOUR SOLD
    f = (b.inp('ns-addr', 'Address or Street', 'e.g. 12 Maple Ave, or Maple Ave', True, True) +
         b.sel('ns-city', 'Municipality', ['St. Catharines', 'Niagara Falls', 'Niagara-on-the-Lake', 'Welland', 'Thorold', 'Pelham', 'Fort Erie & Ridgeway', 'Port Colborne', 'Grimsby', 'Lincoln', 'Hamilton', 'Burlington', 'Markham', 'Other']) +
         b.sel('ns-why', "I'm Asking Because", ['I live nearby and I\'m curious', "I'm thinking of selling", "I'm thinking of buying in the area", 'Other']) +
         b.contact_fields('ns'))
    body = f'''<section class="blk prose rv-up"><h2>What Did My Neighbour Sell For?</h2>
<p>Saw a SOLD sign on your street? Sold prices aren't always easy to find online. Send me the address or the street, and I'll pull the sold data from MLS® and send it to you personally, along with a few other recent sales nearby for context.</p></section>
{b.form('soldForm', 'Neighbour Sold Price Request', 'Request Sold Prices', "I'll reply personally, usually within one business day.", f, 'Send My Request')}'''
    bands_tool = band_cards('Sold Prices', "Why It's Worth Knowing", None, [("i-val", "Know Your Home's Value", "Nearby sales are the best guide to what your own home could sell for."),
         ("i-chart", "Follow Your Market", "See whether prices on your street are moving up, down or holding steady."),
         ("i-home", "Plan Your Next Move", "Useful whether you're thinking of selling, buying nearby or refinancing.")], 3)
    b.build('neighbour-sold.html', 'What Did My Neighbour Sell For? | Sold Prices | Rob Vettese',
            'Curious what a home on your street sold for? Rob Vettese will pull the sold data from MLS® and send it to you personally.',
            [('Sell', 'selling.html'), ('Neighbour Sold Prices', None)], 'What Did My Neighbour Sell For?', 'Sold prices on your street, sent to you personally.',
            'listing-2.jpg', body, bands=bands_tool)

    # ------------------------------------------------------------ MARKETING
    body = f'''<section class="blk prose rv-up"><h2>How I Market Your Home</h2>
<p>Today's buyers find homes on their phones, so that's where I put yours. I offer a full listing package, not just a sign and an MLS® entry, and we'll choose the pieces that fit your home. It all starts with a pricing strategy built on real sales.</p></section>
<section class="blk"><h2>Luxury Listings</h2><p style="font-size:16.5px;line-height:1.75;margin-top:14px">For luxury listings, I can also add cinematic video, lifestyle storytelling about the home and the area, and targeted outreach to out-of-town buyers from the GTA and beyond.</p></section>
<section class="blk"><h2>From Prep to Offers</h2>
{steps([("Price It Right", "A comparative market analysis sets a price that brings buyers in during the first two weeks, when interest is highest."),
        ("Prepare and Stage", "A room-by-room plan, from decluttering and small repairs to a full stage, partial stage or a simple consult."),
        ("Launch", "Photos, video, floor plans and listing copy are ready before your home goes live, so it makes a strong first impression."),
        ("Showings and Feedback", "Buyer agents book online, you approve each time, and I share feedback so we can adjust if needed."),
        ("Offers", "Set offer date or offers any time, chosen for your home and the market. We review every offer together.")])}
</section>'''
    bands_mk = band_cards('What\'s Included', 'The Marketing Package', 'I offer a full listing package, and we\'ll choose what fits your home and your goals.', [("i-val", "Professional Photography", "Edited and ready for every platform."),
         ("i-search", "Video Walkthrough", "Built for Instagram Reels and short-form video."),
         ("i-pin", "Drone Photos and Video", "The lot, the neighbourhood and nearby water or wine country."),
         ("i-area", "Floor Plans", "So buyers understand the layout before they visit."),
         ("i-home", "MLS® and realtor.ca", "Syndicated to major real estate sites."),
         ("i-ig", "Social Media Campaign", "On Instagram and Facebook."),
         ("i-chart", "RE/MAX Network Exposure", "To agents and their buyers."),
         ("i-bell", "Open Houses and Agent Outreach", "With sign-in and follow-up, plus outreach to local agents with active buyers.")], 4)
    b.build('marketing-strategy.html', 'How I Market Your Home | Marketing Strategy | Rob Vettese',
            'Professional photos, video, drone, floor plans, MLS®, social media and RE/MAX network exposure. How Rob Vettese markets your home in Niagara and beyond.',
            [('Sell', 'selling.html'), ('Marketing Strategy', None)], 'Marketing Strategy', 'A full listing package, built for how buyers search today.',
            'hero-1600.jpg', body, bands=bands_mk,
            after=cta("Let's Talk About Your Home", "Book a free pricing consultation and I'll walk you through the plan for your home.",
                      A('home-evaluation.html', 'Free Home Evaluation', 'btn cream') + A('contact.html?interest=Selling', 'Book a Consultation', 'btn line-light', False)))

    # ------------------------------------------------------------ HOME FINDER
    f = (b.checks('Areas', 'Areas', ['St. Catharines', 'Niagara Falls', 'Niagara-on-the-Lake', 'Welland', 'Thorold', 'Pelham', 'Fort Erie & Ridgeway', 'Port Colborne', 'Grimsby & Lincoln', 'Hamilton', 'Burlington', 'Markham / GTA']) +
         b.sel('hf-type', 'Property Type', ['Any', 'Detached', 'Semi-Detached', 'Townhouse', 'Condo', 'Multi-Unit / Investment', 'Rural / Acreage']) +
         b.sel('hf-beds', 'Bedrooms (Minimum)', ['Any', '1+', '2+', '3+', '4+', '5+']) +
         b.inp('hf-min', 'Minimum Price', '$') + b.inp('hf-max', 'Maximum Price', '$') +
         b.sel('hf-time', 'Timeline', ['Ready now', 'Within 3 months', '3 to 6 months', '6 to 12 months', 'Just browsing']) +
         b.sel('hf-pre', 'Pre-Approved?', ['Not yet', 'Yes', 'In progress', 'Paying cash']) +
         b.area('hf-must', 'Must-Haves', 'Garage, yard, main-floor bedroom, school area, in-law suite…') + b.contact_fields('hf'))
    body = f'''<section class="blk prose rv-up"><h2>Find the Right Home, Sooner</h2>
<p>Tell me what you're looking for and I'll set up a search that sends you matching listings as soon as they hit the market. I'll also flag homes worth a closer look, and ones worth skipping.</p></section>
{b.form('finderForm', 'Home Finder Request', 'Set Up My Home Finder', 'Choose as much or as little as you like. I\'ll follow up personally.', f, 'Start My Search')}
<section class="blk"><h2>Prefer to Browse?</h2>
{tools([("i-search", "Search Listings", "Every MLS® listing, filtered your way", "recip.html"), ("i-pin", "Map Search", "Explore by neighbourhood", "map-search.html")])}
</section>'''
    b.build('home-finder.html', 'Home Finder | New Listings Sent to You | Rob Vettese',
            'Tell Rob Vettese what you want in a home and get matching MLS® listings as soon as they hit the market, in Niagara, Hamilton, Burlington and the GTA.',
            [('Buy', 'buying.html'), ('Home Finder', None)], 'Home Finder', 'New listings that match what you want, sent to you first.',
            'dusk-5.jpg', body)

    # ------------------------------------------------------------ CALCULATORS
    calc = open(b.ROOT + '/_build/calc_snippet.html').read()
    body = f'''<div class="sh rv-up" style="margin-bottom:40px"><div><span class="eyebrow">Resource Centre</span><h2>Plan the Numbers</h2></div>
<p class="lead">Estimate your monthly mortgage payment and your annual property taxes. Both are estimates only; your lender, lawyer and municipality have the final numbers.</p></div>
{calc}
<div class="btns" style="margin-top:40px;justify-content:center">{A('contact.html?interest=Buying', 'Talk to Rob')}{A('buying.html#guide', "Buyer's Guide", 'btn line', False)}</div>'''
    b.build('mortgage-calculator.html', 'Mortgage & Property Tax Calculator | Ontario | Rob Vettese',
            'Estimate your monthly mortgage payment with Canadian semi-annual compounding, and your annual property taxes in St. Catharines, Hamilton, Burlington or Markham.',
            [('Buy', 'buying.html'), ('Mortgage Calculator', None)], 'Mortgage &amp; Property Tax Calculators', 'Estimate your payment and taxes before you start your search.',
            'alerts.jpg', body, aside=False)

    # ------------------------------------------------------------ IDX
    IDX_SEARCH = 'https://idx.myrealpage.com/wps/rest/67716/l/idx2/recip/tmpl~v2,idx_v2_map_pos~43.174295648745584%7C-79.27433400000001,idx_v2_map_radius~2/-/idx.browse.searchform/in.js'
    IDX_MAP = 'https://idx.myrealpage.com/wps/rest/67716/l/idx2/recip/tmpl~v2,idx_v2_map_pos~43.17429829749145%7C-79.27433400000001,idx_v2_map_radius~2/-/idx.search/in.js'
    GUARD = open(b.ROOT + '/_build/idx_guard.html').read()
    note = '<p class="idx-note">Listing data is provided by the MLS® system and is deemed reliable but not guaranteed. Not intended to solicit buyers or sellers currently under contract.</p>'
    b.build('recip.html', 'Search MLS® Listings | Niagara, Hamilton & GTA | Rob Vettese',
            'Search MLS® listings for homes for sale across Niagara, Hamilton, Burlington and the GTA with Rob Vettese, RE/MAX Niagara Realty Ltd., Brokerage.',
            [('Properties', None), ('Search Listings', None)], 'Search Listings', 'Every MLS® listing across Niagara and beyond.', None,
            f'<div class="mrp-embed"><script id="mrpscript" src="{IDX_SEARCH}" async></script></div>{note}', aside=False, plain=True)
    b.build('map-search.html', 'Map Search | Homes for Sale in Niagara | Rob Vettese',
            'Explore homes for sale on a map, neighbourhood by neighbourhood, across Niagara, Hamilton, Burlington and the GTA.',
            [('Properties', 'recip.html'), ('Map Search', None)], 'Map Search', 'Explore homes for sale neighbourhood by neighbourhood.', None,
            f'<div class="mrp-embed"><script id="mrpscript" src="{IDX_MAP}" async></script></div>{note}', aside=False, plain=True)

    # ------------------------------------------------------------ AREAS
    AREAS = [
        ('homes-for-sale-niagara.html', 'Niagara Region', 'areas.jpg',
         'Home for more than 12 years, with my office in St. Catharines.',
         ["The Niagara Region is made up of 12 municipalities between Lake Ontario and Lake Erie, from big-city amenities in St. Catharines and Niagara Falls to wine country, lakeside towns and rural properties.",
          "It's where I live and work, and where most of my clients buy, sell and invest. I help families who already live here, and families moving from the GTA, Hamilton or Burlington for more space, a slower pace or a shorter drive to the water."],
         [('St. Catharines', 'Niagara\'s largest city, home to Brock University, with established neighbourhoods, newer subdivisions and lakefront in Port Dalhousie.'),
          ('Niagara Falls', 'Tourism, a busy downtown core and a wide range of homes, from older character houses to newer communities.'),
          ('Niagara-on-the-Lake', 'Wine country, the historic Old Town and quieter rural roads, including estate and acreage properties.'),
          ('Welland', 'The canal city, with a mix of older homes, new builds and good access across the region.'),
          ('Thorold', 'Close to Brock University and St. Catharines, with family neighbourhoods and student rental demand.'),
          ('Pelham', 'Fonthill and surrounding communities, with a small-town feel and newer residential areas.'),
          ('Fort Erie & Ridgeway', 'Lake Erie shoreline, Crystal Beach and quiet residential streets near the Peace Bridge.'),
          ('Port Colborne', 'A Lake Erie harbour town with waterfront, beaches and a relaxed pace.'),
          ('Grimsby & Lincoln', 'West Niagara along the QEW, including Beamsville and Vineland, a short drive to Hamilton.'),
          ('West Lincoln & Wainfleet', 'Rural townships with farmland, acreages and small communities.')],
         'Niagara'),
        ('homes-for-sale-hamilton.html', 'Hamilton', 'dusk-1.jpg',
         'Buying, selling and investing in Hamilton, a short drive from Niagara along the QEW.',
         ["Hamilton sits at the western end of Lake Ontario, with the Niagara Escarpment, known locally as the Mountain, running through the city. Since amalgamation, it includes Ancaster, Dundas, Flamborough, Glanbrook and Stoney Creek, so the range of homes and neighbourhoods is wide.",
          "I help buyers and sellers in Hamilton, investors looking at rental properties near transit, hospitals and McMaster University, and families moving between Hamilton and Niagara."],
         [('Lower City', 'Downtown, the waterfront, and older neighbourhoods with character homes and multi-unit properties.'),
          ('Westdale', 'Tree-lined streets near McMaster University.'),
          ('The Mountain', 'Established and newer neighbourhoods above the escarpment.'),
          ('Ancaster', 'A historic village core, larger lots and newer communities.'),
          ('Dundas', 'A walkable small-town downtown in the valley, surrounded by escarpment trails.'),
          ('Stoney Creek', 'Lakeside and escarpment neighbourhoods on Hamilton\'s east end, close to Niagara.'),
          ('Waterdown & Flamborough', 'Growing communities and rural properties in the city\'s north.'),
          ('Binbrook & Glanbrook', 'Newer subdivisions with a quieter, more rural setting.')],
         'Hamilton'),
        ('homes-for-sale-burlington.html', 'Burlington', 'listing-1.jpg',
         'Helping buyers and sellers in Burlington, including those moving between Halton and Niagara.',
         ["Burlington is in Halton Region on the north shore of Lake Ontario, with a lakefront downtown, waterfront parks and GO train service on the Lakeshore West line.",
          "I help Burlington homeowners sell and buy, and I work with families comparing Burlington with Hamilton or Niagara, or moving from one to the other."],
         [('Downtown & Lakeshore', 'Lakefront living, Spencer Smith Park and a walkable downtown.'),
          ('Aldershot', 'Established neighbourhoods in the city\'s west end, close to Hamilton.'),
          ('Alton Village', 'A newer community in north Burlington, popular with families.'),
          ('Millcroft', 'Built around a golf course, with established family homes.'),
          ('Orchard', 'A newer neighbourhood with parks and trails.'),
          ('Tyandaga & Brant Hills', 'Established areas with mature trees near the escarpment.')],
         'Burlington'),
        ('homes-for-sale-gta.html', 'GTA & Markham', 'dusk-4.jpg',
         'Markham is where I grew up. I work with clients across the GTA, and with families moving between the GTA and Niagara.',
         ["I grew up in Markham, so the GTA is familiar ground. I help clients buy and sell in Markham and across the GTA, and I work with families timing a sale in the GTA with a purchase in Niagara, or the other way around.",
          "Moving between two markets takes planning: closing dates, financing, and sometimes bridge financing to cover the gap. I'll help you line up both sides so the move goes smoothly."],
         [('Unionville', 'A historic Main Street and established neighbourhoods in central Markham.'),
          ('Cornell', 'A planned community in east Markham with newer homes and townhouses.'),
          ('Berczy Village', 'A family-oriented community in north Markham.'),
          ('Markham Village', 'The original Main Street Markham area, with older and newer homes.'),
          ('Box Grove', 'A newer community in southeast Markham, close to Highway 407 and the Rouge Valley.'),
          ('Legacy', 'A family-oriented community in north Markham with newer homes, parks and trails.'),
          ('Milliken Mills', 'An established community in south Markham near Steeles Avenue, with a wide range of shops and restaurants.'),
          ('Thornhill', 'Established neighbourhoods just north of Steeles Avenue, split between Markham and Vaughan.'),
          ('Across the GTA', 'Help buying and selling across the GTA, and moving between the GTA and Niagara.')],
         'the GTA'),
    ]
    for slug, name, img, lede, intro, towns, short in AREAS:
        tw = '<div class="towns-grid">' + ''.join(f'<div class="town rv-up"><h3>{t}</h3><p>{d}</p></div>' for t, d in towns) + '</div>'
        living = 'the Niagara Region' if name == 'Niagara Region' else name
        body = f'''<section class="blk prose rv-up"><h2>Living in {living}</h2>{''.join(f'<p>{p}</p>' for p in intro)}</section>
<section class="blk"><h2>Communities</h2>{tw}</section>
<section class="blk"><h2>How I Can Help in {short}</h2>
{tiles([("i-search", f"Search Homes for Sale", "Every MLS® listing, filtered by area", "recip.html"),
        ("i-val", "Free Home Evaluation", "What your home could sell for today", "home-evaluation.html"),
        ("i-sold", "Neighbour Sold Prices", "What homes on your street sold for", "neighbour-sold.html"),
        ("i-chart", "Investment Property Review", "Let's run the numbers on a rental", "investing.html")])}
</section>'''
        bands_area = split(img, 'Moving Here?', f'Buying or Selling in {living}', f'<p>Whether you\'re moving to {living}, within it, or out of it, we\'ll compare neighbourhoods, commute, schools and budget, and time your sale and purchase so the move goes smoothly.</p><ul class="dots"><li>Honest advice on neighbourhoods and pricing</li><li>Help timing a sale and a purchase</li><li>Trusted lenders, lawyers, inspectors and trades</li></ul><div class="btns"><a href="contact.html" class="btn">Talk to Rob<svg><use href="#i-arrow"/></svg></a></div>', reverse=True)
        b.build(slug, f'Homes for Sale in {name} | Rob Vettese, REALTOR®',
                f'Buying, selling or investing in {name}? Local advice, homes for sale and free home evaluations from Rob Vettese, RE/MAX Niagara Realty Ltd., Brokerage.',
                [('Areas', 'areas.html'), (name, None)], name, lede, img, body, bands=bands_area,
                schema={"@context": "https://schema.org", "@type": "RealEstateAgent", "name": "Rob Vettese, " + b.BROK, "areaServed": name,
                        "telephone": "+1-416-540-0175", "url": b.DOMAIN + "/" + slug},
                after=cta(f'Thinking of a Move in {short[0].upper() + short[1:]}?', "Let's talk about your plans, your timing and what's happening in the market right now.",
                          A('contact.html', 'Book a Consultation', 'btn cream') + A('recip.html', 'Search Listings', 'btn line-light', False)))

    cards = ''.join(f'<a class="area-card rv-up" href="{slug}"><div class="img"><img src="assets/photos/{img}" alt="" loading="lazy" decoding="async"></div><div class="b"><h3>{name}</h3><p>{lede}</p><span class="go-link">Explore {short}<svg><use href="#i-arrow"/></svg></span></div></a>'
                    for slug, name, img, lede, intro, towns, short in AREAS)
    b.build('areas.html', 'Areas I Serve | Niagara, Hamilton, Burlington & GTA | Rob Vettese',
            'Rob Vettese helps clients buy, sell and invest across the Niagara Region, Hamilton, Burlington, Markham and the GTA, from his office in St. Catharines.',
            [('Areas', None)], 'Areas I Serve', 'My office is in St. Catharines, and I help clients across the Niagara Region and surrounding areas.',
            'areas.jpg', f'<div class="areas-list">{cards}</div>', aside=False,
            after=cta("Not Sure Where to Look?", "Tell me what matters to you, and I'll help you compare areas honestly.", A('contact.html', 'Book a Consultation', 'btn cream') + BTN_CALL))


def legal(b):
    import json
    meta = json.load(open(b.ROOT + '/_build/legal/meta.json'))
    for n, m in meta.items():
        body = '<div class="legal-doc">' + open(b.ROOT + f'/_build/legal/{n}.html').read() + '</div>'
        b.build(f'{n}.html', m['title'], m['desc'], [('Legal', None), (m['h1'], None)], m['h1'], None, None, body, aside=False, plain=True)


def not_found(b):
    body = f'''<div style="max-width:640px"><p style="font-size:17px;line-height:1.7">The page you're looking for may have moved. Try one of these instead, or get in touch and I'll help you find it.</p>
{b.tools([("i-home", "Homepage", "Start from the beginning", "index.html"), ("i-search", "Search Listings", "Every MLS® listing", "recip.html"),
          ("i-val", "Free Home Evaluation", "What your home could sell for", "home-evaluation.html"), ("i-mail", "Contact Rob", "Call, text or send a message", "contact.html")])}</div>'''
    b.build('404.html', 'Page Not Found | Rob Vettese', 'The page you were looking for could not be found.', [('Page Not Found', None)],
            'Page Not Found', "Sorry, that page doesn't exist.", None, body, aside=False, plain=True)
    b.BUILT.remove('404.html')
    p = b.ROOT + '/404.html'
    s = open(p).read().replace('content="index, follow, max-image-preview:large"', 'content="noindex"')
    # links must work from any URL depth, so make them root-relative
    import re
    s = re.sub(r'(href|src)="(?!https?:|mailto:|tel:|#|/|data:)', r'\1="/', s)
    open(p, 'w').write(s)
