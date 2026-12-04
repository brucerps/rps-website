"""Swap the South Indian service artifacts for Greek gods across the home page, services page and the 11 service pages.
Each god is a line emblem inside a Greek-coin ring. Run from the repo root."""
import re, glob, html

COIN = ('<circle cx="32" cy="32" r="38" class="coin-rim"/><circle cx="32" cy="32" r="34.5" class="coin-dots"/>')
EMB = {
 'athena': '<path d="M20 52V30a14 14 0 0 1 28 0v22"/><path d="M20 36h9v16M48 36h-9v16"/><path d="M34 30v22" class="f"/><path d="M16 20C24 4 44 4 52 20" class="r"/><path d="M21 17c6-8 20-8 26 0" class="f"/><circle cx="34" cy="23" r="2.2" class="rf"/>',
 'calliope': '<path d="M12 16h30v34H16a4 4 0 0 1-4-4z"/><path d="M42 16a4 4 0 0 1 4 4v4h-4" class="f"/><path d="M18 26h17M18 32h17M18 38h11" class="f"/><path d="M30 54C38 38 46 24 56 10c-1 14-9 28-22 40" class="r"/><path d="M30 54l-2 4" class="r"/>',
 'apollo': '<path d="M18 14h28"/><path d="M20 14c-6 10-4 22 6 30M44 14c6 10 4 22-6 30"/><path d="M24 44h16v8H24z"/><path d="M28 18v26M32 18v26M36 18v26" class="f"/><circle cx="32" cy="7" r="3" class="rf"/><path d="M32 0v-2M25 3l-2-2M39 3l2-2" class="r"/>',
 'hephaestus': '<path d="M10 36h36c0 6-6 8-12 8v6h6v6H18v-6h6v-6c-6 0-14-2-14-8z"/><path d="M34 12l8-8 8 8-8 8z" class="r"/><path d="M46 16l12 12"/><path d="M28 30l-3-5M34 28l1-6M22 32l-5-3" class="f"/>',
 'daedalus': '<path d="M10 18V10h44v44H10V26"/><path d="M18 18h28v28H18V26"/><path d="M26 26h12v12H26v-6"/><path d="M10 18h8M46 30h8M26 46v8" class="f"/><circle cx="32" cy="32" r="2.4" class="rf"/>',
 'ariadne': '<circle cx="22" cy="40" r="11"/><path d="M13 35c6 3 13 3 18 0M12 43c7 3 14 2 19-2M18 30c3 6 3 14 0 21" class="f"/><path d="M32 36c10-4 6-14 16-16 8-2 8 8 2 10-6 2-4-18 8-22" class="r"/>',
 'prometheus': '<path d="M28 32h8l-2 24h-4z"/><path d="M23 27h18l-4 6H27z"/><path d="M32 25c-9-6-5-13-3-20 2 6 8 6 6-2 9 8 7 19-3 22z" class="r"/><path d="M32 22c-3-3-1-6 0-9 2 3 4 5 0 9z" class="rf"/>',
 'hermes': '<path d="M32 10v48"/><path d="M32 15c-8-6-18-4-24 0 8 2 14 4 24 4M32 15c8-6 18-4 24 0-8 2-14 4-24 4" class="f"/><path d="M32 23c8 4 8 8 0 12s-8 8 0 12 6 7 2 9" class="r"/><path d="M32 23c-8 4-8 8 0 12s8 8 0 12-6 7-2 9" class="r"/><circle cx="32" cy="8" r="2.6" class="rf"/>',
 'artemis': '<path d="M20 8c20 10 20 38 0 48"/><path d="M20 8v48" class="f"/><path d="M10 32h46" class="r"/><path d="M50 27l7 5-7 5" class="r"/><path d="M12 32l-4-4M12 32l-4 4M16 32l-4-4M16 32l-4 4" class="f"/><path d="M48 9a5 5 0 1 0 5 7 4 4 0 0 1-5-7z" class="f"/>',
 'aphrodite': '<path d="M10 40c0-18 10-28 22-28s22 10 22 28z"/><path d="M32 12v28M32 40L20 15M32 40l12-25M32 40L13 26M32 40l19-14" class="f"/><path d="M26 40l2 8h8l2-8"/><circle cx="32" cy="54" r="2.6" class="rf"/>',
 'nike': '<path d="M22 54C10 44 10 24 20 12M42 54c12-10 12-30 2-42"/><path d="M14 44c-4-1-6-4-6-7 4 0 6 3 6 7zM12 34c-4-2-5-5-4-8 4 1 5 4 4 8zM14 24c-3-3-3-6-1-9 3 2 3 6 1 9zM50 44c4-1 6-4 6-7-4 0-6 3-6 7zM52 34c4-2 5-5 4-8-4 1-5 4-4 8zM50 24c3-3 3-6 1-9-3 2-3 6-1 9z" class="f"/><path d="M28 54l4-4 4 4M32 50v8" class="r"/><path d="M32 22l2 5h5l-4 3 2 5-5-3-5 3 2-5-4-3h5z" class="r"/>',
}

# service file -> (key, name, greek, epithet, line)
GODS = {
 'service-brand-consultancy.html': ('athena', 'Athena', 'ΑΘΗΝΑ', 'Goddess of wisdom and strategy', 'Athena. Every brand needs a plan before the battle.'),
 'service-content-creation.html': ('calliope', 'Calliope', 'ΚΑΛΛΙΟΠΗ', 'Muse of stories', 'Calliope, the muse of epic stories. Words worth remembering.'),
 'service-tv-commercials.html': ('apollo', 'Apollo', 'ΑΠΟΛΛΩΝ', 'God of light and the arts', 'Apollo, god of light. Every great film starts with light.'),
 'service-2d-3d-animation.html': ('hephaestus', 'Hephaestus', 'ΗΦΑΙΣΤΟΣ', 'Maker of figures that move', 'Hephaestus forged figures that moved on their own. So do we.'),
 'service-website-design-development.html': ('daedalus', 'Daedalus', 'ΔΑΙΔΑΛΟΣ', 'Master architect of Crete', 'Daedalus, the great builder. Built clever, built to last.'),
 'service-ui-ux-design.html': ('ariadne', 'Ariadne', 'ΑΡΙΑΔΝΗ', 'Keeper of the thread', 'Ariadne’s thread. A clear way through the labyrinth, every time.'),
 'service-mobile-app-development.html': ('prometheus', 'Prometheus', 'ΠΡΟΜΗΘΕΥΣ', 'Bringer of fire', 'Prometheus put fire in human hands. We put your brand there.'),
 'service-social-media-marketing.html': ('hermes', 'Hermes', 'ΕΡΜΗΣ', 'Messenger of the gods', 'Hermes, the messenger. The fastest word wins the crowd.'),
 'service-performance-marketing.html': ('artemis', 'Artemis', 'ΑΡΤΕΜΙΣ', 'The huntress who never misses', 'Artemis, the huntress. One arrow, one target.'),
 'service-influencer-marketing.html': ('aphrodite', 'Aphrodite', 'ΑΦΡΟΔΙΤΗ', 'Goddess of attraction', 'Aphrodite. Influence is the art of being loved.'),
 'service-sales-enablement.html': ('nike', 'Nike', 'ΝΙΚΗ', 'Winged goddess of victory', 'Nike, winged victory. Built to close the deal.'),
}

def svg(key):
    return (f'<svg viewBox="-8 -8 80 80" class="god" aria-hidden="true" focusable="false">{COIN}{EMB[key]}</svg>')

def swap_svg(block):
    """replace the first <svg>..</svg> in a block"""
    return block

def by_link(s, href, fn):
    """apply fn to the <article>/<li> card that contains href"""
    return s

# ---------------------------------------------------------------------------- index.html
s = open('index.html', encoding='utf-8').read()
s = s.replace('<div class="eyebrow">What we do <span>· 11 services · 3 moves</span></div>',
              '<div class="eyebrow">What we do <span>· 11 services · 11 gods</span></div>')
s = s.replace('Each service carries its own artifact, pulled from South India and sent to space.',
              'Each service is guarded by a god from Greek myth, pulled from Olympus and sent to space.')
s = re.sub(r'<img class="char char-statue"[^>]*>',
           '<img class="char char-temple" src="assets/char-temple.svg" alt="A Greek temple floating in space, Rock Papers Scissors illustration" width="420" height="380" loading="lazy">', s)
def home_card(m):
    card = m.group(0)
    href = re.search(r'href="(service-[\w-]+\.html)"', card).group(1)
    key, name, gk, epi, line = GODS[href]
    card = re.sub(r'\s*<div class="svc-top">.*?</div>', '', card, count=1, flags=re.S)
    card = card.replace('class="svc-orb"', 'class="svc-orb coin"')
    card = re.sub(r'(<span class="svc-art">)<svg.*?</svg>', lambda x: x.group(1) + svg(key), card, count=1, flags=re.S)
    card = re.sub(r'<span class="svc-art-name">.*?</span>', f'<span class="svc-art-name"><b lang="el">{gk}</b> {name} · {epi}</span>', card, count=1, flags=re.S)
    card = re.sub(r'<p class="svc-line">.*?</p>', f'<p class="svc-line">{html.escape(line, quote=False)}</p>', card, count=1, flags=re.S)
    return card
s = re.sub(r'<article class="svc">.*?</article>', home_card, s, flags=re.S)
open('index.html', 'w', encoding='utf-8').write(s)

# ---------------------------------------------------------------------------- services.html
s = open('services.html', encoding='utf-8').read()
s = s.replace('ELEVEN ARTIFACTS · THREE MOVES', 'ELEVEN GODS · THREE MOVES')
def cap_card(m):
    card = m.group(0)
    hm = re.search(r'href="(service-[\w-]+\.html)"', card)
    if not hm or hm.group(1) not in GODS: return card
    key, name, gk, epi, line = GODS[hm.group(1)]
    card = re.sub(r'(<span class="cap-glyph">)<svg.*?</svg>', lambda x: x.group(1) + svg(key), card, count=1, flags=re.S)
    card = re.sub(r'<span class="cap-no">.*?</span>', '', card)
    card = re.sub(r'<p class="svc-line">.*?</p>', f'<p class="svc-line"><b class="art">{name}</b> · {html.escape(line.split(". ", 1)[-1] if ". " in line else line, quote=False)}</p>', card, count=1, flags=re.S)
    return card
s = re.sub(r'<article class="cap[^"]*">.*?</article>', cap_card, s, flags=re.S)
s = re.sub(r'<span class="idx">\d+ <i>/ \d+</i></span>', '', s)
open('services.html', 'w', encoding='utf-8').write(s)

# ---------------------------------------------------------------------------- service pages
for f, (key, name, gk, epi, line) in GODS.items():
    s = open(f, encoding='utf-8').read()
    s = re.sub(r'(data-hud2="[^"·]*· )[^"]*"', lambda x: x.group(1) + name.upper() + '"', s)
    s = re.sub(r'(<div class="case-mark svc-mark" id="lede"><span class="cap-glyph">)<svg.*?</svg>', lambda x: x.group(1) + svg(key), s, count=1, flags=re.S)
    s = re.sub(r'<span class="dim">\d+ / 11 · [^<]*</span>', f'<span class="dim" lang="el">{gk}</span>', s, count=1)
    s = re.sub(r'<p class="svc-quote">.*?</p>', f'<p class="svc-quote">{html.escape(line, quote=False)}</p>', s, count=1, flags=re.S)
    s = re.sub(r'<span class="n">\d+ <i>/ \d+</i></span>', '', s)
    s = s.replace('<div class="eyebrow">What we do <span>· step by step</span></div>',
                  f'<div class="svc-do-head"><div class="eyebrow">What we do</div><p class="svc-do-god"><b lang="el">{gk}</b> {name}, {epi[0].lower() + epi[1:]}</p></div>')
    open(f, 'w', encoding='utf-8').write(s)
print('done')
