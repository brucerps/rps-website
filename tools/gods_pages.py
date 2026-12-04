"""God cards (home + services page) and god mode on the service pages. Run from the repo root."""
import re, html
GODS = {  # service file -> (key, god, alt description)
 'service-brand-consultancy.html': ('athena', 'Athena', 'goddess of wisdom and strategy'),
 'service-content-creation.html': ('calliope', 'Calliope', 'muse of stories'),
 'service-tv-commercials.html': ('apollo', 'Apollo', 'god of light and the arts'),
 'service-2d-3d-animation.html': ('hephaestus', 'Hephaestus', 'maker of figures that move'),
 'service-website-design-development.html': ('daedalus', 'Daedalus', 'master builder'),
 'service-ui-ux-design.html': ('ariadne', 'Ariadne', 'keeper of the thread'),
 'service-mobile-app-development.html': ('prometheus', 'Prometheus', 'bringer of fire'),
 'service-social-media-marketing.html': ('hermes', 'Hermes', 'messenger of the gods'),
 'service-performance-marketing.html': ('artemis', 'Artemis', 'the huntress'),
 'service-influencer-marketing.html': ('aphrodite', 'Aphrodite', 'goddess of attraction'),
 'service-sales-enablement.html': ('nike', 'Nike', 'winged goddess of victory'),
}
def img(key, god, desc, cls, wide=False, lazy=True):
    src = f'assets/gods/god-{key}{"-wide" if wide else ""}.jpg'
    wh = 'width="1920" height="1080"' if wide else 'width="900" height="1200"'
    alt = '' if wide else f' alt="Statue of {god}, {desc}, floating in space"'
    return f'<img class="{cls}" src="{src}"{alt if alt else " alt=\"\""} {wh} decoding="async"{" loading=\"lazy\"" if lazy else ""}>'

# home: the whole card is the god, the service name underneath
s = open('index.html', encoding='utf-8').read()
def home_card(m):
    card = m.group(0)
    href = re.search(r'href="(service-[\w-]+\.html)"', card).group(1)
    key, god, desc = GODS[href]
    title = re.search(r'<h3>(.*?)</h3>', card, re.S).group(1)
    link = re.search(r'<a class="cap-link".*?</a>', card, re.S).group(0)
    return (f'<article class="svc god-card">{img(key, god, desc, "god-img")}'
            f'<div class="god-cap"><span class="god-name">{god}</span><h3>{title}</h3></div>{link}</article>')
s = re.sub(r'<article class="svc[^"]*">.*?</article>', home_card, s, flags=re.S)
s = s.replace('Each service is guarded by a god from Greek myth, pulled from Olympus and sent to space.',
              'Eleven services, eleven gods from Greek myth, all sent to space.')
open('index.html', 'w', encoding='utf-8').write(s)

# services page: god picture in each card, no tagline
s = open('services.html', encoding='utf-8').read()
def cap_card(m):
    card = m.group(0)
    hm = re.search(r'href="(service-[\w-]+\.html)"', card)
    if not hm or hm.group(1) not in GODS: return card
    key, god, desc = GODS[hm.group(1)]
    card = re.sub(r'<span class="cap-glyph">.*?</span>(?=<div class="cap-txt">)', f'<span class="cap-glyph god-thumb">{img(key, god, desc, "")}</span>', card, count=1, flags=re.S)
    card = re.sub(r'<p class="svc-line">.*?</p>', '', card, flags=re.S)
    card = card.replace('<div class="cap-txt"><h3>', f'<div class="cap-txt"><span class="god-name">{god}</span><h3>', 1)
    return card
s = re.sub(r'<article class="cap[^"]*">.*?</article>', cap_card, s, flags=re.S)
open('services.html', 'w', encoding='utf-8').write(s)

# service pages: god mode
for f, (key, god, desc) in GODS.items():
    s = open(f, encoding='utf-8').read()
    s = re.sub(r'(<main class="wrap" id="top" data-page="case")(?: data-god="\w+")?', rf'\1 data-god="{key}"', s, count=1)
    if 'class="god-bg"' not in s:
        s = re.sub(r'(<main class="wrap"[^>]*>)', r'\1\n  <div class="god-bg" aria-hidden="true">' + img(key, god, desc, '', wide=True, lazy=False) + '</div>', s, count=1)
    s = re.sub(r'<div class="case-mark svc-mark" id="lede">.*?</div>\s*(?=<div class="copy">)', '', s, count=1, flags=re.S)
    s = re.sub(r'<span class="dim" lang="el">[^<]*</span>', f'<span class="dim">{god}</span>', s, count=1)
    s = re.sub(r'\s*<p class="svc-quote">.*?</p>', '', s, count=1, flags=re.S)
    s = re.sub(r'<p class="svc-do-god">.*?</p>', '', s, count=1, flags=re.S)
    open(f, 'w', encoding='utf-8').write(s)
print('done')
