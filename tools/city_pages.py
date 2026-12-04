"""Service + city pages, cost guides and Telugu pages, built from marketing-agency-vizag.html as the layout.
Run from the repo root, then run tools/seo_build.py."""
import json, re, html

SITE = 'https://rockpapersscissors.in/'
PHONE_TXT = '+91 63620 12456'
TEMPLATE = 'marketing-agency-vizag.html'
BLR = {"@type": "City", "name": "Bengaluru", "alternateName": "Bangalore"}
VZG = {"@type": "City", "name": "Visakhapatnam", "alternateName": "Vizag"}
STUDIO_BLR = 'Studio: No. 58/59, 1st Cross, B Cross, Bannerghatta Road, Bilekahalli, Bengaluru 560076 · ' + PHONE_TXT
STUDIO_VZG = 'Studio: Sagar Nagar, Visakhapatnam, Andhra Pradesh 530048 · ' + PHONE_TXT

L = lambda href, text: f'<a href="{href}">{text}</a>'

PAGES = [
# ---------------------------------------------------------------- ad shoots
dict(file='ad-shoot-company-bangalore.html', city=BLR, chip='Bengaluru studio', back=('services.html', 'All services'), by=STUDIO_BLR,
 service='Ad shoots and commercial shoots', link='service-tv-commercials.html',
 title='Ad shoot and commercial shoot company in Bengaluru (Bangalore)',
 desc='Rock Papers Scissors plans and shoots ads, product shoots, brand films and TV commercials in Bengaluru: script, crew, locations, models and edit, with cut-downs for Instagram, YouTube and ads.',
 body=[
  ('h2', 'Ad shoots in Bengaluru, end to end'),
  ('p', 'We handle the whole shoot so you deal with one team: the idea and script, the shot list, crew, location, models or creators, the shoot day and the edit. Every shoot is planned for where the film will run, so you get the main ad plus short versions for reels, YouTube and paid ads from the same day. See the full ' + L('service-tv-commercials.html', 'TV commercials and ad shoots') + ' service.'),
  ('h2', 'What we shoot'),
  ('ul', ['Product shoots for D2C brands: catalogue, lifestyle and ad creatives', 'Ad films and brand films for launches', 'TV commercials delivered to broadcast standard', 'Reels and short ads with creators and models', 'Food, cafe and restaurant shoots', 'Real estate and office-space walkthroughs']),
  ('h2', 'Why plan the shoot with the ads team'),
  ('p', 'Most shoots fail later, in the ads account: the hook is too slow, the product appears too late, or there is only one version to test. Because the same team runs ' + L('service-performance-marketing.html', 'performance marketing') + ', we plan several hooks and lengths on the shoot day, so you have creatives to test from week one.'),
  ('h2', 'Locations across Bengaluru'),
  ('p', 'Our studio is on Bannerghatta Road, and we shoot across the city: Koramangala, Indiranagar, HSR Layout, Whitefield, Jayanagar, JP Nagar and on location at your store, factory, office or site.'),
  ('h2', 'Quick answers'),
 ],
 faqs=[('How much does an ad shoot cost in Bengaluru?', 'It depends on the shoot days, crew, locations, models and edits. A simple product or reel shoot costs far less than a TV commercial. Read our ' + 'guide to ad shoot costs in India, or send a brief and we quote within one working day.'),
       ('Do you provide models and creators for the shoot?', 'Yes. We cast models and work with Bengaluru creators, and manage their briefs, contracts and usage rights.'),
       ('Can one shoot give us content for a whole month?', 'Yes. We plan the shot list so one shoot day delivers the main ad, short cuts for ads and a set of reels and stills.')],
 cta=('Planning a shoot in Bengaluru? Send us the product, the date and the budget range, and we will send a shoot plan.', 'Plan my shoot'),
 answer='Rock Papers Scissors is an ad shoot and commercial shoot company in Bengaluru. We write the script, bring the crew, locations and models, shoot and edit product shoots, ad films, brand films and TV commercials, and deliver short versions for Instagram, YouTube and ads from the same shoot.',
 points=['Script, crew, locations, models and edit handled by one team.', 'Product shoots, ad films, brand films, TV commercials and reels.', 'Several hooks and lengths planned for ad testing.', 'Studio on Bannerghatta Road; we shoot across Bengaluru.', 'Send a brief and get a quote within one working day.']),

dict(file='ad-shoot-company-vizag.html', city=VZG, chip='Vizag studio', back=('services.html', 'All services'), by=STUDIO_VZG,
 service='Ad shoots and commercial shoots', link='service-tv-commercials.html',
 title='Ad shoot and commercial shoot company in Vizag (Visakhapatnam)',
 desc='Ad shoots, product shoots, ad films and commercials in Vizag (Visakhapatnam) by Rock Papers Scissors: Telugu and English scripts, local crews and locations, and edits for Instagram, YouTube and ads.',
 body=[
  ('h2', 'Ad shoots in Vizag with a Bengaluru-standard team'),
  ('p', 'Vizag businesses often have to choose between a local videographer and flying in a big-city agency. We give you both: a studio in Sagar Nagar, local crews who know the city, and the same planning, scripting and editing standards as our Bengaluru studio. See the full ' + L('service-tv-commercials.html', 'TV commercials and ad shoots') + ' service.'),
  ('h2', 'What we shoot in Vizag'),
  ('ul', ['Restaurant, cafe and pub shoots: food, bar and events', 'Real estate project films, drone shots and walkthroughs', 'Jewellery, fashion and retail product shoots', 'Ad films and commercials in Telugu and English', 'Reels with local Vizag creators', 'Hospital, school and institution films']),
  ('h2', 'Telugu scripts that sound local'),
  ('p', 'An ad for Vizag should sound like Vizag. We write scripts and captions in Telugu, English or a natural mix, cast local faces, and shoot places people recognise, from the beach road to your own store.'),
  ('h2', 'Locations we cover'),
  ('p', 'Sagar Nagar, Rushikonda, MVP Colony, Siripuram, Dwaraka Nagar, Madhurawada, Gajuwaka, Bheemili and on location anywhere in and around Visakhapatnam. For hospitality brands, see our guide to ' + L('restaurant-marketing-vizag.html', 'restaurant marketing in Vizag') + '; for builders, ' + L('real-estate-marketing-vizag.html', 'real estate marketing in Vizag') + '.'),
  ('h2', 'Quick answers'),
 ],
 faqs=[('Is there an ad film company in Vizag that also runs the ads?', 'Yes. Rock Papers Scissors shoots ad films and product shoots in Vizag and also runs the Meta and Google ads that use them.'),
       ('Do you shoot in Telugu?', 'Yes. We write and shoot in Telugu, English or a mix, and work with local Vizag talent and creators.'),
       ('How early should we book a shoot?', 'Two to three weeks ahead is ideal for scripting, casting and locations. Simple product or reel shoots can be arranged faster.')],
 cta=('Planning a shoot in Vizag? Tell us what you want to show and when, and we will send a shoot plan.', 'Plan my shoot'),
 answer='Rock Papers Scissors shoots ads, product shoots, ad films and commercials in Vizag (Visakhapatnam) from its Sagar Nagar studio, with Telugu and English scripts, local crews and locations, and edits for Instagram, YouTube and ads.',
 points=['Studio in Sagar Nagar, Visakhapatnam, open daily 8 am to 8 pm.', 'Restaurant, real estate, retail and jewellery shoots.', 'Telugu, English or mixed scripts with local talent.', 'Same team runs the ads that use the footage.', 'Quote within one working day of your brief.']),

# ---------------------------------------------------------------- branding
dict(file='branding-agency-bangalore.html', city=BLR, chip='Bengaluru studio', back=('services.html', 'All services'), by=STUDIO_BLR,
 service='Branding and brand identity', link='service-brand-consultancy.html',
 title='Branding agency in Bengaluru (Bangalore) for D2C and consumer brands',
 desc='Rock Papers Scissors is a branding agency in Bengaluru: positioning, naming, logo and identity, packaging direction, tone of voice and brand guides for D2C brands, startups and local businesses.',
 body=[
  ('h2', 'Branding that the whole team can use'),
  ('p', 'A brand is more than a logo. It is the one idea you stand for, the name, the voice and the look, written down so every designer, agency and employee gets it right. We work through ' + L('service-brand-consultancy.html', 'brand consultancy') + ' first, then design the identity and carry it into content, packaging, website and ads.'),
  ('h2', 'What you get'),
  ('ul', ['Positioning: who the brand is for and why it wins', 'Naming options and domain checks', 'Logo, colours, typography and visual identity', 'Tone of voice and key messages', 'Packaging and label direction', 'A brand guide your team and vendors can follow']),
  ('h2', 'Built for D2C and consumer brands'),
  ('p', 'Bengaluru has more new D2C and consumer brands than almost any Indian city, which means a crowded shelf and a crowded feed. We design brands to stand out in the places people actually decide: a 2-second scroll, a marketplace thumbnail and a quick-commerce listing.'),
  ('h2', 'From brand to launch'),
  ('p', 'Once the brand is set, the same team can launch it: ' + L('ad-shoot-company-bangalore.html', 'product and ad shoots') + ', ' + L('website-design-company-bangalore.html', 'the website') + ' and ' + L('social-media-agency-bangalore.html', 'social media') + ', so nothing gets lost between agencies.'),
  ('h2', 'Quick answers'),
 ],
 faqs=[('How long does a branding project take?', 'Most branding projects take four to eight weeks, from discovery and positioning to the final brand guide.'),
       ('Can you rebrand an existing business?', 'Yes. We keep what customers already recognise and fix what is holding the brand back, then plan how to roll out the change.'),
       ('Do you also design packaging?', 'Yes. We set packaging and label direction as part of the identity and can carry it through to final artwork.')],
 cta=('Launching or rebranding in Bengaluru? Tell us about the brand and we will suggest where to start.', 'Start my brand'),
 answer='Rock Papers Scissors is a branding agency in Bengaluru for D2C, consumer brands and startups. We set positioning, naming, logo and identity, tone of voice and packaging direction, and write it into a brand guide, then launch it with shoots, a website and social media.',
 points=['Positioning, naming, identity and tone of voice.', 'Packaging direction and a usable brand guide.', 'Built to stand out on feeds, marketplaces and quick commerce.', 'Same team can launch the brand: shoots, website, social.', 'Typical projects take four to eight weeks.']),

dict(file='branding-agency-vizag.html', city=VZG, chip='Vizag studio', back=('services.html', 'All services'), by=STUDIO_VZG,
 service='Branding and brand identity', link='service-brand-consultancy.html',
 title='Branding agency in Vizag (Visakhapatnam)',
 desc='Branding agency in Vizag: logo and brand identity, naming, positioning, packaging and signage direction, and brand guides for Visakhapatnam businesses, from Rock Papers Scissors in Sagar Nagar.',
 body=[
  ('h2', 'Look like the business you want to be'),
  ('p', 'Many good Vizag businesses still look like they did on day one: an old logo, mismatched signboards, a different look on every post. We fix that with a clear identity, built through ' + L('service-brand-consultancy.html', 'brand consultancy') + ', that works on a shop front, a menu, an Instagram grid and a hoarding.'),
  ('h2', 'What we design'),
  ('ul', ['Logo and visual identity', 'Names and taglines in English and Telugu', 'Signage, menu and store branding direction', 'Packaging and labels', 'Social media templates', 'A simple brand guide for printers and staff']),
  ('h2', 'For new launches and rebrands'),
  ('p', 'Restaurants, cafes, clinics, real estate projects, jewellers and retail stores across Visakhapatnam come to us before an opening or a second branch. We also take the brand into ' + L('ad-shoot-company-vizag.html', 'shoots') + ' and ' + L('social-media-agency-vizag.html', 'social media') + ' so the new look shows up everywhere at once.'),
  ('h2', 'Quick answers'),
 ],
 faqs=[('Do you design logos in Telugu?', 'Yes. We design names, logos and taglines in English, Telugu or both.'),
       ('How long does a logo and identity take?', 'A logo and core identity usually take three to five weeks, including two rounds of changes.'),
       ('Can you help with a new branch or franchise look?', 'Yes. We create store, signage and menu guidelines so every branch looks the same.')],
 cta=('Opening or rebranding in Vizag? Tell us about the business and the date.', 'Start my brand'),
 answer='Rock Papers Scissors is a branding agency in Vizag (Visakhapatnam). From our Sagar Nagar studio we design logos and brand identities, names and taglines in English and Telugu, signage and packaging direction, and brand guides for new launches and rebrands.',
 points=['Logo, identity, names and taglines in English and Telugu.', 'Signage, menu, store and packaging direction.', 'Social media templates and a simple brand guide.', 'For restaurants, clinics, real estate, jewellery and retail.', 'Studio in Sagar Nagar, open daily 8 am to 8 pm.']),

# ---------------------------------------------------------------- social media
dict(file='social-media-agency-bangalore.html', city=BLR, chip='Bengaluru studio', back=('services.html', 'All services'), by=STUDIO_BLR,
 service='Social media marketing', link='service-social-media-marketing.html',
 title='Social media marketing agency in Bengaluru (Bangalore)',
 desc='Social media marketing agency in Bengaluru: Instagram, Facebook, LinkedIn and YouTube strategy, monthly content and reels, community management, creators and ads, from Rock Papers Scissors.',
 body=[
  ('h2', 'Social media that brings customers, not just likes'),
  ('p', 'We run your pages as one plan: what to post, when, how to reply and how to grow, measured against enquiries and sales. See our ' + L('service-social-media-marketing.html', 'social media marketing') + ' and ' + L('service-content-creation.html', 'content creation') + ' services.'),
  ('h2', 'What a monthly plan includes'),
  ('ul', ['Platform strategy for Instagram, Facebook, LinkedIn and YouTube', 'Monthly content calendar, posts, carousels and reels', 'A monthly shoot day for fresh photos and video', 'Captions, comments and DM replies', 'Creator and influencer collaborations', 'A monthly report on reach, engagement and leads']),
  ('h2', 'Pricing'),
  ('p', 'Monthly social media retainers for small and growing brands in Bengaluru typically start from around ₹30,000 to ₹50,000 a month, with ads budgets on top. Read the full ' + L('social-media-management-cost-india.html', 'social media management cost guide') + '.'),
  ('h2', 'Quick answers'),
 ],
 faqs=[('Do you shoot reels or only design posts?', 'We do both. Plans include reels and a regular shoot day, not only static designs.'),
       ('How soon will we see results from social media?', 'Consistency shows in the first two to three months; ads and creators speed it up. We report every month on what to change.'),
       ('Do you handle LinkedIn for B2B companies?', 'Yes. We run LinkedIn pages and founder profiles for B2B and startup clients.')],
 cta=('Want your pages to bring in customers? Tell us your goals and we will send a monthly plan.', 'Get a social plan'),
 answer='Rock Papers Scissors is a social media marketing agency in Bengaluru. We plan, shoot and post content and reels for Instagram, Facebook, LinkedIn and YouTube, reply to your community, work with creators and run ads, with retainers typically from about ₹30,000 to ₹50,000 a month.',
 points=['Strategy, calendar, posts, carousels and reels every month.', 'A regular shoot day for fresh content.', 'Comments, DMs and creator collaborations handled.', 'Retainers typically from ₹30,000–₹50,000 a month plus ads.', 'Monthly report on reach, engagement and leads.']),

dict(file='social-media-agency-vizag.html', city=VZG, chip='Vizag studio', back=('services.html', 'All services'), by=STUDIO_VZG,
 service='Social media marketing', link='service-social-media-marketing.html',
 title='Social media marketing agency in Vizag (Visakhapatnam)',
 desc='Social media marketing agency in Vizag: Instagram and Facebook management, Telugu and English reels, local creators, Google Business Profile and ads for Visakhapatnam businesses.',
 body=[
  ('h2', 'Local content for Vizag customers'),
  ('p', 'People in Vizag follow pages that feel local: Telugu captions, places they recognise, faces they know. We plan and shoot content that way and post it consistently. See our ' + L('service-social-media-marketing.html', 'social media marketing') + ' service.'),
  ('h2', 'What we manage'),
  ('ul', ['Instagram and Facebook pages, with reels every week', 'Telugu, English and mixed captions', 'Local Vizag food and lifestyle creators', 'Google Business Profile posts and reviews', 'Meta ads to people near your business', 'A monthly report on reach, enquiries and footfall']),
  ('h2', 'Pricing'),
  ('p', 'Monthly social media packages for local businesses in Vizag typically start from around ₹20,000 to ₹40,000 a month, with ads budgets and larger shoots on top. Read the full ' + L('social-media-management-cost-india.html', 'cost guide') + '. Restaurants should also see ' + L('restaurant-marketing-vizag.html', 'restaurant marketing in Vizag') + '.'),
  ('h2', 'Quick answers'),
 ],
 faqs=[('Do you post in Telugu?', 'Yes. We write captions and scripts in Telugu, English or a mix, depending on your customers.'),
       ('Can you grow a restaurant or pub page in Vizag?', 'Yes. Food and nightlife pages grow fastest with weekly reels, local creators and Google reviews, which we run together.'),
       ('Is Google Business Profile part of social media management?', 'We include Google Business Profile posts and review replies, because that is where most local customers find you.')],
 cta=('Want a page that brings people through your door? Tell us about your business.', 'Get a social plan'),
 answer='Rock Papers Scissors is a social media marketing agency in Vizag (Visakhapatnam). We manage Instagram and Facebook with weekly reels, Telugu and English captions, local creators, Google Business Profile and Meta ads, with packages typically from about ₹20,000 to ₹40,000 a month.',
 points=['Weekly reels and posts with local Vizag content.', 'Telugu, English or mixed captions.', 'Local creators, Google Business Profile and Meta ads.', 'Packages typically from ₹20,000–₹40,000 a month plus ads.', 'Monthly report on reach, enquiries and footfall.']),

# ---------------------------------------------------------------- digital marketing vizag
dict(file='digital-marketing-agency-vizag.html', city=VZG, chip='Vizag studio', back=('services.html', 'All services'), by=STUDIO_VZG,
 service='Digital marketing', link='service-performance-marketing.html',
 title='Digital marketing agency in Vizag (Visakhapatnam)',
 desc='Digital marketing agency in Vizag: Meta and Google ads, SEO and Google Business Profile, social media, websites and lead follow-up for Visakhapatnam businesses, from Rock Papers Scissors.',
 body=[
  ('h2', 'Digital marketing measured in enquiries'),
  ('p', 'Most businesses in Vizag do not need more likes; they need more calls, bookings and walk-ins. We set up tracking first, then run the channels that bring those: ' + L('service-performance-marketing.html', 'Meta and Google ads') + ', search, social media and your website.'),
  ('h2', 'What we run'),
  ('ul', ['Meta (Facebook and Instagram) and Google ads', 'SEO, Google Business Profile and reviews', 'AI search visibility for ChatGPT and Google AI answers', 'Social media and reels', 'Fast landing pages and websites', 'Lead tracking and follow-up for your sales team']),
  ('h2', 'Getting found on Google and AI search'),
  ('p', 'When someone searches for a service in Vizag, the map listings and AI answers come first. We fix your listing, reviews and website so you show up there too. Read how in our guides on ' + L('google-business-profile-checklist.html', 'Google Business Profile') + ' and ' + L('ai-search-visibility-india.html', 'AI search') + '.'),
  ('h2', 'Quick answers'),
 ],
 faqs=[('Which is better for a Vizag business, Google ads or Instagram ads?', 'Google ads catch people already searching for your service; Instagram and Facebook ads build demand nearby. Most local businesses do best with both, judged by enquiries.'),
       ('Do you do SEO for local businesses in Vizag?', 'Yes. We fix your Google Business Profile, reviews, website pages and local listings so you show up for searches in Visakhapatnam.'),
       ('How is the ad budget handled?', 'Ad spend is paid to Meta or Google directly, separate from our fee, so you always see where it goes.')],
 cta=('Want more calls and bookings in Vizag? Tell us what you sell and who buys it.', 'Get a growth plan'),
 answer='Rock Papers Scissors is a digital marketing agency in Vizag (Visakhapatnam). We run Meta and Google ads, SEO and Google Business Profile, AI search visibility, social media and websites, and set up lead tracking, all measured by calls, bookings and walk-ins.',
 points=['Meta and Google ads judged by enquiries, not clicks.', 'SEO, Google Business Profile and reviews.', 'Visibility in ChatGPT and Google AI answers.', 'Social media, landing pages and websites.', 'Lead tracking and follow-up for your sales team.']),

# ---------------------------------------------------------------- website design bangalore
dict(file='website-design-company-bangalore.html', city=BLR, chip='Bengaluru studio', back=('services.html', 'All services'), by=STUDIO_BLR,
 service='Website design and development', link='service-website-design-development.html',
 title='Website design company in Bengaluru (Bangalore)',
 desc='Website design and development in Bengaluru by Rock Papers Scissors: fast, mobile-first websites and landing pages for brands and businesses, built with SEO, schema and tracking from day one.',
 body=[
  ('h2', 'Websites that load fast and bring enquiries'),
  ('p', 'Most visitors arrive on a phone, often on a patchy connection, and decide in seconds. We design and build sites that load fast, read clearly and make the next step obvious. See the full ' + L('service-website-design-development.html', 'website design and development') + ' service.'),
  ('h2', 'What every site includes'),
  ('ul', ['Site map, wireframes and page design', 'Mobile-first build, tested on real phones', 'SEO set-up: titles, headings, schema and sitemap', 'Google Analytics and Search Console', 'Call, WhatsApp and enquiry buttons that work', 'Training so your team can update it']),
  ('h2', 'Built to be found'),
  ('p', 'A website that nobody finds is a brochure in a drawer. We build search into the structure: one clear topic per page, answers to real questions, FAQs, local business schema and internal links, so Google and AI tools understand what you do and where.'),
  ('h2', 'Quick answers'),
 ],
 faqs=[('How long does it take to build a website?', 'A focused business website usually takes three to six weeks; larger sites and online stores take longer.'),
       ('Will I be able to edit the website myself?', 'Yes. We set it up so your team can update text, images and pages, and we train you before handover.'),
       ('Do you build landing pages for ads?', 'Yes. We build fast one-page landing pages for ad campaigns, with tracking and a clear enquiry button.')],
 cta=('Need a new website or a faster one? Tell us what it has to do.', 'Plan my website'),
 answer='Rock Papers Scissors is a website design company in Bengaluru. We design and build fast, mobile-first websites and landing pages with SEO, schema, Analytics, Search Console and clear call, WhatsApp and enquiry buttons, and train your team to update them.',
 points=['Mobile-first design, tested on real phones.', 'SEO built in: headings, schema, sitemap, FAQs.', 'Analytics and Search Console set up from day one.', 'Call, WhatsApp and enquiry buttons that work.', 'Most business sites take three to six weeks.']),

# ---------------------------------------------------------------- cost guides
dict(file='social-media-management-cost-india.html', city=None, chip='Pricing guide', back=('insights.html', 'All insights'), by='Rock Papers Scissors · Bengaluru & Vizag · 4 Dec 2026',
 service=None, article=True, tag='Pricing', mins='5',
 title='How much does social media management cost in India? (2026)',
 desc='What social media management costs in India in 2026, what is included at each level, and what drives the price: content, reels, shoots, creators, ads and reporting. With real starting prices from Bengaluru and Vizag.',
 body=[
  ('p', 'Social media management in India can cost anything from a few thousand rupees a month for a freelancer posting designs to several lakh for a full brand team. The price mostly depends on how much original content is made, especially video, and whether ads and creators are included.'),
  ('h2', 'What we charge'),
  ('p', 'At Rock Papers Scissors, monthly packages for local businesses in Vizag typically start from around ₹20,000 to ₹40,000 a month, and retainers for small and growing brands in Bengaluru from around ₹30,000 to ₹50,000 a month. Packages with a monthly shoot day, reels every week and community management sit at the upper end and above. Ad spend is always separate and paid directly to Meta or Google.'),
  ('h2', 'What changes the price'),
  ('ul', ['Number of posts and reels a month', 'Whether there is a monthly shoot or you supply the photos', 'Community management: replying to comments and DMs', 'Number of platforms: Instagram, Facebook, LinkedIn, YouTube', 'Influencer and creator collaborations', 'Ads management and reporting']),
  ('h2', 'Creators and influencers'),
  ('p', 'Creator fees are paid on top. Micro creators with under about 30,000 followers often charge a few thousand rupees per post or reel, and a handful of them usually beats one big name for local and D2C brands. See ' + L('service-influencer-marketing.html', 'influencer marketing') + '.'),
  ('h2', 'Cheap versus good value'),
  ('p', 'A cheap package that posts templates nobody watches costs more in the end than one that brings enquiries. Ask any agency what they will measure every month, who shoots the video and who replies to customers.'),
  ('h2', 'Quick answers'),
 ],
 faqs=[('What is the average cost of social media management in India?', 'For small businesses, agency packages commonly start from around ₹20,000 to ₹50,000 a month, depending on city, content volume and whether video shoots are included. Ad spend is extra.'),
       ('Is ad spend included in social media management fees?', 'Usually not. Ad spend is paid to Meta or Google directly; the agency fee covers strategy, content, management and reporting.'),
       ('How much do micro-influencers charge in India?', 'Micro creators with under about 30,000 followers often charge a few thousand rupees per post or reel, depending on niche, city and usage rights.')],
 cta=('Want a fixed monthly quote? Tell us your platforms and goals and we reply within one working day.', 'Get my quote'),
 answer='Social media management in India typically costs from about ₹20,000 to ₹50,000 a month for small businesses with an agency. At RPS, Vizag packages start around ₹20,000–₹40,000 and Bengaluru retainers around ₹30,000–₹50,000 a month; video shoots, creators and ads add to it.',
 points=['Vizag packages: about ₹20,000–₹40,000 a month.', 'Bengaluru retainers: about ₹30,000–₹50,000 a month.', 'Video and a monthly shoot day move the price most.', 'Ad spend and creator fees are paid on top.', 'Judge value by enquiries, not by post count.']),

dict(file='ad-shoot-cost-india.html', city=None, chip='Pricing guide', back=('insights.html', 'All insights'), by='Rock Papers Scissors · Bengaluru & Vizag · 4 Dec 2026',
 service=None, article=True, tag='Pricing', mins='5',
 title='How much does an ad shoot cost in India? What drives the price',
 desc='What decides the cost of an ad shoot, product shoot or TV commercial in India: shoot days, crew, locations, models, props, edits and usage rights, and how to brief for an accurate quote.',
 body=[
  ('p', 'Ad shoots in India range from a one-person reel shoot at your store to a multi-day TV commercial with a large crew. Two shoots that sound the same can differ ten times in price, so it helps to know what you are paying for before you compare quotes.'),
  ('h2', 'The six things that decide the price'),
  ('ul', ['Shoot days: one day costs far less than three', 'Crew size: director, camera, lighting, art, styling', 'Location: your store, a rented location or a studio set', 'Talent: models, actors, creators and their usage rights', 'Props, sets and food styling', 'Edits: one film, or many cuts for reels, YouTube and ads']),
  ('h2', 'Product and reel shoots'),
  ('p', 'For D2C, food and retail brands, a well-planned single-day product or reel shoot is usually the best value: it can deliver catalogue images, lifestyle stills and a month of short videos at once.'),
  ('h2', 'Ad films and TV commercials'),
  ('p', 'Commercials need more pre-production: script, storyboard, casting, locations and often licensed music. Broadcast delivery adds technical checks and formats. Budget for time as well as money; good commercials are planned weeks ahead.'),
  ('h2', 'How to get an accurate quote'),
  ('p', 'Send the product, where the film will run, the number of versions you need, a reference you like and a budget range. Our guide on ' + L('marketing-agency-brief-guide.html', 'how to brief an agency') + ' explains what to include. We plan shoots in ' + L('ad-shoot-company-bangalore.html', 'Bengaluru') + ' and ' + L('ad-shoot-company-vizag.html', 'Vizag') + '.'),
  ('h2', 'Quick answers'),
 ],
 faqs=[('What is the cheapest way to get ad videos for Instagram?', 'A single, well-planned shoot day that captures many short clips and stills, then edited into several reels and ad versions.'),
       ('Why do ad shoot quotes vary so much?', 'Because crew size, days, locations, talent, props and the number of edits change a lot between quotes. Compare quotes line by line.'),
       ('Are model and music fees included in ad shoot quotes?', 'Not always. Check whether talent, usage rights and licensed music are included or charged separately.')],
 cta=('Want a shoot quote? Send the product, the use and a budget range, and we reply within one working day.', 'Get a shoot quote'),
 answer='The cost of an ad shoot in India depends on six things: shoot days, crew size, location, talent and usage rights, props and sets, and how many edits you need. A single-day product or reel shoot is the best value for most brands; TV commercials cost more because of pre-production and broadcast delivery.',
 points=['Shoot days and crew size move the price most.', 'Locations, talent and usage rights add to it.', 'One planned shoot day can give a month of reels.', 'TV commercials need more pre-production time.', 'Send product, use, versions and a budget for an accurate quote.']),
]

TELUGU = [
dict(file='marketing-agency-vizag-te.html', en='marketing-agency-vizag.html', city=VZG, chip='వైజాగ్ స్టూడియో', back=('marketing-agency-vizag.html', 'English'), by=STUDIO_VZG,
 service='Marketing and branding', link='services.html',
 title='వైజాగ్‌లో మార్కెటింగ్ మరియు బ్రాండింగ్ ఏజెన్సీ | Rock Papers Scissors',
 desc='Rock Papers Scissors వైజాగ్ (విశాఖపట్నం) లోని మార్కెటింగ్ ఏజెన్సీ: బ్రాండింగ్, ఆడ్ షూట్స్, సోషల్ మీడియా, Google మరియు Meta యాడ్స్, వెబ్‌సైట్లు.',
 te=True,
 body=[
  ('h2', 'మేము ఏమి చేస్తాం'),
  ('p', 'సాగర్ నగర్‌లోని మా స్టూడియో నుండి వైజాగ్ వ్యాపారాలు కస్టమర్లకు కనిపించేలా, ఎంచుకునేలా సహాయం చేస్తాం. స్ట్రాటజీ, క్రియేటివ్, ఎగ్జిక్యూషన్ — అన్నీ ఒకే టీమ్.'),
  ('ul', ['బ్రాండింగ్: లోగో, పేరు, ట్యాగ్‌లైన్', 'ఆడ్ షూట్స్, ప్రొడక్ట్ షూట్స్, ఆడ్ ఫిలింస్', 'Instagram, Facebook పేజీలు, రీల్స్', 'Google మరియు Meta యాడ్స్', 'Google Business Profile, రివ్యూలు', 'వెబ్‌సైట్లు, ల్యాండింగ్ పేజీలు']),
  ('h2', 'తెలుగులో కంటెంట్'),
  ('p', 'వైజాగ్ కస్టమర్లకు దగ్గరగా అనిపించేలా తెలుగు, ఇంగ్లీష్ లేదా రెండింటిలో స్క్రిప్ట్స్, క్యాప్షన్స్ రాస్తాం. స్థానిక క్రియేటర్లతో పని చేస్తాం.'),
  ('h2', 'ధరలు'),
  ('p', 'వైజాగ్‌లోని చిన్న వ్యాపారాలకు నెలవారీ సోషల్ మీడియా ప్యాకేజీలు సాధారణంగా నెలకు సుమారు ₹20,000 నుండి ₹40,000 వరకు మొదలవుతాయి. యాడ్ బడ్జెట్, పెద్ద షూట్స్ వేరుగా ఉంటాయి.'),
  ('h2', 'తరచూ అడిగే ప్రశ్నలు'),
 ],
 faqs=[('వైజాగ్‌లో షూట్స్ కూడా చేసే డిజిటల్ మార్కెటింగ్ ఏజెన్సీ ఉందా?', 'అవును. Rock Papers Scissors సోషల్ మీడియా, యాడ్స్, వెబ్‌సైట్లతో పాటు వైజాగ్‌లో ప్రొడక్ట్ షూట్స్, రీల్స్, ఆడ్ ఫిలింస్ కూడా చేస్తుంది.'),
       ('మీ స్టూడియో సమయాలు ఏమిటి?', 'ఆదివారంతో సహా ప్రతిరోజూ ఉదయం 8 నుండి రాత్రి 8 వరకు. కాల్ చేయండి: ' + PHONE_TXT + '.')],
 cta=('వైజాగ్‌లో ఎక్కువ కస్టమర్లు కావాలా? మీ వ్యాపారం గురించి చెప్పండి, ఒక పని దినంలో బదులిస్తాం.', 'ప్రాజెక్ట్ మొదలు పెట్టండి'),
 answer='Rock Papers Scissors వైజాగ్‌లోని (సాగర్ నగర్) మార్కెటింగ్ మరియు బ్రాండింగ్ ఏజెన్సీ. బ్రాండింగ్, ఆడ్ షూట్స్, సోషల్ మీడియా, Google మరియు Meta యాడ్స్, వెబ్‌సైట్లు — అన్నీ తెలుగు మరియు ఇంగ్లీష్‌లో.',
 points=['స్టూడియో: సాగర్ నగర్, విశాఖపట్నం.', 'ప్రతిరోజూ ఉదయం 8 నుండి రాత్రి 8 వరకు.', 'తెలుగు, ఇంగ్లీష్ కంటెంట్, స్థానిక క్రియేటర్లు.', 'సోషల్ మీడియా ప్యాకేజీలు నెలకు సుమారు ₹20,000 నుండి.', 'ఒక పని దినంలో బదులు.']),
dict(file='restaurant-marketing-vizag-te.html', en='restaurant-marketing-vizag.html', city=VZG, chip='లోకల్ మార్కెటింగ్', back=('restaurant-marketing-vizag.html', 'English'),
 by='Rock Papers Scissors · వైజాగ్ · 4 Dec 2026', article=True, mins='4', te=True, service=None, link=None,
 title='వైజాగ్‌లో రెస్టారెంట్ మార్కెటింగ్: టేబుల్స్ నింపడానికి సులభమైన ప్లాన్ | Rock Papers Scissors',
 desc='వైజాగ్‌లోని రెస్టారెంట్లు, కేఫ్లు, పబ్బుల కోసం: Google Maps, రివ్యూలు, రీల్స్, స్థానిక క్రియేటర్లు, Swiggy, Zomato, WhatsApp.',
 body=[
  ('p', 'వైజాగ్‌లో చాలామంది ఎక్కడ తినాలో ఫోన్‌లోనే నిర్ణయించుకుంటారు: Google Maps సెర్చ్, స్థానిక ఫుడ్ పేజీ రీల్, లేదా Swiggy, Zomato. ఈ మూడింటిలో బాగా కనిపించే రెస్టారెంట్లే టేబుల్స్ నింపుకుంటాయి.'),
  ('h2', '1. ముందుగా Google Maps'),
  ('p', 'Google Business Profile క్లెయిమ్ చేసి, సరైన కేటగిరీ, మెనూ, సమయాలు, నిజమైన ఫోటోలు పెట్టండి. ప్రతి వారం ఒక అప్‌డేట్ పోస్ట్ చేయండి.'),
  ('h2', '2. ప్రతి సంతృప్త కస్టమర్‌ని రివ్యూ అడగండి'),
  ('p', 'బిల్ ఫోల్డర్‌పై Google రివ్యూ QR కోడ్ ఉంచండి. ప్రతి రివ్యూకి ఒక రోజులో బదులివ్వండి.'),
  ('h2', '3. వారానికి 3–4 రీల్స్'),
  ('p', 'వంట, ప్లేటింగ్, సీ వ్యూ — నిజమైన వీడియోలు పోస్ట్ చేయండి. తెలుగు లేదా తెలుగు-ఇంగ్లీష్ క్యాప్షన్స్, ఏరియా పేరు ట్యాగ్ చేయండి.'),
  ('h2', '4. స్థానిక ఫుడ్ క్రియేటర్లు'),
  ('p', 'ఒక పెద్ద పేరు కంటే వైజాగ్‌లోని 3–4 మైక్రో క్రియేటర్లు ఎక్కువ బుకింగ్స్ తెస్తారు.'),
  ('h2', '5. Swiggy, Zomato, WhatsApp'),
  ('p', 'టాప్ 10 డిష్లకు స్పష్టమైన ఫోటోలు పెట్టండి. రెగ్యులర్ కస్టమర్లకు నెలకు 2–3 WhatsApp మెసేజ్లు చాలు.'),
  ('h2', 'తరచూ అడిగే ప్రశ్నలు'),
 ],
 faqs=[('వైజాగ్‌లో కొత్త రెస్టారెంట్‌కు వేగంగా కస్టమర్లు ఎలా వస్తారు?', 'Google Business Profile సెట్ చేసి, Swiggy–Zomatoలో లిస్ట్ చేసి, మొదటి నెలలో 3–4 స్థానిక క్రియేటర్లను టేస్టింగ్‌కు పిలిచి, ప్రతి కస్టమర్‌ని రివ్యూ అడగండి.'),
       ('Instagram యాడ్స్ ఉపయోగపడతాయా?', 'అవును, లాంచ్లు, వీకెండ్స్, ఈవెంట్లకు. రెస్టారెంట్ చుట్టూ కొన్ని కిలోమీటర్లలోని వారికి మీ బెస్ట్ రీల్స్‌నే యాడ్స్‌గా వాడండి.')],
 cta=('వైజాగ్‌లో రెస్టారెంట్, కేఫ్ లేదా పబ్ ఉందా? రీల్స్, క్రియేటర్లు, యాడ్స్, Google — అన్నీ మేమే చూసుకుంటాం.', 'మా రెస్టారెంట్‌ని పెంచండి'),
 answer='వైజాగ్‌లో రెస్టారెంట్‌ని మార్కెట్ చేయడానికి: Google Maps లిస్టింగ్‌ని పూర్తిగా సెట్ చేయండి, ప్రతి వారం రివ్యూలు సేకరించండి, వారానికి 3–4 రీల్స్ పోస్ట్ చేయండి, స్థానిక క్రియేటర్లతో పని చేయండి, Swiggy–Zomato మరియు WhatsApp వాడండి.',
 points=['Google Business Profile: కేటగిరీ, మెనూ, ఫోటోలు.', 'బిల్‌పై రివ్యూ QR కోడ్.', 'వారానికి 3–4 రీల్స్.', 'స్థానిక మైక్రో క్రియేటర్లు.', 'Swiggy, Zomato, WhatsApp.']),
]

def e(s): return html.escape(s, quote=True)
def strip_tags(s): return re.sub(r'<[^>]+>', '', s)

tpl = open(TEMPLATE, encoding='utf-8').read()
tpl = re.sub(r'\n?<!--seo:(\w[\w-]*)-->.*?<!--/seo:\1-->', '', tpl, flags=re.S)
old_title = re.search(r'<title>(.*?)</title>', tpl, re.S).group(1)
old_desc = re.search(r'<meta name="description" content="(.*?)">', tpl).group(1)
content = json.load(open('tools/seo-content.json', encoding='utf-8'))

def build(p):
    s = tpl
    full = p['title'] if p.get('te') else p['title'] + ' — Rock Papers Scissors'
    s = s.replace(f'<title>{old_title}</title>', f'<title>{e(full)}</title>')
    s = s.replace(old_desc, e(p['desc']))
    s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{e(full)}">', s)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{e(p["desc"])}">', s)
    s = s.replace(SITE + TEMPLATE, SITE + p['file'])
    if p.get('article'): s = s.replace('<meta property="og:type" content="website">', '<meta property="og:type" content="article">')
    if p.get('te'):
        s = s.replace('<html lang="en">', '<html lang="te">', 1)
        alt = (f'<link rel="alternate" hreflang="te" href="{SITE}{p["file"]}">\n<link rel="alternate" hreflang="en" href="{SITE}{p["en"]}">\n'
               f'<link rel="alternate" hreflang="x-default" href="{SITE}{p["en"]}">\n')
        s = s.replace('<meta property="og:url"', alt + '<meta property="og:url"', 1)
    # schema
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in p['faqs']]}
    if p.get('article'):
        main_ld = {"@context": "https://schema.org", "@type": "Article", "headline": p['title'], "description": p['desc'], "datePublished": "2026-12-04", "dateModified": "2026-12-04",
                   "author": {"@type": "Organization", "name": "Rock Papers Scissors", "url": SITE}, "publisher": {"@id": SITE + "#org"}, "mainEntityOfPage": SITE + p['file'], "image": SITE + "og-image.jpg", "inLanguage": "en-IN"}
    else:
        main_ld = {"@context": "https://schema.org", "@type": "Service", "name": p['service'] + ' in ' + p['city']['name'], "serviceType": p['service'], "description": p['desc'],
                   "url": SITE + p['file'], "areaServed": p['city'], "provider": {"@id": SITE + "#org", "@type": ["ProfessionalService", "LocalBusiness"], "name": "Rock Papers Scissors"},
                   "inLanguage": "te" if p.get('te') else "en-IN"}
    lds = list(re.finditer(r'<script type="application/ld\+json">.*?</script>\n?', s, re.S))
    for m in lds: s = s.replace(m.group(0), '')
    s = s.replace('</head>', '<script type="application/ld+json">' + json.dumps(main_ld, ensure_ascii=False) + '</script>\n<script type="application/ld+json">' + json.dumps(faq, ensure_ascii=False) + '</script>\n</head>', 1)
    # body
    body = []
    for kind, v in p['body']:
        if kind == 'ul': body.append('<ul>' + ''.join(f'<li>{e(x)}</li>' for x in v) + '</ul>')
        elif kind == 'p': body.append(f'<p>{v}</p>')
        else: body.append(f'<{kind}>{e(v)}</{kind}>')
    for q, a in p['faqs']: body.append(f'<h3>{e(q)}</h3><p>{a}</p>')
    if p.get('te'): body.append(f'<p><a href="{p["en"]}">Read this page in English</a></p>')
    body.append(f'<div class="ins-cta"><p>{e(p["cta"][0])}</p><a class="btn btn-primary" href="contact.html"><span>{e(p["cta"][1])}</span><b class="arr" aria-hidden="true">→</b></a></div>')
    back_txt = p['back'][1] if p.get('te') else p['back'][1]
    head = (f'<header class="ins-head">\n      <a class="ins-back" href="{p["back"][0]}">← {e(back_txt)}</a>\n'
            f'      <div class="chip"><span class="pulse" aria-hidden="true"></span>{e(p["chip"])}<span class="sep" aria-hidden="true"></span><span class="dim">{"%s min read" % p["mins"] if p.get("article") else "Open daily · 8 am–8 pm"}</span></div>\n'
            f'      <h1>{e(p["title"].split(" | ")[0])}</h1>\n      <p class="ins-lede">{e(p["desc"])}</p>\n      <p class="ins-by">{e(p["by"])}</p>\n    </header>')
    i, j = s.index('<header class="ins-head">'), s.index('</article>')
    s = s[:i] + head + '\n    <div class="ins-body">' + '\n'.join(body) + '</div>\n  ' + s[j:]
    open(p['file'], 'w', encoding='utf-8').write(s)
    entry = {'answer': p['answer'], 'points': p['points']}
    if p.get('te'): entry['labels'] = {'h': 'సంక్షిప్త సమాధానం', 'start': 'ప్రాజెక్ట్ మొదలు పెట్టండి', 'call': 'కాల్ చేయండి', 'pts': '5 ముఖ్య విషయాలు'}
    content[p['file']] = entry

for p in PAGES + TELUGU: build(p)
json.dump(content, open('tools/seo-content.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)

# English pages: point to their Telugu versions
for t in TELUGU:
    v = open(t['en'], encoding='utf-8').read()
    if 'hreflang="te"' in v: continue
    v = v.replace('<meta property="og:url"', f'<link rel="alternate" hreflang="en" href="{SITE}{t["en"]}">\n<link rel="alternate" hreflang="te" href="{SITE}{t["file"]}">\n<link rel="alternate" hreflang="x-default" href="{SITE}{t["en"]}">\n<meta property="og:url"', 1)
    v = v.replace('<p class="ins-by">', f'<p class="ins-by"><a href="{t["file"]}" lang="te">\u0c24\u0c46\u0c32\u0c41\u0c17\u0c41\u0c32\u0c4b \u0c1a\u0c26\u0c35\u0c02\u0c21\u0c3f</a> \u00b7 ', 1)
    open(t['en'], 'w', encoding='utf-8').write(v)
print('built', len(PAGES) + len(TELUGU))
