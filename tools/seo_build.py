"""SEO pass for rockpapersscissors.in. Run from the repo root: python3 tools/seo_build.py
Safe to run again: blocks it added before are replaced, not duplicated.

What it does on every page:
  - quick answer (answers the search intent first), a CTA straight after it, then 5 key points (TL;DR)
  - FAQ section (details/summary) + FAQPage schema, unless the page already has its own FAQ
  - LocalBusiness (ProfessionalService) schema on every page
  - fixed mobile call button + share button (js/dock.js)
  - at most 3 lists/tables per page
  - sitemap.xml with every indexable page
Content lives in tools/seo-content.json; brand pages are built from assets/work/<brand>/work.txt.
"""
import glob, html, json, re, datetime
from bs4 import BeautifulSoup

SITE = 'https://rockpapersscissors.in/'
PHONE, PHONE_TXT = '+916362012456', '+91 63620 12456'
TODAY = datetime.date.today().isoformat()
CONTENT = json.load(open('tools/seo-content.json', encoding='utf-8'))
SKIP_BLOCKS = {'404.html', 'privacy.html', 'terms.html', 'how-to-brief-a-marketing-agency.html'}
NOINDEX = {'404.html', 'how-to-brief-a-marketing-agency.html'}

ORG = {
  "@context": "https://schema.org", "@type": ["ProfessionalService", "LocalBusiness"], "@id": SITE + "#org",
  "name": "Rock Papers Scissors", "alternateName": "RPS",
  "description": "Marketing and branding agency in Bengaluru and Vizag for D2C and consumer brands: strategy, content, ad shoots, websites, social media and performance marketing.",
  "url": SITE, "logo": SITE + "icons/apple-touch-icon.png", "image": SITE + "og-image.jpg",
  "telephone": PHONE, "foundingDate": "2026-09-02", "priceRange": "₹₹", "areaServed": "IN",
  "address": {"@type": "PostalAddress", "streetAddress": "No. 58/59, 1st Cross, B Cross, Bannerghatta Road, Doresanipalya, Bilekahalli",
              "addressLocality": "Bengaluru", "addressRegion": "Karnataka", "postalCode": "560076", "addressCountry": "IN"},
  "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
    "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": "08:00", "closes": "20:00"}],
  "department": [
    {"@type": "LocalBusiness", "@id": SITE + "marketing-agency-bangalore.html#studio", "name": "Rock Papers Scissors, Bengaluru studio",
     "url": SITE + "marketing-agency-bangalore.html", "telephone": PHONE, "image": SITE + "og-image.jpg", "priceRange": "₹₹",
     "address": {"@type": "PostalAddress", "streetAddress": "No. 58/59, 1st Cross, B Cross, Bannerghatta Road, Doresanipalya, Bilekahalli",
                 "addressLocality": "Bengaluru", "addressRegion": "Karnataka", "postalCode": "560076", "addressCountry": "IN"}},
    {"@type": "LocalBusiness", "@id": SITE + "marketing-agency-vizag.html#studio", "name": "Rock Papers Scissors, Vizag studio",
     "url": SITE + "marketing-agency-vizag.html", "telephone": PHONE, "image": SITE + "og-image.jpg", "priceRange": "₹₹",
     "address": {"@type": "PostalAddress", "streetAddress": "Sagar Nagar", "addressLocality": "Visakhapatnam",
                 "addressRegion": "Andhra Pradesh", "postalCode": "530048", "addressCountry": "IN"}}],
  "hasMap": "https://share.google/56vHDwhgMeWQCSGik", "sameAs": ["https://share.google/56vHDwhgMeWQCSGik"]
}

DOCK = ('<div class="qa-dock">'
        '<button class="qa-share" type="button" aria-label="Share this page"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
        '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/></svg><span>Share</span></button>'
        f'<a class="qa-call" href="tel:{PHONE}" aria-label="Call Rock Papers Scissors, {PHONE_TXT}"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
        '<path d="M6.6 3.5h2.6l1.5 4-1.9 1.3a11 11 0 0 0 6.4 6.4l1.3-1.9 4 1.5v2.6a2 2 0 0 1-2.2 2A16.5 16.5 0 0 1 4.6 5.7a2 2 0 0 1 2-2.2z"/></svg><span>Call now</span></a>'
        '</div>')

def esc(s): return html.escape(s, quote=False)

def work_content(f, soup):
    slug = f[5:-5]
    raw = open(f'assets/work/{slug}/work.txt', encoding='utf-8').read().strip()
    name = soup.select_one('#hl1').get_text('', strip=True).rstrip('.')
    facts = {dt.get_text(strip=True): dd.get_text(strip=True) for dt, dd in zip(soup.select('.case-facts dt'), soup.select('.case-facts dd'))}
    lines = raw.split('\n'); services = ''
    while lines and re.match(r'^\w+\s*:', lines[0]):
        k, v = lines.pop(0).split(':', 1)
        if k.strip().lower() == 'services': services = v.strip()
    blocks = [b.strip() for b in '\n'.join(lines).split('\n\n') if b.strip()]
    paras = [b.replace('\n', ' ') for b in blocks if not b.lstrip().startswith('-')]
    bullets = [re.sub(r'^-\s*', '', r).strip() for b in blocks if b.lstrip().startswith('-') for r in b.split('\n')]
    first = lambda p: re.split(r'(?<=[.!?])\s+', p)[0]
    ind, country = facts.get('Industry', ''), facts.get('Country', '')
    answer = f"Rock Papers Scissors worked with {name}, a {ind.lower()} brand from {country}, on {services.lower() or facts.get('Services', '').lower()}. {first(paras[1]) if len(paras) > 1 else ''}".strip()
    points = [f"Brand: {name} ({ind}, {country})."] + [b.rstrip('.') + '.' for b in bullets][:4]
    faqs = [[f"What did Rock Papers Scissors do for {name}?", ' '.join(re.split(r'(?<=[.!?])\s+', paras[1])[:2]) if len(paras) > 1 else paras[0]],
            [f"Which services were part of the {name} project?", services + '.'],
            ["Can Rock Papers Scissors do similar work for my brand in India?", f"Yes. We do {facts.get('Services', 'this kind of work').lower()} for brands across India from our Bengaluru and Vizag studios. Call {PHONE_TXT} or send a brief and we reply within one working day."]]
    return {'answer': answer, 'points': points, 'faqs': faqs}

def count_lists(main):
    return [x for x in main.find_all(['ul', 'ol', 'table']) if not x.find_parent(['nav', 'header', 'footer'])
            and not x.find_parent(class_=re.compile(r'^qa-')) and not x.find_parent(['ul', 'ol', 'table'])]

def mark(name, inner): return f'<!--seo:{name}-->{inner}<!--/seo:{name}-->'

def section_end(src, start):
    """index just after the </section> that closes the <section> opening at start"""
    depth, i = 0, start
    for m in re.finditer(r'<(/?)section\b[^>]*>', src[start:]):
        depth += -1 if m.group(1) else 1
        if depth == 0: return start + m.end()
    return -1

def cap_lists(src, lists, adding):
    """keep lists and tables to 3 per page: turn the shortest plain article lists into a sentence"""
    extra = len(lists) + adding - 3
    if extra > 0:
        small = sorted([x for x in lists if x.name == 'ul' and not x.get('class') and len(x.find_all('li')) <= 6], key=lambda x: len(x.find_all('li')))[:extra]
        for l in small:
            items = re.findall(r'<li[^>]*>(.*?)</li>', str(l), flags=re.S)
            for m in re.finditer(r'<ul>\s*' + r'\s*'.join(re.escape('<li>' + it + '</li>') for it in items) + r'\s*</ul>', src):
                src = src.replace(m.group(0), '<p>' + ' '.join(it.strip().rstrip('.') + '.' for it in items) + '</p>', 1); break
    return src

def build_page(f):
    src = open(f, encoding='utf-8').read()
    src = re.sub(r'\n?<!--seo:(\w[\w-]*)-->.*?<!--/seo:\1-->', '', src, flags=re.S)   # earlier runs
    soup = BeautifulSoup(src, 'html.parser')
    main = soup.find('main')
    ld_text = ' '.join(x.get_text() for x in soup.head.find_all('script', type='application/ld+json'))
    head_add, body_add = [], []

    if f not in SKIP_BLOCKS and main is not None:
        c = work_content(f, soup) if f.startswith('work-') else CONTENT.get(f)
        if c:
            lists = count_lists(main)
            as_list = len(lists) <= 2
            src = cap_lists(src, lists, 1 if as_list else 0)
            pts = ''.join(f'<li>{esc(p)}</li>' for p in c['points'])
            pts_html = f'<ul class="qa-points">{pts}</ul>' if as_list else f'<p class="qa-tldr"><b>TL;DR:</b> {esc(" ".join(c["points"]))}</p>'
            brief = mark('brief',
                f'<section class="block qa-brief" aria-labelledby="qa-h">'
                f'<h2 id="qa-h" class="qa-h">The short answer</h2>'
                f'<p class="qa-answer">{esc(c["answer"])}</p>'
                f'<div class="qa-cta"><a class="btn btn-primary" href="contact.html"><span>Start a project</span><b class="arr" aria-hidden="true">\u2192</b></a>'
                f'<a class="btn btn-ghost" href="tel:{PHONE}"><span>Call {PHONE_TXT}</span></a></div>'
                f'<h3 class="qa-sub">5 key points</h3>{pts_html}</section>')
            mi = src.index('<main')
            if '<header class="ins-head">' in src[mi:]:      # article layout: straight after the article's header
                cut = src.index('</header>', src.index('<header class="ins-head">', mi)) + len('</header>')
            else:                                             # page layout: straight after the hero section
                cut = section_end(src, src.index('<section', mi))
            src = src[:cut] + '\n  ' + brief + src[cut:]
            if c.get('faqs') and 'FAQPage' not in ld_text:
                items = ''.join(f'<details class="qa-faq"><summary><h3>{esc(q)}</h3></summary><p>{esc(a)}</p></details>' for q, a in c['faqs'])
                faq = mark('faq', f'<section class="block qa-faqs" aria-labelledby="qa-faq-h"><h2 id="qa-faq-h" class="qa-h">Frequently asked questions</h2>{items}</section>')
                mi = src.index('<main')
                if '<article class="ins-art">' in src[mi:]: at = src.index('</article>', mi)
                else:
                    ci = src.find('<section class="cta"', mi)
                    at = ci if ci > 0 else src.index('</main>')
                src = src[:at] + faq + '\n  ' + src[at:]
                schema = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c['faqs']]}
                head_add.append(mark('faq-schema', '<script type="application/ld+json">' + json.dumps(schema, ensure_ascii=False) + '</script>'))

    if f in ('privacy.html', 'terms.html') and main is not None:
        src = cap_lists(src, count_lists(main), 0)

    if not f.startswith('ornessa'):
        # LocalBusiness schema on every page; the home page's older block is replaced
        for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>\n?', src, flags=re.S):
            try: d = json.loads(m.group(1))
            except Exception: continue
            if d.get('@id') == SITE + '#org': src = src.replace(m.group(0), ''); break
        head_add.append(mark('org-schema', '<script type="application/ld+json">' + json.dumps(ORG, ensure_ascii=False) + '</script>'))
        if f in NOINDEX and 'name="robots"' not in src: head_add.append(mark('robots', '<meta name="robots" content="noindex, follow">'))
        body_add.append(mark('dock', DOCK + '<script src="js/dock.js" defer></script>'))

    if head_add: src = src.replace('</head>', '\n'.join(head_add) + '\n</head>', 1)
    if body_add: src = src.replace('</body>', '\n'.join(body_add) + '\n</body>', 1)
    open(f, 'w', encoding='utf-8').write(src)

pages = sorted(glob.glob('*.html'))
for f in pages: build_page(f)

# sitemap: every indexable page
prio = lambda f: '1.0' if f == 'index.html' else ('0.9' if f.startswith(('service', 'marketing-agency')) or f in ('services.html', 'contact.html') else ('0.5' if f in ('privacy.html', 'terms.html') else '0.7'))
urls = [f for f in pages if f not in NOINDEX]
xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for f in urls:
    loc = SITE if f == 'index.html' else SITE + f
    xml.append(f'  <url><loc>{loc}</loc><lastmod>{TODAY}</lastmod><priority>{prio(f)}</priority></url>')
xml.append('</urlset>')
open('sitemap.xml', 'w').write('\n'.join(xml) + '\n')
print('pages', len(pages), 'sitemap urls', len(urls))
