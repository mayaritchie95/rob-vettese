"""Guide content. Wording is Rob's, from his drafts; only structure and layout are added."""
import os


async def main(b):
    import sys
    which = sys.argv[1:] or ['buyers', 'sellers', 'investors']
    for w in which:
        await globals()[w](b)


def step(n, title, sid, body):
    return (f'<div class="step"><div class="n">{n}</div><h3 id="{sid}">{title}</h3></div>'
            f'<div class="step-body">{body}</div>')


async def buyers(b):
    ul, table, tip = b.ul, b.table, b.tip
    d = b.Doc("Buyer's Guide")

    # 1
    d.section('know', 'Start here: know what you want',
              'Buying a home goes more smoothly when you know your budget and priorities before you fall in love with a listing. This guide covers resale and new homes in Ontario, with notes for Niagara buyers. It is general information, not legal, tax or mortgage advice.')
    d.add('<h3>Answer these before you book a showing</h3>' + ul([
        '<strong>Why are you buying, and why now?</strong> A first home, more space, downsizing, a move to Niagara or an investment each point to different homes.',
        '<strong>How long will you stay?</strong> Buying and selling both cost money, so a short stay carries more risk.',
        '<strong>What monthly payment feels comfortable?</strong> This is often lower than the most a lender will approve.',
        '<strong>Where do you need to be?</strong> Think about commute, schools, family, healthcare, highway access and transit.',
        '<strong>What type of home suits you?</strong> Detached, semi, townhouse, condo or rural property.',
        '<strong>How much work will you take on?</strong> Move-in ready and fixer-upper are very different budgets.']))
    d.add('<h3>Needs, wants and deal-breakers</h3><p>Write your own list. If you are buying with someone, each of you should fill it in separately first.</p>')
    d.add(table(['Priority', 'Examples', 'Yours'], [
        ['<strong>Must have</strong>', 'Number of bedrooms, parking, main-floor bathroom, maximum commute', ''],
        ['<strong>Nice to have</strong>', 'Garage, finished basement, larger yard, updated kitchen', ''],
        ['<strong>Deal-breaker</strong>', 'Busy road, major foundation issues, restrictive condo rules', '']]))
    d.end()

    # 2
    steps = [('s1', 'Know your numbers'), ('s2', 'Get pre-approved'), ('s3', 'Work with a Realtor'),
             ('s4', 'Start the home search'), ('s5', 'Make a smart offer'), ('s6', 'Pay your deposit'),
             ('s7', 'Satisfy your conditions'), ('s8', 'Prepare for closing'), ('s9', 'Do your final walkthrough'),
             ('s10', 'Close and take possession')]
    d.section('process', 'The buying process, step by step',
              'Most purchases follow these ten steps, from knowing your numbers to keys in hand. Steps 1 to 4 happen at your own pace. From step 5 on, deadlines are set by your offer, often only days apart.',
              subs=[(sid, f'{i}. {t}') for i, (sid, t) in enumerate(steps, 1)])
    # subs in TOC are found by heading text; headings render without the number
    d.sections[-1] = (d.sections[-1][0], d.sections[-1][1], d.sections[-1][2], [(sid, t) for sid, t in steps])

    d.add(step(1, 'Know your numbers', 's1',
        '<p>Before you look at homes, work out what you can comfortably afford, not just what a bank will approve.</p>' + ul([
            '<strong>Credit score.</strong> It affects which mortgages you qualify for and the rate you pay. Check your report for errors well before you apply, and keep paying every bill on time.',
            '<strong>Monthly budget.</strong> Add up the mortgage payment, property tax, home insurance, utilities and maintenance. Condo buyers add monthly fees. Rural buyers add well, septic and fuel costs.',
            '<strong>Savings.</strong> You need three pots of money: the down payment, closing costs (roughly 1.5% to 4% of the price, see Taxes and closing costs), and an emergency buffer for repairs and moving.',
            "<strong>Your comfort number.</strong> Decide the monthly payment you can live with while still saving, travelling and handling surprises. Use that number, not the lender's maximum, to set your price range."]) +
        tip('Pro Tip', "Being approved for a certain amount doesn't mean you should spend it. My goal is to help you balance affordability with the lifestyle you want.")))

    d.add(step(2, 'Get pre-approved', 's2',
        "<p>A mortgage pre-approval is one of the most important steps in today's market. Meet a mortgage broker or lender before you shop.</p>"
        '<h4>Why it matters</h4>' + ul([
            'It confirms your true price range, so you only view homes you can buy.',
            'It strengthens your offer, because sellers see you have done the groundwork.',
            'It often holds an interest rate for a set period, protecting you if rates rise while you search.',
            "It helps you avoid surprises later, such as a debt or income issue you didn't know would matter."]) +
        '<h4>What to bring</h4>' + ul([
            'Government ID, a job letter and recent pay stubs.',
            'Two years of tax returns and Notices of Assessment, especially if you are self-employed.',
            'Proof of your down payment and a list of your debts.'], 'check') +
        '<h4>Rules to know</h4>' + ul([
            '<strong>Stress test:</strong> federally regulated lenders qualify you at the higher of 5.25% or your rate plus 2%.',
            '<strong>Minimum down payment:</strong> 5% on the first $500,000 and 10% on the portion above it, for homes under $1.5 million. At $1.5 million or more, you need at least 20%.',
            '<strong>Mortgage default insurance:</strong> required with less than 20% down.',
            '<strong>Amortization:</strong> first-time buyers and buyers of new builds can get 30 years on an insured mortgage, for a small extra premium. It lowers payments but raises total interest.']) +
        '<p class="note">A pre-approval is an estimate, not a guarantee of financing. Your lender still has to approve the specific home you buy (see step 7).</p>' +
        tip('Trusted Connections', 'I can connect you with trusted local mortgage professionals who explain your options clearly and help you choose the right strategy.')))

    d.add(step(3, 'Work with a Realtor', 's3',
        '<p>The right representation makes a measurable difference, especially in competitive markets.</p>'
        "<p><strong>How representation works in Ontario.</strong> A Realtor must give you and explain the RECO Information Guide before providing services. You then choose to become a client by signing a buyer representation agreement, or to stay a self-represented party. A self-represented party does not get an agent's advice or advocacy.</p>"
        '<h4>What I do for buyers</h4>' + ul([
            'Give you accurate local market insight and pricing guidance.',
            'Set up custom MLS® searches, plus off-market opportunities where available.',
            "Advise on offer strategy and negotiate on your behalf.",
            "Manage paperwork, deadlines and communication with the seller's side, your lender, your lawyer and your inspector.",
            'Protect your interests from your first showing to closing day.']) +
        "<p><strong>How I'm paid.</strong> In most sales, the seller's brokerage shares its commission with the buyer's brokerage, so many buyers pay nothing directly. Your representation agreement sets out what my brokerage is paid and what happens if a seller offers less. We'll go through it together before you sign.</p>" +
        tip('Before You Sign', 'Read the agreement closely: the services included, the term, the area it covers, and how the brokerage is paid.')))

    d.add(step(4, 'Start the home search', 's4',
        '<p>We begin with a strategy session to define your goals, budget and must-haves, using your needs, wants and deal-breakers list.</p>'
        '<h4>From there, I help you</h4>' + ul([
            'Narrow down neighbourhoods and property types that fit your budget and commute.',
            'Set up listing alerts so you see new homes as soon as they hit the market.',
            'Tour homes that truly fit your needs, not just ones that look good online.',
            'Compare recent sold prices, so you know what homes are really worth.',
            'Spot red flags, such as signs of water damage, an aging roof or furnace, or rental equipment.',
            'Weigh resale factors like location, layout and parking, even for a long-term home.',
            "Adjust the plan as we learn what works and what doesn't."]) +
        tip('No Pressure', "You'll never be pressured to buy. My role is to help you make the right decision, not a rushed one.")))

    d.add(step(5, 'Make a smart offer', 's5',
        '<p>Once you find the right home, we build a strong, well-protected offer. Your offer is an Agreement of Purchase and Sale, and it is legally binding once accepted.</p>'
        '<h4>Your offer sets out</h4>' + ul([
            'Purchase price and deposit.', 'Closing date.', 'Conditions, such as financing and inspection.',
            'Inclusions and exclusions: what stays with the home (appliances, light fixtures, window coverings) and what leaves.',
            'Rental items you would take over, such as a water heater.',
            'Your right to visit before closing for a final walkthrough.']) +
        '<h4>Common conditions and what they protect</h4>' + table(['Condition', 'What it protects'], [
            ['Financing', 'Your lender must approve this specific property'],
            ['Home inspection', "You can learn the home's condition before committing"],
            ['Status certificate review (condos)', "Your lawyer checks the condo corporation's finances, rules and legal issues"],
            ['Insurance', 'You can confirm the home is insurable at a workable cost'],
            ['Sale of your current home', 'You avoid owning two homes'],
            ['Well, septic and water (rural)', 'You can confirm the systems work and the water is safe']]) +
        "<p><strong>Pricing your offer.</strong> I analyze comparable sales, market conditions and the seller's motivation to help you offer a price that's competitive without overpaying.</p>"
        '<p><strong>Negotiating.</strong> The seller may accept, reject or counter. You may also face competing offers. Ontario sellers can choose to run an open offer process and share some offer details with other buyers. Set your walk-away price before negotiating begins, and stick to it.</p>'))

    d.add(step(6, 'Pay your deposit', 's6',
        '<p>The deposit shows the seller you are committed. It is usually due within 24 hours of acceptance, or with the offer.</p>' + ul([
            'It is held in trust, usually by the listing brokerage, until closing.',
            'It counts toward your down payment.',
            'Have the funds ready to move before you make your offer, and keep them in a traceable account.']) +
        "<div class=\"warn\"><strong>Important:</strong> if you cannot close on a firm deal, you can lose your deposit and be sued for the seller's losses.</div>"))

    d.add(step(7, 'Satisfy your conditions', 's7',
        '<p>After acceptance, we work through the conditions in your offer. Timelines are often only a few business days, so start right away.</p>'
        '<h4>This typically involves</h4>' + ul([
            '<strong>Securing firm mortgage approval.</strong> Send the signed agreement to your lender. The lender may order an appraisal. If it comes in below the price, you may need more cash.',
            '<strong>Completing a home inspection.</strong> Book it the day the offer is accepted, and attend if you can.',
            '<strong>Reviewing reports and addressing concerns.</strong> If the inspection finds a problem, we can ask the seller for a repair or price adjustment, or you can walk away before the condition deadline.',
            '<strong>Arranging insurance.</strong> Get a quote now, especially for older or rural homes.',
            '<strong>Reviewing documents.</strong> Condo buyers have their lawyer review the status certificate. Rural buyers test the well, septic and water.']) +
        "<p>Once you're satisfied, you sign a waiver or notice of fulfilment. The deal is then firm: you are committed to buying, and the home becomes yours on closing day.</p>"))

    d.add(step(8, 'Prepare for closing', 's8',
        '<p>A real estate lawyer handles the legal side of your purchase. Hire one as soon as your deal is firm, if not sooner.</p>'
        '<div class="two"><div><h4>Your lawyer will</h4>' + ul([
            'Search the title and check for liens, easements or work orders.',
            'Arrange title insurance.',
            'Review your mortgage documents with you.',
            'Prepare your statement of adjustments. It shows what you owe, including repaying the seller for prepaid property tax, condo fees or fuel.',
            'Tell you the exact funds to bring, and how to send them.']) +
        "</div><div><h4>While your lawyer works, you'll</h4>" + ul([
            'Arrange home insurance to start on closing day.',
            'Set up utilities, internet and movers.',
            'Avoid new credit, large purchases or a job change. Talk to your mortgage broker before any financial change.'], 'check') + '</div></div>'))

    d.add(step(9, 'Do your final walkthrough', 's9',
        '<p>Visit the home shortly before closing, using the visit rights in your offer.</p>' + ul([
            'Confirm the home is in the agreed condition.',
            'Check that included items, such as appliances and fixtures, are still there and working.',
            'Raise any problem with me right away, so it can be dealt with before closing.'], 'check')))

    d.add(step(10, 'Close and take possession', 's10',
        "<p>On closing day, your lawyer completes the transaction.</p><h4>Before closing, you'll</h4>" + ul([
            'Review and sign your final documents, including the statement of adjustments.',
            'Transfer your remaining funds to your lawyer.',
            "Confirm possession details: what time you get the keys and how they'll be handed over."], 'check') +
        tip('Closing Day', 'On closing day, funds move, the deed is registered in your name, and you receive the keys to your new home.')))
    d.end()

    # 3
    d.section('newbuild', 'Buying a new or pre-construction home')
    d.add(ul([
        "Have a lawyer review the builder's agreement. New condos come with a 10-day cooling-off period. Resale homes have no cooling-off period.",
        "Check the builder's licence with the Home Construction Regulatory Authority and understand Tarion warranty coverage.",
        'Ask about closing adjustments, development charges, occupancy fees, delays and assignment rules.']))
    d.add('<h3 id="tips">Tips for starting your search</h3>' + ul([
        '<strong>Shop below your maximum.</strong> Leave room for property tax, utilities, insurance, repairs and rate changes at renewal.',
        '<strong>Study sold prices, not just list prices.</strong> A list price can be set high or low as a strategy.',
        '<strong>Visit neighbourhoods at different times.</strong> Check traffic, noise and parking on evenings and weekends.',
        '<strong>Look past the staging.</strong> Paint is cheap to change. Roofs, windows, furnaces, wiring and foundations are not.',
        '<strong>Take notes and photos at every showing.</strong> After five homes, they blur together.',
        "<strong>Check what you can't see.</strong> Ask about rental contracts (water heater, furnace), easements, zoning and past water damage.",
        '<strong>Keep your down payment traceable.</strong> Lenders typically ask for 90 days of account history.',
        "<strong>Be ready to act,</strong> but don't let urgency make the decision."]))
    d.add('<h3 id="niagara">Looking in Niagara</h3>' + ul([
        'Compare communities. St. Catharines, Niagara Falls, Welland, Grimsby, Lincoln, Niagara-on-the-Lake, Fort Erie and the rest differ in price, commute and lifestyle.',
        'Rural properties may use wells, septic systems or cisterns. Budget for extra testing.',
        'Waterfront, ravine and Greenbelt lands can have building restrictions. Ask about conservation authority rules before planning an addition.',
        'Older homes may have knob-and-tube wiring, clay drains or other items that affect insurance.',
        'Thinking about short-term rental income? Rules differ by municipality. Confirm licensing and zoning before you buy.']))
    d.sections[-1] = ('newbuild', d.sections[-1][1], 'New homes, search tips and Niagara',
                      [('tips', 'Tips for starting your search'), ('niagara', 'Looking in Niagara')])
    d.end()

    # 4
    d.section('costs', 'Taxes and closing costs',
              'Plan on roughly 1.5% to 4% of the price for closing costs, on top of your down payment. Land transfer tax is usually the largest item.')
    d.add('<h3>Ontario land transfer tax</h3>' + table(['Portion of purchase price', 'Rate'], [
        ['First $55,000', '0.5%'], ['$55,000 to $250,000', '1.0%'], ['$250,000 to $400,000', '1.5%'],
        ['$400,000 to $2,000,000', '2.0%'], ['Over $2,000,000 (one or two single-family residences)', '2.5%']], (1,)))
    d.add('<div class="keep"><p>Examples, with the minimum down payment for each price:</p>' + table(
        ['Price', 'Land transfer tax', 'After full first-time buyer refund', 'Minimum down payment'], [
            ['$400,000', '$4,475', '$475', '$20,000'], ['$500,000', '$6,475', '$2,475', '$25,000'],
            ['$650,000', '$9,475', '$5,475', '$40,000'], ['$800,000', '$12,475', '$8,475', '$55,000'],
            ['$1,000,000', '$16,475', '$12,475', '$75,000']], (0, 1, 2, 3)) + '</div>')
    d.add('<p class="note">Toronto charges a second, municipal land transfer tax. Niagara municipalities do not.</p>')
    d.add('<h3>Other closing costs</h3>' + table(['Cost', 'What to know'], [
        ['Legal fees and disbursements', 'Often about $1,500 to $2,500 plus HST; get a quote'],
        ['Title insurance', 'Usually a one-time premium of a few hundred dollars'],
        ['Home inspection', 'Often about $400 to $700; more for well and septic testing'],
        ['Appraisal', 'Sometimes paid by the lender; otherwise a few hundred dollars'],
        ['Adjustments', 'You repay the seller for prepaid property tax, condo fees or fuel'],
        ['PST on mortgage insurance', '8% of the premium, paid in cash at closing']]))
    d.add(tip('Mortgage Insurance Example', 'On a $650,000 home with $40,000 down, the CMHC premium at 4.00% is $24,400 on a 25-year amortization. It can be added to the mortgage. The $1,952 of PST cannot. A 30-year amortization adds 0.20% to the premium rate.'))
    d.add("<h3>HST</h3><p>Most resale homes have no HST on the price. New and substantially renovated homes do, at 13%. Large rebates are available; see the incentives section. Check whether a builder's price includes HST and assumes you qualify for the rebates.</p>")
    d.add('<h3>Non-resident buyers</h3>' + ul([
        '<strong>Non-Resident Speculation Tax:</strong> 25% of the price, anywhere in Ontario, for buyers who are not Canadian citizens or permanent residents. Limited exemptions and rebates apply.',
        '<strong>Federal purchase ban:</strong> most non-Canadians cannot buy residential property in cities and larger towns. It was set to end January 1, 2027. Parliament passed an extension to January 1, 2029 on December 8, 2026 (Bill C-42), which was awaiting Royal Assent when this guide was prepared. Get legal advice if this may apply to you.']))
    d.add('<h3>Taxes after you buy</h3>' + ul([
        '<strong>Property tax</strong> is charged yearly by your municipality. Ask for the current bill on any home you consider.',
        '<strong>Principal residence:</strong> the gain on your home is generally tax-free when you sell, but you must report the sale.',
        '<strong>Property flipping:</strong> a home sold within 365 days of purchase is generally taxed as business income, with exceptions for certain life events.',
        '<strong>Rental income</strong> is taxable, and renting out all or part of your home can affect the principal residence exemption. Ask an accountant first.']))
    d.end()

    # 5
    d.section('incentives', 'First-time buyer incentives',
              'First-time buyers can combine several programs. Each defines "first-time buyer" differently, so check each one separately.')
    d.add(table(['Program', 'What you get', 'Key rules'], [
        ['<strong>First Home Savings Account (FHSA)</strong>', 'Deductible contributions and tax-free withdrawals; $8,000 a year, $40,000 lifetime', 'Room starts only once you open the account'],
        ["<strong>RRSP Home Buyers' Plan</strong>", 'Withdraw up to $60,000 per person from your RRSP', 'Repay over 15 years. For first withdrawals from 2026 to 2028, repayment starts in the fifth year after'],
        ["<strong>Home Buyers' Amount</strong>", '$10,000 federal tax credit claim, worth up to $1,400 for a 2026 purchase', 'One claim per home; can be split'],
        ['<strong>Ontario land transfer tax refund</strong>', 'Up to $4,000; covers all the tax on homes up to about $368,000', 'See below'],
        ['<strong>First-time buyer GST/HST rebates (new homes)</strong>', 'Up to $50,000 federal and $80,000 Ontario', 'See below']]))
    d.add("<p>The FHSA and Home Buyers' Plan can be used together on the same home. A couple who both qualify can each use their own.</p>")
    d.add('<h3>Land transfer tax refund</h3>' + ul([
        'You must be at least 18 and a Canadian citizen or permanent resident.',
        'You must never have owned a home anywhere in the world.',
        'Your spouse must not have owned a home while being your spouse.',
        'You must move in within nine months.',
        'Your lawyer can claim it at registration. Otherwise, apply within 18 months.'], 'check'))
    d.add('<h3>New home HST rebates</h3><p>These apply to new or substantially renovated homes used as a primary residence, not typical resale homes.</p>'
          '<p><strong>For first-time buyers</strong> (agreement signed from March 20, 2025 and before 2031): up to the full 13% HST back on homes up to $1 million. The relief phases out between $1 million and $1.5 million.</p>'
          '<p><strong>For all eligible buyers, for a limited time</strong> (agreement signed April 1, 2026 to March 31, 2027):</p>' +
          table(['New home price', 'Maximum HST relief'], [
              ['Up to $1 million', 'Full 13%'], ['$1 million to $1.5 million', '$130,000'],
              ['$1.5 million to $1.85 million', 'Phases down from $130,000'],
              ['$1.85 million and up', 'Standard rebate only (Ontario part up to $24,000)']]) +
          '<p class="note">You cannot claim more than the HST payable. Construction start and completion deadlines apply. Changing or re-signing an agreement made before April 1, 2026 generally will not qualify it for the temporary rebate. Have your lawyer confirm eligibility before you sign.</p>')
    d.end()

    # 6
    d.section('mistakes', 'Common buyer mistakes',
              'Most costly mistakes come from rushing or from budgeting only for the down payment.')
    d.add(table(['Mistake', 'What to do instead'], [
        ['Shopping before getting pre-approved', 'Get pre-approved first so you search in the right range'],
        ['Treating pre-approval as final approval', 'Keep a financing condition where you can'],
        ['Borrowing the maximum', 'Set your own monthly limit and keep an emergency fund'],
        ['Forgetting closing costs', 'Set aside 1.5% to 4% in cash'],
        ['Taking a car loan or new credit, or changing jobs, before closing', 'Talk to your broker before any financial change'],
        ['Skipping the inspection to win a bidding war', 'Ask about a pre-offer inspection, and understand the risk of a firm offer'],
        ['Choosing a mortgage on rate alone', 'Compare penalties, prepayment options and portability'],
        ['Not reviewing condo documents', 'Have your lawyer read the status certificate'],
        ['Assuming you qualify for a rebate', 'Confirm eligibility before you sign'],
        ['Letting emotion set the price', 'Decide your walk-away number in advance'],
        ['Overlooking resale value', 'Consider location, layout and parking, even for a long-term home'],
        ['Arranging insurance at the last minute', 'Get a quote during your conditional period']]))
    d.end()

    cov = b.cover("Ontario Home Buyer's Guide",
                  'Budget, pre-approval, searching, offers, conditions, costs and closing day, with notes for Niagara buyers.',
                  os.path.join(b.ASSETS, 'photos/buy.jpg'), 'Current as of December 2026')
    wel = b.welcome([
        'Buying a home is a big move, financially and personally. My job is simple: help you find the right home, negotiate the best possible terms, and guide you with a clear plan at every step.',
        "This guide covers the whole process: budget and pre-approval, searching, viewings, offers, conditions, costs, closing day, and much more. No jargon, no surprises. Read it start to finish or jump to what you need. When you're ready, let's sit down and map out your search."],
        '– Rob Vettese',
        ["Buying a property is one of the biggest decisions you'll make, and you deserve an advisor who brings both experience and perspective.",
         "My real estate career began in 2017, when I started as a Leasing Representative at Orangelist while earning my Business Administration degree from Brock University. I became a licensed REALTOR® in 2020, and since then I've guided over 100 clients through a wide range of transactions, from first homes to luxury sales, earning several awards for my sales achievements."])
    bk = b.back('Ready to start?', "Book a no-obligation buyer consultation. We'll go over your goals, budget and the Niagara neighbourhoods that fit.")
    await b.build(d, cov, wel, bk, 'rob-vettese-buyers-guide.pdf')


async def sellers(b):
    ul, table, tip = b.ul, b.table, b.tip
    d = b.Doc("Seller's Guide")

    d.section('process', 'The selling process, start to finish',
              "Most sales run about 6 to 12 weeks from our first meeting to firm deal, and closing usually follows 30 to 90 days after that. Here's an example of how it unfolds.")
    tl = [('Week 1', 'Consultation', 'We walk through your home, talk about your goals and timing, and answer your questions.'),
          ('Week 1', 'Pricing', 'I prepare a market analysis and we set a pricing strategy together.'),
          ('Week 1', 'Listing agreement', 'We review and sign the agreement, and I give you the RECO Information Guide.'),
          ('Weeks 1 to 3', 'Prep', 'Declutter, small repairs, cleaning and staging.'),
          ('Week 3', 'Photos and video', 'Professional photography, video, drone and floor plans.'),
          ('Week 3 to 4', 'Go live', 'Your home hits MLS®, realtor.ca, my social channels as well as my personal and team network.'),
          ('Weeks 4 to 6', 'Showings and open houses', 'Buyers tour the home and I send you feedback.'),
          ('Weeks 6 to 8', 'Offers', 'We review every offer together and negotiate the best terms.'),
          ('5 to 10 days after acceptance', 'Conditions', 'The buyer finishes financing, inspection or other conditions.'),
          ('', 'Firm deal', 'Conditions are removed and the sign gets its SOLD rider.'),
          ('', 'Closing day', 'Lawyers transfer funds and title, and keys go to the buyer.')]
    d.add('<ul class="timeline">' + ''.join(
        f'<li>{f"<span class=when>{w}</span>" if w else ""}<strong>{t}.</strong> {x}</li>' for w, t, x in tl) + '</ul>')
    d.add('<p class="note">These timeframes are typical, not guaranteed. Your plan depends on your home, the season and the market.</p>')
    d.end()

    d.section('pricing', 'Pricing your home', lede=
              'Price decides more about your sale than anything else. Set it right and you bring in buyers in the first two weeks, which is when interest is highest.')
    d.add("<h3>How I set your price</h3><p>I prepare a comparative market analysis (CMA). It looks at homes like yours that recently sold, homes on the market now and listings that expired without selling. Then I adjust for your home's size, condition, lot, upgrades and location. Your street matters, and so does your town. Almost every market behaves differently.</p>")
    d.add('<h3>Why overpricing costs you</h3>' + ul([
        'Buyers and their agents compare every listing, and an overpriced home makes the others look like better deals.',
        "The longer a home sits, the more buyers ask what's wrong with it.",
        'Price cuts often lead to a final sale below what the right price would have brought from day one.']))
    d.add('<h3>Offer date or offers any time?</h3>' + table(['Approach', 'How it works', 'Best when'], [
        ['<strong>Set offer date</strong>', 'Offers are held until a set day, usually about a week after listing', 'Demand is strong and competition is likely'],
        ['<strong>Offers any time</strong>', "Buyers can submit as soon as they've seen it", 'The market is balanced or slower, or the home is unique']]) +
        "<p>We'll choose the right approach for your home and the market at the time.</p>")
    d.end()

    d.section('prep', 'Preparing your home',
              'Buyers decide in the first few seconds, often from the first photo. A clean, bright, uncluttered home photographs better, shows better and sells for more.')
    d.add('<h3>Room-by-room checklist</h3>' + ul([
        '<strong>Outside:</strong> cut the lawn, trim hedges, edge the gardens, power-wash the walkway, and refresh the front door and house numbers.',
        '<strong>Entry:</strong> clear shoes and coats, add a fresh mat and a bright light.',
        '<strong>Kitchen:</strong> clear the counters, deep-clean appliances, and fix dripping taps.',
        '<strong>Living spaces:</strong> remove extra furniture, open the blinds, and swap bulbs to one warm colour.',
        '<strong>Bedrooms:</strong> make beds with neutral linens, and clear nightstands and closet floors.',
        '<strong>Bathrooms:</strong> re-caulk where needed, use fresh white towels, and put away personal items.',
        '<strong>Basement and garage:</strong> organize storage and make sure the furnace and electrical panel are easy to reach.',
        '<strong>Everywhere:</strong> remove family photos, patch nail holes, fix squeaky doors, and replace burnt-out bulbs.'], 'check'))
    d.add("<h3>What pays off, and what doesn't</h3>" + table(['Usually worth it', 'Usually not worth it'], [
        ['Fresh neutral paint', 'Full kitchen or bathroom renovations'],
        ['Deep cleaning, including windows', 'New flooring throughout'],
        ['Small repairs (taps, handles, trim)', 'Major landscaping projects'],
        ['Curb appeal and lighting', 'Upgrades in your personal taste'],
        ['Professional staging or a staging consult', '']]))
    d.add("<h3>Staging</h3><p>Staging helps buyers picture themselves living in the home, and it makes your photos stand out online. Depending on the home, I'll recommend a full stage, a partial stage or a simple consult using your own furniture.</p>")
    d.add("<h3>Pre-listing inspection</h3><p>An inspection before listing can uncover issues early, so there are no surprises during the buyer's inspection. It can make sense for older homes, rural properties or homes you haven't lived in recently. We'll decide together whether it's right for yours.</p>")
    d.end()

    d.section('marketing', 'How I market your home',
              "Today's buyers find homes on their phones, so that's where I put yours. I offer a full listing package, not just a sign and an MLS® entry, and we'll choose what fits your home.")
    mk = [('Professional photography', 'edited and ready for every platform'),
          ('Video walkthrough', 'built for Instagram Reels and short-form video'),
          ('Drone photos and video', 'of the lot, the neighbourhood and nearby water or wine country'),
          ('Floor plans', 'so buyers understand the layout before they visit'),
          ('MLS® and realtor.ca', 'syndicated to major real estate sites'),
          ('Social media campaign', 'on Instagram and Facebook'),
          ('RE/MAX network exposure', 'to agents and their buyers'),
          ('Open houses', 'with sign-in and follow-up'),
          ('Agent outreach', 'to local agents who have active buyers')]
    d.add('<h3>Here are the services offered</h3>' + ul([f'<strong>{a}</strong> {x}' for a, x in mk]))
    d.add(tip('Luxury Listings', 'For luxury listings, I can also add cinematic video, lifestyle storytelling about the home and the area, and targeted outreach to out-of-town buyers from the GTA and beyond.'))
    d.add('<h3 id="showings">Showings</h3><p>Showings are where buyers fall in love, so a few minutes of prep before each one goes a long way.</p>'
          '<div class="two keep"><div><h4>How it works</h4>' + ul([
              'Buyer agents book through an online showing system. You approve times by text or app.',
              "A secure lockbox lets agents in. You don't need to be home.",
              'I send you feedback from showings so we can adjust if needed.']) +
          '</div><div><h4>Before each showing</h4>' + ul([
              'Open the blinds and turn on every light', 'Tidy counters, make beds, and put away dishes and laundry',
              'Set the thermostat to a comfortable temperature', 'Lock away valuables, medication and important papers',
              'Take pets with you, or crate them and let me know',
              "Head out. Buyers relax and stay longer when the owners aren't home."], 'check') + '</div></div>')
    d.sections[-1] = ('marketing', d.sections[-1][1], 'Marketing and showings',
                      [('marketing-sub', 'Here are the services offered'), ('showings', 'Before each showing')])
    d.sections[-1] = ('marketing', d.sections[-1][1], 'Marketing and showings', [])
    d.end()

    d.section('offers', 'Offers and negotiation', lede=
              "The highest price isn't always the best offer. I'll walk you through every offer line by line so you can compare them on what really matters.")
    d.add("<h3>What's in an offer</h3>" + table(['Term', 'What it means'], [
        ['Price', 'What the buyer will pay'],
        ['Deposit', 'Money the buyer puts down within about 24 hours of acceptance, held in trust'],
        ['Conditions', 'What must happen before the deal is firm, such as financing or inspection'],
        ['Irrevocable', 'How long you have to respond before the offer expires'],
        ['Closing date', 'When the home changes hands'],
        ['Inclusions and exclusions', 'What stays (appliances, light fixtures) and what goes'],
        ['Rental items', 'Equipment the buyer will take over, such as a rented water heater']]))
    d.add('<h3>Your options when an offer arrives</h3><ol class="flow" style="list-style:none">'
          '<li>Accept it as written.</li><li>Counter with changes to price, dates or terms.</li><li>Decline it.</li></ol>')
    d.add("<h3>Multiple offers</h3><p>When several buyers compete, I'll lay the offers out side by side. We can give everyone a chance to improve, or take the strongest one as it stands. Under Ontario rules you choose how offers are handled, including whether their details are shared with other buyers.</p>")
    d.add("<h3>Conditional vs. firm</h3><p>A conditional offer gives the buyer a set number of days, often 5 to 10, to remove its conditions. Once they're removed, the deal is firm. A firm offer has no conditions from the start. It's cleaner, but buyers may offer less in exchange.</p>")
    d.end()

    d.section('costs', 'What it costs to sell', lede=
              'Knowing your costs up front means you know your real number: what you walk away with. In Ontario the buyer pays land transfer tax, not the seller.')
    d.add('<h3>Common seller costs</h3>' + ul([
        'Commission, as set out in your listing agreement, plus 13% HST',
        'Legal fees for your real estate lawyer, plus disbursements',
        'Mortgage payout, including any prepayment or discharge penalty (ask your lender for a payout statement early)',
        'Moving costs', 'Prep and staging, if needed',
        "Adjustments for property tax, utilities or condo fees you've prepaid or still owe",
        'Rental buyouts, if you need to buy out a water heater or furnace contract']))
    d.add("<div style=\"break-inside:avoid\"><h3>Sample net proceeds sheet</h3><p class=\"note\">Example only; I'll prepare one with your real numbers.</p>" + table(['Item', 'Amount'], [
        ['Sale price', '$800,000'], ['Commission', '− $'], ['Legal fees and disbursements', '− $'],
        ['Mortgage balance', '− $'], ['Mortgage discharge penalty', '− $'], ['Moving and staging', '− $'],
        ['Tax and utility adjustments', '± $'], ['<strong>Estimated net proceeds</strong>', '<strong>$</strong>']], (1,)) + '</div>')
    d.add(tip('About Taxes', "If the home is your principal residence, you generally don't pay capital gains tax on the sale. Investment properties, cottages and sellers who don't live in Canada follow different rules. Talk to your accountant and lawyer about your situation."))
    d.end()

    d.section('docs', 'Documents to gather', lede=
              'Having these ready before we list keeps the sale moving and answers buyers\' questions fast.')
    d.add(ul(['Latest property tax bill', 'Utility bills for the past 12 months (hydro, gas, water)',
              'Mortgage details and lender contact', 'Survey of the property, if you have one',
              'Permits and receipts for renovations or additions',
              'Warranties for the roof, windows, furnace, appliances or other upgrades',
              'Rental contracts for the water heater, furnace, air conditioner or water softener',
              'Condo status certificate details and condo fees (condos only)',
              'Septic inspection and pumping records, and well water test results (rural properties)',
              'Home insurance details and any past claims',
              'Copies of any existing leases (tenanted properties)'], 'check'))
    d.add('<h3 id="rules">Ontario rules to know</h3><p>Ontario real estate is regulated by RECO, the Real Estate Council of Ontario. A few rules protect you as a seller.</p>'
          "<h4>The RECO Information Guide</h4><p>Before you sign a listing agreement, I'll give you RECO's Information Guide. It explains how real estate services work and the choices you have. Under Ontario's Trust in Real Estate Services Act (TRESA), I'll also explain the difference between being a client and being a self-represented party, and what happens if a buyer works with the same brokerage.</p>"
          "<h4>Seller Property Information Statement (SPIS)</h4><p>The SPIS is an optional form where sellers answer questions about the property's history and condition. Some sellers use it to build buyer confidence, and others prefer not to. We'll talk through the pros and cons and what your lawyer recommends.</p>"
          '<h4>Disclosure</h4><p>Whether or not you use an SPIS, sellers must disclose known hidden defects that would make the home dangerous or unfit to live in. When in doubt, disclose. It protects you.</p>')
    d.sections[-1] = ('docs', d.sections[-1][1], 'Documents and Ontario rules', [('rules', 'Ontario rules to know')])
    d.end()

    d.section('closing', 'Closing day and after',
              'Once your deal is firm, your lawyer takes the lead and I stay with you through closing.')
    d.add('<ol class="flow" style="list-style:none">' + ''.join(f'<li><strong>{a}</strong> {x}</li>' for a, x in [
        ('Hire your lawyer early.', 'Send them the agreement as soon as it\'s firm.'),
        ('Buyer visits.', 'Most agreements let the buyer visit a few times before closing, often for measurements or a final walkthrough.'),
        ('Utilities.', 'Book transfers or cancellations for closing day.'),
        ('Leave it clean.', 'Remove everything not included in the sale and leave the home broom-clean.'),
        ('Keys.', 'Leave keys, garage remotes, alarm codes and manuals as your lawyer directs.'),
        ('Funds.', 'Your lawyer pays off your mortgage and the costs of sale, then sends you the balance.')]) + '</ol>')
    d.add('<p>After closing, keep your documents for tax purposes and update your address with CRA, your bank and your insurer.</p>')
    d.sections[-1] = ('closing', d.sections[-1][1], 'Closing day and after', [])
    d.end()
    d.section('faq', 'Frequently asked questions', 'Answers to the questions sellers ask me most. If yours isn\'t here, just ask.')
    for q, a in [
        ('Should I buy first or sell first?', "Selling first means you know your budget, but you may need a short-term place to live. Buying first locks in your next home, but you could end up carrying two properties. We'll weigh your finances, the market and your comfort with risk."),
        ('When is the best time to sell in Niagara?', "Spring usually brings the most buyers, but there's also more competition. The best time is when your home is ready and the plan fits your life."),
        ('Do I have to leave during showings?', "It's strongly recommended. Buyers relax, stay longer and picture themselves living there when the owners are out."),
        ("What if my home doesn't sell?", "We review feedback, showing numbers and the market every week. If something needs to change, whether it's price, presentation or marketing, I'll tell you straight."),
        ('Can I sell a home with a tenant in it?', 'Yes, but tenants have rights under Ontario law. You need to give proper notice for both showings and any request for the tenant to move out.'),
        ('How long do I have to move out after it sells?', 'You stay until closing day, which we negotiate in the offer. Most closings are 30 to 90 days out.')]:
        d.add(f'<div style="break-inside:avoid"><h4>{q}</h4><p>{a}</p></div>')
    d.end()

    quotes = ('<div style="margin-top:12pt;padding-top:10pt;border-top:.6pt solid var(--line)"><span class="eyebrow">What My Clients Say</span><div style="height:6pt"></div><div class="quotes">'
              '<div class="quote"><p>“One of the things we appreciated most was his honest advice on pricing our home realistically for the current market. His knowledge of the local market helped us make an informed decision and gave us confidence that we were taking the right approach.”</p><cite>Teresa B. · Seller, Ridgeway</cite></div>'
              '<div class="quote"><p>“When we decided to sell the property, we automatically only thought of Rob. He worked hard for us in this market and made sure that we got the best deal possible.”</p><cite>Jim G. · Investment property owner</cite></div></div></div>')
    cov = b.cover("Ontario Home Seller's Guide",
                  'Pricing, prep, marketing, offers, costs and closing day, with a clear plan at every step.',
                  os.path.join(b.ASSETS, 'photos/sell.jpg'), 'Current as of December 2026')
    wel = b.welcome([
        'Selling your home is a big move, financially and personally. My job is simple: get you the highest possible price, on your timeline, with a clear plan at every step.',
        "This guide covers the whole process: pricing, prep, marketing, offers, costs, closing day, and much more. No jargon, no surprises. Read it start to finish or jump to what you need. When you're ready, let's sit down and build a plan for your home."],
        '– Rob Vettese',
        ["My real estate career began in 2017, when I started as a Leasing Representative at Orangelist while earning my Business Administration degree from Brock University. I became a licensed REALTOR® in 2020, and since then I've guided over 100 clients through a wide range of transactions, from first homes to luxury sales, earning several awards for my sales achievements."])
    d.toc_extra = quotes
    bk = b.back("Let's talk about your home", "Ready to find out what your home is worth? Book a free, no-pressure pricing consultation. I'll come see your home, prepare a market analysis and show you a sample net proceeds sheet with your numbers.")
    await b.build(d, cov, wel, bk, 'rob-vettese-sellers-guide.pdf')


async def investors(b):
    ul, table, tip = b.ul, b.table, b.tip
    d = b.Doc("Investor's Guide")

    d.section('start', 'Start here: how a rental property pays you',
              'A rental property is a small business. It can pay you in more than one way at once, but only if the numbers work on the day you buy it. This guide teaches a method you can use on any property, rather than figures that will be out of date by next year.')
    d.add(table(['Return', 'What it is', 'What to watch'], [
        ['<strong>Cash flow</strong>', 'Rent left over after every cost, including the mortgage', 'Vacancy, repairs and rate changes at renewal'],
        ['<strong>Principal paydown</strong>', 'The part of each mortgage payment that builds your equity', "It's real, but it isn't cash in your pocket"],
        ['<strong>Appreciation</strong>', 'Growth in the property\'s value over time', 'Never guaranteed, and values can fall'],
        ['<strong>Leverage</strong>', 'Using a mortgage so your down payment controls a larger asset', 'It magnifies losses as well as gains']]))
    d.add('<h3>The rules I follow</h3>' + ul([
        '<strong>Buy on today\'s numbers.</strong> A property should carry itself, or come close, at today\'s rent and today\'s rate. Future growth is a bonus, not the plan.',
        '<strong>Count every cost.</strong> Vacancy, repairs and big-ticket replacements happen even when they don\'t happen every month.',
        '<strong>Test a worse year.</strong> Run the numbers again with a higher rate and a month or two of vacancy. If the deal falls apart, it was too thin.',
        '<strong>Keep a reserve.</strong> Money set aside after closing turns a furnace or a vacancy into an inconvenience, not a crisis.',
        '<strong>Follow the rules.</strong> Ontario\'s landlord rules, zoning and the Building Code aren\'t optional, and shortcuts tend to cost more later.']))
    d.end()

    d.section('strategy', 'Set your strategy', lede=
              'Before we look at a single listing, get clear on what you want the property to do for you. The right property for one investor is the wrong one for another.')
    d.add('<h3>Answer these first</h3>' + ul([
        '<strong>What\'s the goal?</strong> Monthly income, long-term growth, a place for family, or a project you\'ll add value to.',
        '<strong>How long will you hold?</strong> Buying and selling cost money, so most rentals work best as long-term holds.',
        '<strong>How hands-on will you be?</strong> Self-managing saves money but takes time. Professional management costs a share of the rent.',
        '<strong>How much cash can you commit?</strong> Down payment, closing costs, any renovation, and a reserve.',
        '<strong>What\'s your comfort with risk?</strong> Older homes, larger buildings and construction projects carry more of it.']))
    d.add(table(['Strategy', 'How it works', 'Suits investors who'], [
        ['<strong>Cash flow</strong>', 'Buy where rent comfortably covers costs from day one', 'Want steady income and lower stress'],
        ['<strong>Long-term growth</strong>', 'Buy in strong locations and hold for years', 'Have a long horizon and can handle thinner cash flow'],
        ['<strong>Value-add</strong>', 'Buy below potential, renovate or add a unit, then rent at market', 'Have extra cash, time and a reliable team'],
        ['<strong>Live in one unit</strong>', 'Buy a duplex or a home with a suite and rent the other unit', 'Want to start smaller and learn as a landlord']]))
    d.end()

    d.section('types', 'Choosing a property type', lede='Each property type has its own strengths and trade-offs. Match the property to your time, cash and comfort with risk.')
    d.add(table(['Type', 'Strengths', 'Watch out for'], [
        ['<strong>Single-family home</strong>', 'Simplest to finance, manage and resell; family tenants often stay longer', 'One rent covers everything, so a vacancy hurts'],
        ['<strong>House with a legal second unit</strong>', 'Two rents on one lot, and broad resale appeal', 'The unit must be legal: permits, fire separation and safe exits'],
        ['<strong>Duplex or triplex</strong>', 'Several rents under one roof; one vacancy is easier to absorb', 'Fire safety, separate meters, parking and noise between units'],
        ['<strong>Condo</strong>', 'Lower maintenance and a more hands-off experience', 'Condo fees, special assessments and rental rules in the declaration'],
        ['<strong>Small multi-unit building</strong>', 'Scale in one purchase, valued largely on income', 'Five or more units usually means commercial financing'],
        ['<strong>Pre-construction</strong>', 'New systems and a builder warranty', 'Closing delays, HST, no rent until occupancy, and assignment rules']]))
    d.add(tip('In Niagara', 'Near Brock University, hospitals and transit, demand often comes from students, health care workers and local families. Each group wants something different, so think about who will rent the unit before you buy it.'))
    d.end()

    d.section('numbers', 'Running the numbers',
              'Run every deal the same way, then trust the result. These are the measures I use, in plain words.')
    d.add(table(['Measure', 'How to work it out', 'What it tells you'], [
        ['<strong>Net operating income (NOI)</strong>', 'Rent, less vacancy, less operating costs', 'What the property earns before the mortgage'],
        ['<strong>Cap rate</strong>', 'NOI ÷ purchase price', 'A way to compare properties at different prices'],
        ['<strong>Cash flow</strong>', 'NOI, less mortgage payments', 'What\'s left for you each year'],
        ['<strong>Cash-on-cash return</strong>', 'Yearly cash flow ÷ cash you put in', 'The return on your own money']]))
    d.add(tip('Pro Tip', 'When you\'re ready to buy, I pull current sold prices, achieved rents and listings for the exact street and property type you\'re considering, and we build the analysis from live numbers.'))
    d.add('<div style="break-inside:avoid"><h3>A worked example</h3><p class="note">Example only. The numbers are made up to show the method, not a forecast or a real property.</p>' + table(
        ['A $700,000 duplex', 'Per year'], [
            ['Rent: $2,400 + $1,700 a month', '$49,200'], ['Vacancy allowance (3%)', '− $1,476'],
            ['Property tax', '− $5,600'], ['Insurance', '− $2,400'], ['Maintenance and repairs (5% of rent)', '− $2,460'],
            ['Reserve for big replacements (5% of rent)', '− $2,460'], ['Owner-paid utilities', '− $1,200'],
            ['<strong>Net operating income</strong>', '<strong>$33,604</strong>'], ['Cap rate ($33,604 ÷ $700,000)', '4.8%']], (1,)) + '</div>')
    d.add('<div style="break-inside:avoid"><h3>Now add the mortgage</h3>' + table(
        ['With 20% down ($140,000), $560,000 mortgage, 25 years', 'At 4.5%', 'At 6.5%'], [
            ['Mortgage payments per year', '$37,193', '$45,012'],
            ['<strong>Cash flow per year</strong>', '<strong>− $3,589</strong>', '<strong>− $11,408</strong>'],
            ['Principal paid down in year one', 'About $12,500', ''],
        ], (1, 2)) + '</div>')
    d.add('<p>On these numbers, the duplex doesn\'t carry itself with 20% down, even though about $12,500 of the first year\'s payments go to principal. That\'s the point of running it honestly before you offer. To make it work, you\'d need a lower price, a larger down payment (at 35% down, cash flow turns positive at 4.5%), higher legal rents, or a plan to add value. If none of those are realistic, it\'s a pass.</p>')
    d.add(tip('Cash you need to close', 'Down payment $140,000, plus land transfer tax of $10,475 and roughly $3,500 for legal, title insurance and inspection: about $154,000 before any renovation or reserve.'))
    d.end()

    d.section('financing', 'Financing a rental property', lede=
              'Lenders look at rental properties differently from a home you live in. Talk to a mortgage broker who works with investors before you start shopping.')
    d.add(ul([
        '<strong>Down payment:</strong> for a property you won\'t live in, lenders generally require at least 20%. Mortgage default insurance usually isn\'t available for these purchases.',
        '<strong>Living in one unit:</strong> if you\'ll live in one unit of a two- to four-unit property, smaller down payments may be available. Confirm the current rules for your situation.',
        '<strong>Stress test:</strong> federally regulated lenders qualify you at the higher of 5.25% or your rate plus 2%.',
        '<strong>Rental income:</strong> lenders count only part of the rent, and methods vary from lender to lender. Ask which method yours uses.',
        '<strong>Five or more units:</strong> usually commercial financing, based more on the building\'s income and your experience.',
        '<strong>Renewal:</strong> your rate can change at renewal. Make sure the property still works at a higher rate.',
        '<strong>Ownership:</strong> personal name, a partnership or a corporation each have tax and financing effects. Get advice from an accountant and lawyer before you buy.']))
    d.add('<h3 id="closingcosts">Closing costs on a rental</h3><p>Land transfer tax is calculated on the price in tiers. The first-time buyer refund generally only applies to a home you\'ll live in.</p>' + table(
        ['Portion of purchase price', 'Rate'], [['First $55,000', '0.5%'], ['$55,000 to $250,000', '1.0%'], ['$250,000 to $400,000', '1.5%'],
                                              ['$400,000 to $2,000,000', '2.0%'], ['Over $2,000,000 (one or two single-family residences)', '2.5%']], (1,)))
    d.add(ul(['Legal fees, title insurance, inspection and appraisal.',
              'Adjustments for property tax, utilities, and rent and rent deposits when tenants are in place.',
              'Fire safety and electrical checks on multi-unit properties.',
              'Buyers who aren\'t Canadian citizens or permanent residents pay Ontario\'s 25% Non-Resident Speculation Tax, and most face a federal purchase ban. Get legal advice first.']))
    d.sections[-1] = ('financing', d.sections[-1][1], 'Financing and closing costs', [('closingcosts', 'Closing costs on a rental')])
    d.end()

    d.section('tax', 'Taxes to plan for', lede='Tax rules for rental property are detailed, and they change. Use this as a checklist of questions for your accountant.')
    d.add(ul(['<strong>Rental income is taxable.</strong> Report it every year. Many expenses, such as mortgage interest, property tax, insurance, repairs and management, can be deducted.',
              '<strong>Repairs vs. improvements.</strong> A repair is usually deducted in the year you pay it. An improvement that lasts is usually claimed over time.',
              '<strong>Selling.</strong> The gain on a rental property is generally taxable when you sell, and depreciation you claimed may be taxed back.',
              '<strong>Your own home.</strong> Renting out part of your home can affect the principal residence exemption.',
              '<strong>New builds.</strong> New homes include HST. Rental properties have their own rebate rules and deadlines.',
              '<strong>Keep records.</strong> Receipts, leases and a separate bank account make tax time, and any audit, much easier.']))
    d.end()

    d.section('units', 'Adding a second or third unit', lede=
              'Ontario now allows up to three residential units on many urban lots, such as a main home, a basement unit and a garden or garage suite. Done properly, an added unit can change a property\'s numbers.')
    d.add(ul(['<strong>Check zoning first.</strong> Each municipality sets its own details, such as size, setbacks and parking. Confirm with the municipality before you buy with a plan to add units.',
              '<strong>Get a building permit.</strong> Building Code requirements cover fire separation, safe exits, ceiling heights, smoke and carbon monoxide alarms, and more.',
              '<strong>Fire safety.</strong> An existing second unit you buy should meet the Fire Code. Ask whether it was built with permits and inspected.',
              '<strong>Budget honestly.</strong> Get quotes from contractors who build legal units, and allow for surprises in older homes.',
              '<strong>Plan the timeline.</strong> Permits, construction and inspections take time, and there\'s no rent from the new unit until it\'s done.']), )
    d.add(b.warn_box('<strong>Important:</strong> an illegal unit can mean fines, insurance problems, trouble with tenants and a harder sale. If a listing advertises a second unit, we\'ll ask for permits and inspection records.') if hasattr(b, 'warn_box') else
          '<div class="warn"><strong>Important:</strong> an illegal unit can mean fines, insurance problems, trouble with tenants and a harder sale. If a listing advertises a second unit, we\'ll ask for permits and inspection records.</div>')
    d.add(tip('The Investment Team', 'On the Investment Team, we have people who plan, budget and build additional units, so you can see what a property could be, and what it will realistically take to get there, before you buy.'))
    d.end()

    d.section('landlord', 'Ontario landlord rules',
              'Most residential tenancies in Ontario are covered by the Residential Tenancies Act, and disputes go to the Landlord and Tenant Board. Learn the basics before your first tenant moves in.')
    d.add(table(['Topic', 'The basics'], [
        ['Lease', 'Use the Ontario Standard Form of Lease for most residential tenancies. Clauses that break the Act are void, even if signed.'],
        ['Deposits', 'A rent deposit can\'t be more than one month\'s rent (or one rent period, if shorter). No damage or security deposits. Key deposits must be refundable.'],
        ['Rent increases', 'Once every 12 months, with at least 90 days\' written notice on the proper form. Most units are capped by the yearly provincial guideline; units first occupied after November 15, 2018 are generally exempt from the guideline.'],
        ['Entering the unit', 'Usually at least 24 hours\' written notice, with the reason, and entry between 8 a.m. and 8 p.m.'],
        ['Maintenance', 'Keep the unit in good repair and meeting health, safety and housing standards, even if the tenant knew about a problem.'],
        ['Ending a tenancy', 'Only for reasons allowed by the Act, with the right notice and form, and an order from the Board if the tenant doesn\'t leave. Ending a tenancy for your own use requires compensation.'],
        ['Never', 'Change the locks, shut off vital services or remove a tenant\'s belongings without a Board order.']]))
    d.add('<p class="note">Rules change. Check the current rules with the Landlord and Tenant Board, or a paralegal or lawyer, before you act.</p>')
    d.end()

    d.section('tenants', 'Finding, screening and managing tenants',
              'Good tenants and simple systems matter more than perfect timing. This is the part of investing where I\'ve spent the most time with clients.')
    d.add('<h3>Screening, step by step</h3><ol class="flow" style="list-style:none">' + ''.join(f'<li>{x}</li>' for x in [
        'Market the unit with good photos, an honest description and the rent clearly stated.',
        'Take a written application, with consent for a credit check.',
        'Verify income and employment, and call previous landlords. Confirm the reference really owned the property.',
        'Meet applicants, and apply the same written criteria to everyone.',
        'Sign the Ontario Standard Form of Lease, collect the rent deposit, and document the unit\'s condition with photos at move-in.']) + '</ol>')
    d.add('<p class="note">Screening must follow Ontario\'s Human Rights Code. Keep criteria consistent and based on the tenancy, and keep records of each decision.</p>')
    d.add('<h3>Running it smoothly</h3>' + ul([
        '<strong>Reserves:</strong> set aside part of the rent every month for repairs, replacements and vacancy.',
        '<strong>Insurance:</strong> get a landlord policy, including loss of rental income. A regular homeowner policy isn\'t enough once tenants move in.',
        '<strong>Maintenance:</strong> service the furnace and air conditioning, clean the eavestroughs, and check smoke and carbon monoxide alarms on a schedule.',
        '<strong>Communication:</strong> one channel, in writing, answered promptly. Most disputes start as unanswered repair requests.']))
    d.end()

    d.section('plan', 'Your long-term plan and first 90 days',
              'Review each property once a year: rent, costs, condition, mortgage terms and how it fits your goals. Then decide whether to hold, refinance or sell.')
    d.add(table(['Option', 'When it makes sense', 'Watch out for'], [
        ['<strong>Hold</strong>', 'The property works, and your goals haven\'t changed', 'Deferred maintenance and rent falling behind market'],
        ['<strong>Refinance</strong>', 'You\'ve built equity and have a sound use for it', 'Higher payments and thinner cash flow'],
        ['<strong>Sell</strong>', 'Better uses for the money, or your plans have changed', 'Tax on the gain, selling costs and tenant rights']]))
    d.add('<h3>Your first 90 days</h3><ul class="timeline">' + ''.join(f'<li><span class=when>{w}</span><strong>{t}.</strong> {x}</li>' for w, t, x in [
        ('Days 1 to 14', 'Get finance-ready', 'Pre-approval with a lender who understands rentals, down payment and closing funds confirmed, and ownership discussed with your accountant.'),
        ('Days 15 to 30', 'Set the target', 'Choose your strategy, areas and property type, and agree on the numbers a deal must meet.'),
        ('Days 31 to 60', 'Search and analyze', 'Tour properties and run every one through the same analysis, at today\'s rate and a higher one.'),
        ('Days 61 to 90', 'Offer and close', 'Write an offer with the right conditions, review leases and permits, arrange landlord insurance, and plan your first tenancy.')]) + '</ul>')
    d.end()

    d.section('mistakes', 'Common investor mistakes')
    d.add(table(['Mistake', 'What to do instead'], [
        ['Buying on future appreciation alone', 'Make sure the property works on today\'s numbers'],
        ['Leaving out vacancy, repairs and reserves', 'Count every cost, even the irregular ones'],
        ['Buying a unit that isn\'t legal', 'Ask for permits and inspection records before you firm up'],
        ['Skipping tenant screening', 'Use written criteria and check every reference'],
        ['Using a homeowner insurance policy', 'Get a landlord policy with rental income coverage'],
        ['No cash left after closing', 'Keep a reserve for repairs and vacancy'],
        ['Ignoring the rules to save time', 'Follow the Act, the Code and your municipality\'s rules']]))
    d.end()

    cov = b.cover("Ontario Real Estate Investor's Guide",
                  'Strategy, property types, the numbers, financing, landlord rules and your first 90 days, explained in plain language.',
                  os.path.join(b.ASSETS, 'photos/invest.jpg'), 'Current as of December 2026')
    wel = b.welcome([
        'Real estate can be a great long-term investment, but only when the numbers work and the property is run properly. My job is to help you find the right property, test the numbers honestly, and set it up to succeed.',
        "This guide covers the whole process: strategy, property types, the numbers, financing, taxes, adding units, landlord rules and managing tenants. It teaches a method, not a forecast. When you're ready, let's sit down and look at real properties together."],
        '– Rob Vettese',
        ["As an investor myself, I look at every deal through both a practical and a financial lens. I work as part of the Investment Team, so you have people around the table who analyze deals, renovate, build and manage property.",
         "My real estate career began in 2017, when I started as a Leasing Representative at Orangelist while earning my Business Administration degree from Brock University. I became a licensed REALTOR® in 2020, and since then I've guided over 100 clients through a wide range of transactions, from first homes to luxury sales, earning several awards for my sales achievements."])
    bk = b.back("Let's run the numbers", "Thinking about a rental or a project? Send me the address or the idea, and we'll look at whether it works, honestly.")
    await b.build(d, cov, wel, bk, 'rob-vettese-investors-guide.pdf')
