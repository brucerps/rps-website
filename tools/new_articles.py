"""Builds the Vizag articles from new-year-marketing-restaurants-pubs.html as the template. Run from repo root."""
import json, re, html

TEMPLATE = 'new-year-marketing-restaurants-pubs.html'
SITE = 'https://rockpapersscissors.in/'
DATE, DATE_TXT = '2026-12-04', '4 Dec 2026'

ARTICLES = [
 {
  'file': 'restaurant-marketing-vizag.html', 'tag': 'Local marketing', 'mins': '6',
  'title': 'Restaurant marketing in Vizag: how to fill tables in Visakhapatnam',
  'desc': 'A practical restaurant and cafe marketing plan for Vizag (Visakhapatnam): Google Business Profile, Instagram reels, local food creators, Swiggy and Zomato, WhatsApp and reviews.',
  'card': 'How Vizag restaurants, cafes and pubs get found and booked: Google Maps, reels, local creators, delivery apps and reviews.',
  'body': [
   ('p', "Most people in Vizag decide where to eat on their phone: a Google Maps search for “restaurants near me”, a reel from a local food page, or a scroll through Swiggy and Zomato. Restaurants that show up well in those three places fill tables; the rest depend on walk-ins. Here is the plan we use with restaurants, cafes and pubs in Visakhapatnam."),
   ('h2', '1. Win Google Maps first'),
   ('p', "When someone searches for biryani in MVP Colony or a rooftop cafe near the beach, Google shows the map listings before any website. Claim your Google Business Profile, pick the right main category (for example “Seafood restaurant” rather than just “Restaurant”), add your menu, opening hours and price range, and upload real photos of the food, the space and the outside so people recognise you. Post an update every week: a new dish, a weekend offer, live music. Our <a href=\"google-business-profile-checklist.html\">Google Business Profile checklist</a> covers every setting."),
   ('h2', '2. Ask every happy guest for a review'),
   ('p', "Reviews decide the click on Google and the order on delivery apps. Put a QR code on the bill folder and the table tent that opens your Google review form, and ask in person when a table says the food was good. Reply to every review, good or bad, within a day. Reviews that mention the dish and the area, such as “best prawn fry in Siripuram”, also help you show up for those searches."),
   ('h2', '3. Make reels people in Vizag actually share'),
   ('p', "Short videos of food being made, plated and eaten still beat polished photos. Film the tawa, the tandoor, the first cut of a dum biryani, the sea view at sunset. Post three to four reels a week, add the area and Vizag in the caption and location tag, and reply to comments fast. Telugu or Telugu-English captions usually feel more local than English alone. We plan and shoot this as <a href=\"service-content-creation.html\">monthly content</a>."),
   ('h2', '4. Work with local food creators'),
   ('p', "Vizag has an active group of food and lifestyle creators whose followers live in the city. A tasting invite for three or four micro creators often brings more bookings than one big name from outside. Agree what they will post and when, give them a code or a dish name customers can mention, and count how many people use it. See how we run <a href=\"service-influencer-marketing.html\">influencer marketing</a>."),
   ('h2', '5. Treat Swiggy and Zomato as a shop window'),
   ('p', "Many people discover you on a delivery app before they ever visit. Use clear photos for your top ten dishes, short descriptions, and combos that suit one or two people. Keep ratings up by checking packaging and delivery times. Run app offers on slow days instead of every day, so you do not train customers to wait for discounts."),
   ('h2', '6. Keep regulars coming back on WhatsApp'),
   ('p', "Collect phone numbers with consent at billing, then send a short WhatsApp message for real reasons only: a new menu, a festival special, a live-music night. Two or three messages a month is plenty. Regulars are cheaper to bring back than new customers are to find."),
   ('h2', 'A simple weekly rhythm'),
   ('ul', ['Monday: plan the week’s offer and reels', 'Tuesday to Thursday: shoot and post reels, reply to reviews', 'Friday: Google Business Profile post for the weekend', 'Weekend: film the crowd and the food for next week', 'Sunday night: check reviews, bookings and app ratings']),
   ('h2', 'Quick answers'),
   ('h3', 'How can a new restaurant in Vizag get customers fast?'),
   ('p', 'Set up Google Business Profile with photos and the menu, list on Swiggy and Zomato, invite three or four local food creators for a tasting in the first month, and ask every early guest for a Google review.'),
   ('h3', 'Should Vizag restaurants run Instagram ads?'),
   ('p', 'Yes, for launches, weekends and events. Target people within a few kilometres of the restaurant and use your best-performing reels as the ads.'),
   ('h3', 'How many Google reviews does a restaurant need?'),
   ('p', 'There is no fixed number, but aim to keep new reviews coming every week. A steady flow of recent, detailed reviews matters more than one big push.'),
  ],
  'cta': ('Run a restaurant, cafe or pub in Vizag? Our Sagar Nagar studio plans and shoots reels, runs creators and ads, and manages your Google listing.', 'Grow my restaurant'),
  'answer': 'To market a restaurant in Vizag, win Google Maps first with a complete Google Business Profile, collect reviews every week, post 3–4 food reels a week with Vizag locations, invite local food creators, keep Swiggy and Zomato listings sharp, and bring regulars back on WhatsApp.',
  'points': ['Google Business Profile: right category, menu, photos and weekly posts.', 'Reviews: a QR code on the bill and a reply to every review.', 'Reels: 3–4 a week, tagged with the area and Vizag.', 'Local micro creators usually beat one big name.', 'Swiggy, Zomato and WhatsApp bring discovery and repeat visits.'],
  'faqs': [['How can a new restaurant in Vizag get customers fast?', 'Set up Google Business Profile with photos and the menu, list on Swiggy and Zomato, invite three or four local food creators for a tasting in the first month, and ask every early guest for a Google review.'], ['Should Vizag restaurants run Instagram ads?', 'Yes, for launches, weekends and events. Target people within a few kilometres of the restaurant and use your best-performing reels as the ads.'], ['How many Google reviews does a restaurant need?', 'There is no fixed number, but aim to keep new reviews coming every week. A steady flow of recent, detailed reviews matters more than one big push.']]
 },
 {
  'file': 'real-estate-marketing-vizag.html', 'tag': 'Real estate', 'mins': '6',
  'title': 'Real estate marketing in Vizag: how builders get quality leads',
  'desc': 'How builders and developers in Vizag (Visakhapatnam) get quality real estate leads: project branding, site-visit videos, Meta and Google ads, landing pages, RERA details and fast follow-up.',
  'card': 'How Vizag builders and developers get quality leads, not just cheap ones: project films, ads, landing pages and fast follow-up.',
  'body': [
   ('p', "Real estate buyers in Vizag compare projects for weeks before they visit a site. They look at the location, the builder’s track record, photos and videos, and how quickly someone answers their questions. Cheap leads are easy to get; leads that turn into site visits are not. Here is how we approach real estate marketing for builders and developers in Visakhapatnam."),
   ('h2', '1. Give the project a clear identity'),
   ('p', "Every project in Madhurawada, PM Palem, Gajuwaka or Bheemili competes with others a few kilometres away. Decide who the project is for (first-time buyers, families upgrading, NRIs investing back home) and the one reason to choose it, then carry that into the name, brochure, hoardings and ads. Our <a href=\"service-brand-consultancy.html\">brand consultancy</a> starts here."),
   ('h2', '2. Show the site honestly on video'),
   ('p', "Buyers want to see the real place: the approach road, the view from the balcony, the distance to schools and the highway, construction progress month by month. A drone film, a walkthrough of the sample flat and short progress reels build more trust than renders alone. We plan these as <a href=\"service-tv-commercials.html\">ad shoots</a> that also give you weeks of social content."),
   ('h2', '3. Send ads to a page built for one project'),
   ('p', "Meta and Google ads work for real estate when they lead to a fast landing page for that one project: price range, configurations, location map, amenities, RERA registration number and one clear form or WhatsApp button. Sending ads to a home page with every project on it wastes the click. See how we run <a href=\"service-performance-marketing.html\">performance marketing</a> and build <a href=\"service-website-design-development.html\">landing pages</a>."),
   ('h2', '4. Keep RERA details right'),
   ('p', "Under the RERA Act, a registered project’s advertisements need to show its RERA registration number, and the details in ads should match what is registered. Put the number on every ad, brochure and landing page, and avoid promises you cannot put in writing. It protects you and it reassures careful buyers."),
   ('h2', '5. Call every lead within minutes'),
   ('p', "Most real estate ad budgets leak after the form is filled. A lead called within five minutes is far more likely to book a site visit than one called the next day. Route leads straight to the sales team’s phones and WhatsApp, track each one in a simple sheet or CRM, and follow up with the brochure, a video and a site-visit slot. Our <a href=\"service-sales-enablement.html\">sales enablement</a> work sets this up."),
   ('h2', '6. Use Google Maps and reviews for the site office'),
   ('p', "Buyers search the builder’s name and the project name on Google before they visit. Give the site office its own Google Business Profile with photos, hours and directions, and ask buyers who have booked or moved in for reviews."),
   ('h2', 'What to measure every week'),
   ('ul', ['Cost per lead, and cost per site visit', 'Share of leads called within five minutes', 'Site visits booked and completed', 'Bookings by source: Meta, Google, referrals, walk-ins', 'Which creatives and audiences bring visits, not just forms']),
   ('h2', 'Quick answers'),
   ('h3', 'Are Meta ads or Google ads better for real estate in Vizag?'),
   ('p', 'Use both. Google ads catch people already searching for flats or plots in an area; Meta ads build interest with videos among people who fit the buyer profile. Judge both by site visits, not by lead count.'),
   ('h3', 'Why are real estate leads often poor quality?'),
   ('p', 'Usually because the ad promises too little friction: no price range, no location, instant forms. Showing the price band and location, and calling leads within minutes, filters out casual enquiries.'),
   ('h3', 'Do I need a separate website for each project?'),
   ('p', 'Not a full website, but each project needs its own fast landing page with price range, configurations, location, RERA number and one clear way to enquire.'),
  ],
  'cta': ('Launching a project in Vizag? Our Sagar Nagar studio handles project branding, site films, ads, landing pages and lead follow-up.', 'Plan my project launch'),
  'answer': 'Builders in Vizag get quality real estate leads by giving each project a clear identity, showing the site honestly on video, sending Meta and Google ads to a one-project landing page with the RERA number, calling every lead within minutes, and judging campaigns by site visits rather than lead count.',
  'points': ['Decide who the project is for and the one reason to choose it.', 'Drone films, walkthroughs and progress reels build trust.', 'One landing page per project, with price range and RERA number.', 'Call every lead within minutes and track it.', 'Measure cost per site visit, not just cost per lead.'],
  'faqs': [['Are Meta ads or Google ads better for real estate in Vizag?', 'Use both. Google ads catch people already searching for flats or plots in an area; Meta ads build interest with videos among people who fit the buyer profile. Judge both by site visits, not by lead count.'], ['Why are real estate leads often poor quality?', 'Usually because the ad promises too little friction: no price range, no location, instant forms. Showing the price band and location, and calling leads within minutes, filters out casual enquiries.'], ['Do I need a separate website for each project?', 'Not a full website, but each project needs its own fast landing page with price range, configurations, location, RERA number and one clear way to enquire.']]
 },
]

def e(s): return html.escape(s, quote=True)

tpl = open(TEMPLATE, encoding='utf-8').read()
tpl = re.sub(r'\n?<!--seo:(\w[\w-]*)-->.*?<!--/seo:\1-->', '', tpl, flags=re.S)
old_title = re.search(r'<title>(.*?)</title>', tpl, re.S).group(1)
old_desc = re.search(r'<meta name="description" content="(.*?)">', tpl).group(1)
content = json.load(open('tools/seo-content.json', encoding='utf-8'))
cards = ''
for a in ARTICLES:
    s = tpl
    full = a['title'] + ' — Rock Papers Scissors'
    s = s.replace(f'<title>{old_title}</title>', f'<title>{e(full)}</title>')
    s = s.replace(old_desc, e(a['desc']))
    s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{e(full)}">', s)
    s = s.replace('new-year-marketing-restaurants-pubs.html', a['file'])
    # schema: Article + FAQPage
    art = {"@context": "https://schema.org", "@type": "Article", "headline": a['title'], "description": a['desc'], "datePublished": DATE, "dateModified": DATE,
           "author": {"@type": "Organization", "name": "Rock Papers Scissors", "url": SITE}, "publisher": {"@type": "Organization", "name": "Rock Papers Scissors", "url": SITE, "logo": {"@type": "ImageObject", "url": SITE + "icons/apple-touch-icon.png"}},
           "mainEntityOfPage": SITE + a['file'], "image": SITE + "og-image.jpg", "about": {"@type": "Place", "name": "Visakhapatnam, Andhra Pradesh, India"}}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": x}} for q, x in a['faqs']]}
    lds = list(re.finditer(r'<script type="application/ld\+json">.*?</script>', s, re.S))
    for m in lds:
        d = json.loads(re.search(r'>(.*)</script>', m.group(0), re.S).group(1))
        t = d.get('@type')
        if t == 'Article': s = s.replace(m.group(0), '<script type="application/ld+json">' + json.dumps(art, ensure_ascii=False) + '</script>')
        elif t == 'FAQPage': s = s.replace(m.group(0), '<script type="application/ld+json">' + json.dumps(faq, ensure_ascii=False) + '</script>')
        elif t == 'BreadcrumbList':
            d['itemListElement'][-1]['name'] = a['title']; d['itemListElement'][-1]['item'] = SITE + a['file']
            s = s.replace(m.group(0), '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>')
    # article body
    body = []
    for kind, v in a['body']:
        if kind == 'ul': body.append('<ul>' + ''.join(f'<li>{e(x)}</li>' for x in v) + '</ul>')
        elif kind == 'p': body.append(f'<p>{v}</p>')   # paragraphs carry their own links
        else: body.append(f'<{kind}>{e(v)}</{kind}>')
    body.append(f'<div class="ins-cta"><p>{e(a["cta"][0])}</p><a class="btn btn-primary" href="contact.html"><span>{e(a["cta"][1])}</span><b class="arr" aria-hidden="true">→</b></a></div>')
    head = (f'<header class="ins-head">\n      <a class="ins-back" href="insights.html">← All insights</a>\n'
            f'      <div class="chip"><span class="pulse" aria-hidden="true"></span>{e(a["tag"])}<span class="sep" aria-hidden="true"></span><span class="dim">{a["mins"]} min read</span></div>\n'
            f'      <h1>{e(a["title"])}</h1>\n      <p class="ins-lede">{e(a["desc"])}</p>\n      <p class="ins-by">Rock Papers Scissors · Vizag &amp; Bengaluru · {DATE_TXT}</p>\n    </header>')
    i, j = s.index('<header class="ins-head">'), s.index('</article>')
    s = s[:i] + head + '\n    <div class="ins-body">' + '\n'.join(body) + '</div>\n  ' + s[j:]
    open(a['file'], 'w', encoding='utf-8').write(s)
    content[a['file']] = {'answer': a['answer'], 'points': a['points']}
    cards += (f'<a class="ins-card" href="{a["file"]}"><span class="k">{e(a["tag"])} · {a["mins"]} min</span><h2>{e(a["title"])}</h2>'
              f'<p>{e(a["card"])}</p><span class="more">Read <b aria-hidden="true">→</b></span></a>')
json.dump(content, open('tools/seo-content.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
ins = open('insights.html', encoding='utf-8').read()
if ARTICLES[0]['file'] not in ins:
    ins = ins.replace('<div class="ins-grid">', '<div class="ins-grid">' + cards, 1)
    open('insights.html', 'w', encoding='utf-8').write(ins)
print('ok')
