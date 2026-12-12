# Builds every page of the Master Sai site from tools/content.py.  Run: python3 tools/build.py
# Design system: the taste kit in /kit (system.css, motion, layout, moments), page CSS in assets/page.css.
# deal: hero split, nav-mega, close-type, footer-columns, buttons arrow, rhythm dark-band (prayers),
#       palette: the client's ivory and deep red, type instrument-serif, moments photo-chapters + word-highlight
import html, json, os, sys, datetime
from urllib.parse import quote
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from content import *

e = html.escape
V = '14'               # bump to refresh cached css/js
CANONICAL = True
SIZES = {f: Image.open(os.path.join(ROOT, 'assets/img', f)).size for f in os.listdir(os.path.join(ROOT, 'assets/img'))}

def img(f, alt, cls='', lazy=True, pos=None, extra=''):
    w, h = SIZES[f]
    st = f' style="object-position:{pos}"' if pos else ''
    c = f' class="{cls}"' if cls else ''
    load = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    return f'<img src="assets/img/{f}" alt="{e(alt)}" width="{w}" height="{h}"{load} decoding="async"{st}{c}{extra}>'

def wa(msg): return WA + quote(msg)
HELLO = f'Hello {NAME}, I would like to book a reading.'
MAIN = 'Book a reading'
ARROW = '<svg class="m-arrow" viewBox="0 0 12 12" aria-hidden="true"><path class="m-arrow__stem" d="M1 6h8"/><path class="m-arrow__head" d="M4.5 2.5 8 6l-3.5 3.5"/></svg>'
CHEV = '<svg class="chev" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 4.5l3 3 3-3" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
MARK = '<svg class="logo-mark" viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="15.5" fill="#9e1b20"/><path fill="#d9b25a" d="M18.44 8.34Q18.44 9 18.05 9.4Q17.66 9.8 16.98 9.8Q16.3 9.8 15.72 9.22Q15.14 8.65 15.14 7.96Q15.14 7.28 15.53 6.89Q15.91 6.5 16.59 6.5Q17.27 6.5 17.86 7.09Q18.44 7.68 18.44 8.34ZM17.78 13.23Q15.87 13.23 14.39 12.27Q12.92 11.31 12.92 10.3Q12.92 9.7 13.49 9.39Q14.75 11.1 16.84 11.1Q17.81 11.1 18.66 10.64Q19.52 10.17 19.95 9.24Q20.49 9.29 20.94 9.73Q21.39 10.17 21.39 10.79Q21.39 11.93 20.22 12.58Q19.04 13.23 17.78 13.23ZM20.45 14.44Q22.16 14.44 23.55 16.21Q24.94 17.97 24.94 19.95Q24.94 21.93 23.88 23.24Q22.82 24.55 21.27 24.55Q20.43 24.55 19.87 24.05Q19.31 23.54 19.31 22.57Q20.84 22.57 21.74 21.3Q22.63 20.03 22.63 18.38Q22.63 17.74 22.35 17.24Q22.08 16.73 21.46 16.73Q20.84 16.73 20.4 17.48Q19.97 18.22 19.69 19.09Q19.41 19.97 18.71 20.71Q18.01 21.46 16.96 21.46Q16.48 21.46 16.09 21.29Q16.3 21.97 16.3 22.55Q16.3 23.81 15.42 24.65Q14.55 25.5 13.15 25.5Q11.76 25.5 10.61 24.92Q9.45 24.34 8.71 23.55Q7.96 22.76 7.51 21.97Q7.06 21.19 7.06 20.73Q7.06 19.99 7.92 19.72Q8.62 21.13 9.73 22.11Q10.83 23.09 12.21 23.09Q13.02 23.09 13.58 22.64Q14.13 22.2 14.13 21.39Q14.13 20.94 13.92 20.59Q13.7 20.24 13.51 20.16Q12.87 20.4 12.03 20.4Q11.18 20.4 10.46 19.97Q9.74 19.54 9.74 18.82Q9.74 18.09 10.19 17.75Q10.65 17.41 11.35 17.41Q12.05 17.41 12.65 17.68Q13.78 16.96 13.78 16.09Q13.78 15.6 13.4 15.35Q13.02 15.1 12.38 15.1Q11.74 15.1 10.96 15.38Q10.17 15.66 9.66 16.09Q8.81 15.54 8.81 14.67Q8.81 13.8 9.6 13.35Q10.4 12.9 11.41 12.9Q13.18 12.9 14.46 14.13Q15.74 15.37 15.74 17.12Q15.74 18.42 14.88 19.29Q15.27 19.52 15.76 19.52Q16.26 19.52 16.67 18.99Q17.08 18.47 17.36 17.72Q17.64 16.98 17.97 16.24Q18.3 15.49 18.93 14.97Q19.56 14.44 20.45 14.44Z"/></svg>'

I_WA = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path ' + open(os.path.join(ROOT, 'tools/wa-path.txt')).read().strip() + '/></svg>'

def main_btn(href, label=MAIN, cls='btn btn--primary', arrow=True):
    return f'<a class="{cls}" href="{e(href)}">{label}{ARROW if arrow else ""}</a>'

# one line each for the eight most-asked services (the homepage tiles)
TILE = {
 'black-magic-removal': 'Removal prayers and protection for you and your home.',
 'evil-eye-removal': 'Cleansing when envy and bad wishes weigh on you.',
 'bad-luck-removal': 'For a run of bad luck that will not end.',
 'love-problem-solution': 'Guidance when love feels stuck or one-sided.',
 'get-your-ex-love-back': 'Whether to reach out, and how, without begging.',
 'husband-wife-problems': 'For couples who fight more than they talk.',
 'psychic-reading': 'Clear answers about love, work and family.',
 'spiritual-healing': 'Rest and balance when you feel drained.',
}
GROUP_IMG = {'protect': ('shiva-dark.jpg', 'Shiva with many arms in a beam of light, drawn in black and white', '50% 22%'),
             'love': ('rings-apart.jpg', 'Two wedding rings on a table, a couple turned away behind them', '50% 60%'),
             'read': ('palm-chart.jpg', 'An old palmistry chart of a hand with its lines and mounts named', '50% 40%'),
             'life': ('business-loss.jpg', 'A man in a suit holding his head under a falling red chart', '50% 55%')}

# ---------- shell ----------
def head(title, desc, path, og='share.jpg', ld=(), moments=(), noindex=False):
    lds = '\n'.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    og_url = f'{SITE}/assets/share.jpg'  # every page shares the Om logo card
    canon = f'<link rel="canonical" href="{SITE}{path}">' if CANONICAL else f'<!-- <link rel="canonical" href="{SITE}{path}"> -->'
    mo = ''
    if moments:
        mo = ("<script>document.documentElement.classList.add('mo-js');setTimeout(()=>document.documentElement.classList.add('mo-safe'),2500)</script>\n"
              '<link rel="modulepreload" href="kit/moments/moments.js"><link rel="modulepreload" href="kit/moments/lib.js">'
              + ''.join(f'<link rel="modulepreload" href="kit/moments/{m}/moment.js">' for m in moments))
    return f'''<!doctype html>
<html lang="en" data-type="service" data-radius="soft" data-buttons="arrow" data-motion>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{'<meta name="robots" content="noindex">' if noindex else ''}
{canon}
<meta property="og:type" content="website"><meta property="og:site_name" content="Psychic {NAME}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{og_url}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="theme-color" content="#6e0a16">
<meta name="site-kind" content="other">
<meta name="page-type" content="service">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500..800;1,500..800&family=Instrument+Sans:wdth,wght@75..100,400..600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="kit/system.css?v={V}">
<link rel="stylesheet" href="kit/ui/cards.css?v={V}">
<link rel="stylesheet" href="kit/motion/motion.css?v={V}">
<link rel="stylesheet" href="kit/layout/layout.css?v={V}">
<style>
:root {{
  --p-bg: #4a0711; --p-surface: #5f0b18; --p-ink: #fff1e2; --p-muted: #f2c4ad;
  --p-accent: #ffc94a; --p-accent-ink: #3a0508; --p-action: #ffc94a; --p-action-ink: #3a0508;
  --p-inv-bg: #f4a118; --p-inv-surface: #f8b739; --p-inv-ink: #3a0508; --p-inv-muted: #6e1b0c;
  --p-inv-accent: #8a0f1f; --p-inv-accent-ink: #fff1e2; --p-inv-action: #8a0f1f; --p-inv-action-ink: #fff1e2;
  --font-display: "Playfair Display", Georgia, serif;
  --font-text: "Instrument Sans", system-ui, sans-serif;
  --display-weight: 600;
  --display-tracking: -0.015em;
  --display-tracking-xl: -0.02em;
  --ly-scale: 1.12;
}}
</style>
<link rel="stylesheet" href="assets/page.css?v={V}">
<script>document.documentElement.classList.add('m-enter');setTimeout(()=>document.documentElement.classList.add('m-enter-done'),700)</script>
{mo}
{lds}
</head>
<body>
<!-- type: service. deal: hero split, nav-mega, close-type, footer-columns, rhythm dark-band, buttons arrow,
     mark: the client's lotus. moments: word-highlight (#about) on the home page. -->
{nav()}
<main id="top">'''

def nav():
    cols = ''.join(f'<div class="menu-col span-3"><p class="t-label">{e(g)}</p>'
                   + ''.join(f'<a href="{s["slug"]}.html">{e(s["name"])}</a>' for s in S if s['group'] == k) + '</div>'
                   for k, g in GROUPS)
    slug = {x['place']: x['slug'] for x in L + STATES}
    link = lambda n: f'<a href="{slug[n]}.html">{e(n)}</a>'
    usa = [n for n in STATE_ORDER if n != 'New Jersey']
    locs = (f'<div class="menu-col span-3"><p class="t-label">United States: New York area</p>{"".join(link(x["place"]) for x in L)}</div>'
            f'<div class="menu-col span-3"><p class="t-label">United States: states</p>{"".join(link(n) for n in usa[:7])}</div>'
            f'<div class="menu-col span-3"><p class="t-label">United States: more states</p>{"".join(link(n) for n in usa[7:13])}<a href="areas.html#states">All 50 states</a></div>'
            f'<div class="menu-col span-3"><p class="t-label">Countries</p>{"".join(f"<a href=\"{COUNTRY_SLUG[c]}.html\">{e(c)}</a>" for c in COUNTRIES[:7])}<a href="areas.html#countries">All countries</a></div>')
    # phone: one tap opens a list of groups (or countries), a second tap opens its services (or states)
    acc = lambda title, body: f'<details class="mp"><summary>{e(title)}{CHEV}</summary><div class="mp__list">{body}</div></details>'
    svc_p = ''.join(acc(g, ''.join(f'<a href="{s["slug"]}.html">{e(s["name"])}</a>' for s in S if s['group'] == k)) for k, g in GROUPS)
    cp = {x['place']: x for x in COUNTRY_PAGES}
    def country(c):
        x = cp[c]
        if c == 'United States':
            return acc(c, '<p class="mp__h">New York area</p>' + ''.join(link(y['place']) for y in L)
                       + '<p class="mp__h">States</p>' + ''.join(link(n) for n in STATE_ORDER)
                       + f'<a class="mp__all" href="{x["slug"]}.html">All of the United States</a>')
        if not x.get('subs'): return f'<a class="mp__solo" href="{x["slug"]}.html">{e(c)}</a>'
        return acc(c, ''.join(f'<a href="{sl}.html">{e(n)}</a>' for n, sl in x['subs'][1]) + f'<a class="mp__all" href="{x["slug"]}.html">All of {e(x["short"])}</a>')
    loc_p = ''.join(country(c) for c in COUNTRIES)
    return f'''<header class="nav">
  <div class="wrap nav__bar">
    <a class="skip-link" href="#top">Skip to content</a>
    <a class="nav__logo" href="index.html">{MARK}{NAME}</a>
    <nav class="nav__links" aria-label="Main">
      <div class="nav__item nav__item--m"><a class="nav__link" href="index.html">Home</a></div>
      <div class="nav__item"><a class="nav__link" href="index.html#about">About</a></div>
      <div class="nav__item">
        <a class="nav__link" href="index.html#services">Services {CHEV}</a>
        <div class="nav__menu"><div class="wrap grid menu-desk">{cols}</div><div class="menu-phone">{svc_p}</div></div>
      </div>
      <div class="nav__item"><a class="nav__link" href="prayers.html">Prayers</a></div>
      <div class="nav__item nav__item--m"><a class="nav__link" href="#contact">Booking</a></div>
      <div class="nav__item">
        <a class="nav__link" href="areas.html">Locations {CHEV}</a>
        <div class="nav__menu"><div class="wrap grid menu-desk">{locs}</div><div class="menu-phone">{loc_p}</div></div>
      </div>
    </nav>
    <div class="nav__actions">
      <a class="nav__link nav__tel" href="tel:{TEL}">{PHONE}</a>
      {main_btn(wa(HELLO), arrow=False)}
    </div>
    <button class="nav__toggle" type="button" aria-expanded="false" aria-label="Menu">
      <svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M2 5h14M2 13h14" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>
    </button>
  </div>
</header>'''

def closing(h2=f'Book a reading with {NAME}', line=None, msg=HELLO):
    line = line or f'Message him on WhatsApp or call {PHONE}. He replies to arrange a time that suits you.'
    pop = ''.join(f'<li><a href="{s["slug"]}.html">{e(s["short"])}</a></li>' for s in POPULAR[:5])
    return f'''</main>
<footer class="footer closing" id="contact" aria-labelledby="close-h">
  <div class="wrap">
    <div class="closing__cta close--type">
      <div class="section-head">
        <h2 id="close-h">{h2}</h2>
        <p class="t-lead">{e(line)}</p>
      </div>
      {main_btn(wa(msg), cls='btn btn--primary btn--xl btn--wide')}
    </div>
    <div class="closing__links">
      <div class="grid">
        <div class="span-4 stack-4">
          <a class="nav__logo" href="index.html">{MARK}{NAME}</a>
          <p class="footer__lede">Psychic, astrologer and spiritual healer in Brooklyn, New York.</p>
        </div>
        <div class="span-3 start-6 footer__col"><h3>Most asked</h3><ul>{pop}</ul></div>
        <div class="span-2 footer__col"><h3>Explore</h3><ul><li><a href="index.html#services">All services</a></li><li><a href="prayers.html">Prayers</a></li><li><a href="areas.html">Locations</a></li><li><a href="index.html#about">About</a></li><li><a href="index.html#faq">Questions</a></li></ul></div>
        <div class="span-2 start-11 footer__col"><h3>Contact</h3><ul><li><a href="tel:{TEL}">Call</a></li><li><a href="{e(wa(HELLO))}">WhatsApp</a></li><li><a href="mailto:{EMAIL}">Email</a></li><li><span>{AREA}</span></li></ul></div>
      </div>
      <div class="footer__legal">
        <span>&copy; <span data-year>2026</span> {NAME}. For spiritual guidance only: results vary and nothing is guaranteed. Not a substitute for medical, legal or financial advice. In a crisis in the USA, call or text 988.</span>
      </div>
    </div>
  </div>
</footer>
<nav class="actionbar" aria-label="Quick actions">
  <a class="btn btn--primary" href="{e(wa(msg))}">{MAIN}</a>
  <a class="btn btn--secondary" href="tel:{TEL}">Call</a>
</nav>
<a class="wa-fab" href="{e(wa(msg))}" aria-label="Message {NAME} on WhatsApp">{I_WA}</a>
<script type="module" src="kit/system.js?v={V}"></script>
<script type="module" src="assets/nav.js?v={V}"></script>
<script type="module" src="kit/motion/motion.js?v={V}"></script>
<script type="module" src="kit/layout/layout.js?v={V}"></script>
<script>document.querySelectorAll('[data-year]').forEach(n=>n.textContent=new Date().getFullYear())</script>
</body>
</html>
'''

def hero(h1, lead, picture, notice, msg=HELLO, second=None, float_card=True):
    second = second or f'<a class="btn btn--secondary" href="tel:{TEL}">Call {PHONE}</a>'
    fc = (f'<div class="ly-float"><div class="ly-float__row"><span class="ly-live">On WhatsApp</span><span>Worldwide</span></div>'
          f'<div class="ly-float__title">Readings by video call, phone or in person</div></div>') if float_card else ''
    return f'''
<section class="hero hero--split hero--sun" data-enter aria-labelledby="hero-h">
  <div class="wrap"><div class="hero-text grid hero__grid">
    <div class="hero__text span-5">
      <span class="hero__orn" aria-hidden="true"></span><p class="hero__kicker"><span class="dot" aria-hidden="true"></span>{e(notice)}</p>
      <h1 id="hero-h">{h1}</h1>
      <p class="hero__lead">{lead}</p>
      <div class="btn-row">{main_btn(wa(msg))}{second}</div>
      <ul class="hero__facts"><li>Brooklyn and online</li><li>Clients worldwide</li><li>Private and confidential</li></ul>
    </div>
    <div class="hero__media span-6 start-7">{picture}{fc}</div>
  </div></div>
</section>'''

def faq_ld(qs): return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qs]}
def faq_cols(qs):
    half = (len(qs) + 1) // 2
    col = lambda part: '<div class="faq">' + ''.join(f'<div class="faq__item"><h3>{e(q)}</h3><p>{e(a)}</p></div>' for q, a in part) + '</div>'
    return f'<div class="grid grid--top"><div class="span-6">{col(qs[:half])}</div><div class="span-6 start-7">{col(qs[half:])}</div></div>'

def tile(s, line=None):
    line = line if line is not None else TILE.get(s['slug'], '')
    return (f'<a class="tile tile--portrait span-3" href="{s["slug"]}.html">'
            f'<div class="tile__media">{img(s["img"], "", pos=s.get("img_pos"))}</div>'
            f'<div class="tile__head"><h3>{e(s["short"])}</h3></div>' + (f'<p>{e(line)}</p>' if line else '') + '</a>')

BIZ = {"@context": "https://schema.org", "@type": "ProfessionalService", "name": f"Psychic {NAME}", "alternateName": NAME,
       "url": SITE + "/", "image": SITE + "/assets/share.jpg", "telephone": PHONE.replace(' ', '-'), "email": EMAIL,
       "address": {"@type": "PostalAddress", "addressLocality": "Brooklyn", "addressRegion": "NY", "addressCountry": "US"},
       "areaServed": "Worldwide"}

# ---------- home ----------
def home():
    title = f'{NAME}: psychic and spiritual healer in Brooklyn, New York'
    desc = f'Psychic readings and spiritual healing for love, family, bad luck and black magic. Talk to {NAME} by WhatsApp, phone or in person in Brooklyn.'
    tiles1 = ''.join(tile(s) for s in POPULAR[:4]); tiles2 = ''.join(tile(s) for s in POPULAR[4:8])
    groups = ''.join(
        f'<div class="svc-group span-3"><div class="tile__media">{img(GROUP_IMG[k][0], GROUP_IMG[k][1], pos=GROUP_IMG[k][2])}</div>'
        f'<h3>{e(g)}</h3><ul>' + ''.join(f'<li><a href="{s["slug"]}.html">{e(s["name"])}</a></li>' for s in S if s['group'] == k) + '</ul></div>'
        for k, g in GROUPS)
    wall = ''.join(f'<a class="pr-item span-2" href="prayers.html#{p["id"]}"><div class="tile__media">{img(p["img"], p["name"], pos=p["pos"])}</div><h3>{e(p["name"])}</h3></a>' for p in PRAYERS)
    steps = [
        ('money-stress.jpg', 'A worried man at his kitchen table with bills and a calculator', '1. Tell him what is wrong',
         f'Send a WhatsApp message or call {PHONE}. A few lines about what is weighing on you is enough to begin.'),
        ('tarot.jpg', 'Tarot cards laid out on a dark cloth', '2. He reads your situation',
         'By video call, phone or in person in Brooklyn. He listens first, then tells you what he sees.'),
        ('puja.jpg', 'Oil lamps, incense and palm-leaf scriptures in a stone temple', '3. Prayers and remedies',
         'Where it helps, he performs prayers for you and gives you steps to follow at home.'),
    ]
    ch = ''.join(f'<div class="tile step span-4"><div class="tile__media">{img(f, a)}</div><div class="tile__head"><h3>{e(t)}</h3></div><p>{e(p)}</p></div>' for f, a, t, p in steps)
    return head(title, desc, '/', ld=[BIZ, {"@context": "https://schema.org", "@type": "WebSite", "name": f"Psychic {NAME}", "url": SITE + "/"}, faq_ld(HOME_FAQ)],
                moments=('word-highlight',)) + hero(
        'Psychic and <em>spiritual healer</em> in Brooklyn',
        f'Psychic readings and healing for love, family, bad luck and black magic. {NAME} listens first and tells you plainly what he sees.',
        img('golden-reader.jpg', 'A robed figure of gold light reading an open book', lazy=False, extra=' style="--ly-pos: 50% 30%"'),
        'Readings by WhatsApp video, phone or in person') + f'''

<section class="section g2" id="help" style="--hm: 2" aria-labelledby="help-h">
  <div class="wrap">
    <div class="group">
      <div class="section-head"><h2 id="help-h">What people bring to {NAME}. <span class="muted">The eight things he is asked about most.</span></h2></div>
      <div class="grid tiles">{tiles1}</div>
    </div>
    <div class="grid tiles">{tiles2}</div>
  </div>
</section>

<section class="section statement" id="about" data-moment="word-highlight" aria-labelledby="about-h">
  <div class="wrap">
    <h2 id="about-h" class="about-h">About {NAME}</h2>
    <p class="mo-wh__text">{NAME} is a psychic, astrologer and healer in Brooklyn. People come to him when ordinary advice has not helped. He listens first, reads what is really going on, and tells you <strong>the truth</strong>, even when it is not what you hoped to hear.</p>
    <dl class="about-facts">
      <div><dt>Call or WhatsApp</dt><dd><a href="tel:{TEL}">{PHONE}</a></dd></div>
      <div><dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
      <div><dt>Where</dt><dd>{AREA}, and online worldwide</dd></div>
    </dl>
  </div>
</section>

<section class="section ground-surface" id="how" style="--hm: 2" aria-labelledby="how-h">
  <div class="wrap">
    <div class="section-head"><h2 id="how-h">How a reading works. <span class="muted">From your first message to the remedies you take home.</span></h2></div>
    <div class="grid">{ch}</div>
  </div>
</section>

<section class="section" id="services" style="--hm: 2" aria-labelledby="svc-h">
  <div class="wrap">
    <div class="section-head"><h2 id="svc-h">All 28 services. <span class="muted">Choose one to read how he helps.</span></h2></div>
    <div class="grid grid--top svc-groups">{groups}</div>
  </div>
</section>

<section class="section ground-inverse" id="prayers" style="--hm: 2" aria-labelledby="pr-h">
  <div class="wrap">
    <div class="section-head section-head--split">
      <div><h2 id="pr-h">Prayers performed for you. <span class="muted">For protection, love and peace at home.</span></h2></div>
      <a class="link" href="prayers.html">Read about each prayer</a>
    </div>
    <div class="grid pr-wall">{wall}</div>
  </div>
</section>

<section class="section" id="faq" style="--hm: 2" aria-labelledby="faq-h">
  <div class="wrap">
    <div class="section-head"><h2 id="faq-h">Questions before you call</h2></div>
    {faq_cols(HOME_FAQ)}
  </div>
</section>
''' + closing()

# ---------- service pages ----------
def service(s):
    title = f'{s["name"]} in Brooklyn and online: {NAME}'
    desc = s['lead'] if len(s['lead']) <= 160 else s['lead'][:157].rsplit(' ', 1)[0] + '…'
    url = f'/{s["slug"]}.html'
    group = dict(GROUPS)[s['group']]
    mo = MORE[s['slug']]
    qs = s['faq'] + mo['faq'] + [(f'Can I talk to {NAME} from outside New York?', 'Yes. Sessions happen by WhatsApp video or phone wherever you live, or in person in Brooklyn.'),
                     ('Is everything private?', f'Yes. What you share stays between you and {NAME}.')]
    msg = f'Hello {NAME}, I need help with {s["name"].lower()}.'
    rel = [x for x in S if x['group'] == s['group'] and x['slug'] != s['slug']][:4]
    ld = [{"@context": "https://schema.org", "@type": "Service", "name": s['name'], "description": s['lead'], "url": SITE + url, "areaServed": "Worldwide",
           "provider": {"@type": "ProfessionalService", "name": f"Psychic {NAME}", "url": SITE + "/", "telephone": PHONE.replace(' ', '-')}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": f"Psychic {NAME}", "item": SITE + "/"},
              {"@type": "ListItem", "position": 2, "name": s['name'], "item": SITE + url}]},
          faq_ld(qs)]
    pimg = s.get('page_img', s['img'])
    pos = s.get('img_pos') if pimg == s['img'] else None
    pic = img(pimg, s['name'], lazy=False, extra=f' style="--ly-pos: {pos or "50% 40%"}"')
    signs = ''.join(f'<li><span class="rows__name">{e(x)}</span></li>' for x in s['signs'])
    return head(title, desc, url, og=pimg, ld=ld) + hero(e(s['name']), e(s['lead']), pic, group, msg=msg, float_card=False) + f'''

<section class="section" id="help" style="--hm: 2" aria-labelledby="help-h">
  <div class="wrap">
    <div class="section-head"><h2 id="help-h">How {NAME} helps</h2></div>
    <div class="grid grid--top">
      <div class="span-6 prose">{''.join(f"<p>{e(p)}</p>" for p in s["body"] + mo["more"])}
        <p class="t-small muted">For spiritual guidance and personal insight. Results vary and nothing is guaranteed.</p></div>
      <div class="span-6 start-7 signs"><h3>You may need this if</h3><ul class="rows">{signs}</ul></div>
    </div>
  </div>
</section>

<section class="section ground-surface" id="session" aria-labelledby="session-h">
  <div class="wrap">
    <div class="section-head"><h2 id="session-h">Your session for {e(s["short"].lower())}</h2></div>
    <div class="grid grid--top">
      <ol class="span-6 steps-list"><li><h3>Tell him what is happening</h3><p>Send a WhatsApp message or call. A few lines about your situation are enough to start.</p></li><li><h3>Your reading</h3><p>He listens, reads your situation, and your chart or palm where it helps, and tells you plainly what he sees.</p></li><li><h3>Remedies explained first</h3><p>If a remedy or prayer can help, he explains what it is and why before anything begins. You decide.</p></li><li><h3>Follow-up</h3><p>You can message him afterwards with questions or to tell him how things are going.</p></li></ol>
      <div class="span-6 start-7 signs"><h3>What he may suggest</h3><ul class="rows">{''.join(f'<li><span class="rows__name">{e(x)}</span></li>' for x in mo["remedies"])}</ul></div>
    </div>
  </div>
</section>

<section class="section" id="faq" style="--hm: 2" aria-labelledby="faq-h">
  <div class="wrap">
    <div class="section-head"><h2 id="faq-h">Questions about {e(s["short"].lower())}</h2></div>
    {faq_cols(qs)}
  </div>
</section>

<section class="section" id="related" style="--hm: 2" aria-labelledby="rel-h">
  <div class="wrap">
    <div class="section-head section-head--split"><div><h2 id="rel-h">More in {e(group.lower())}</h2></div><a class="link" href="index.html#services">See all 28 services</a></div>
    <div class="grid tiles">{''.join(tile(x, line='') for x in rel)}</div>
  </div>
</section>
''' + closing(h2=f'Talk to {NAME} about {e(s["short"].lower())}', msg=msg)

# ---------- prayers ----------
def prayers():
    blocks = ''.join(f'''
<section class="section{' ground-inverse' if i % 2 else ''}" id="{p["id"]}" aria-labelledby="{p["id"]}-h">
  <div class="wrap"><div class="grid grid--top">
    <div class="span-5 stack-4">
      <h2 id="{p["id"]}-h">{e(p["name"])}</h2>
      <p class="t-lead muted">{e(p["for_"])}</p>
      {''.join(f"<p>{e(x)}</p>" for x in p["text"])}
      <p><a class="link" href="{e(wa(f'Hello {NAME}, I would like to ask about the {p["name"]}.'))}">Ask about the {e(p["name"])}</a></p>
    </div>
    <div class="span-6 start-7 frame frame--photo pr-frame">{img(p["img"], p["name"], cls="frame__img", pos=p["pos"])}</div>
  </div></div>
</section>''' for i, p in enumerate(PRAYERS))
    return head(f'Prayers for protection and peace: {NAME}, Brooklyn', f'Kali Mata, Hanuman, Aghora, Shiva, Rama and Sita prayers and chakra healing, performed by {NAME} for protection, love and peace.', '/prayers.html', og='pray-kali.jpg') + hero(
        'Prayers for protection, love and peace',
        f'Traditional prayers performed by {NAME} for you and your family, wherever you live. Kali Mata and Hanuman are the strongest shields against black magic and fear.',
        img('shiva-dark.jpg', 'Shiva with many arms in a beam of light, drawn in black and white', lazy=False, extra=' style="--ly-pos: 50% 35%"'),
        'Six prayers, performed for you', msg=f'Hello {NAME}, I would like to ask about a prayer.', float_card=False) + blocks + closing()

def not_found():
    return head(f'Page not found: {NAME}', 'This page could not be found.', '/404.html', noindex=True) + hero(
        'This page has moved', 'Choose a service from the menu, or go back to the home page.',
        img('meditation.jpg', 'A figure of soft light sitting in meditation', lazy=False), 'Page not found', float_card=False,
        second='<a class="btn btn--secondary" href="index.html">Go to the home page</a>') + closing()

# ---------- areas ----------
from service_more import M as MORE
from locations import L, COUNTRIES, STATES, STATE_ORDER, COUNTRY_PAGES, SUB_PAGES, COUNTRY_SLUG
def area_tile(x):
    return (f'<a class="tile tile--portrait span-3" href="{x["slug"]}.html">'
            f'<div class="tile__media">{img(x["img"], "")}</div>'
            f'<div class="tile__head"><h3>{e(x["place"])}</h3></div></a>')

def location(x):
    place, short = x['place'], x.get('short', x['place'])
    title = f'Psychic in {place}, {x["region"]}: {NAME}' if place != x['region'] else f'Psychic in {place}: {NAME}'
    how = 'by WhatsApp video or phone' if x.get('abroad') else 'by WhatsApp video, phone or in person in Brooklyn'
    desc = f'Psychic readings, healing and protection for people in {short}, {how}, with {NAME}.'
    url = f'/{x["slug"]}.html'
    qs = x['faq'] + [('Is everything private?', f'Yes. What you share stays between you and {NAME}.'),
                     ('Are results guaranteed?', 'No. Master Sai gives guidance and spiritual remedies, and results vary from person to person.')]
    msg = f'Hello {NAME}, I am in {short} and would like to book a reading.'
    ld = [{**BIZ, "areaServed": {"@type": x['kind'], "name": f'{place}, {x["region"]}' if place != x['region'] else place}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": f"Psychic {NAME}", "item": SITE + "/"},
              {"@type": "ListItem", "position": 2, "name": "Locations", "item": SITE + "/areas.html"},
              {"@type": "ListItem", "position": 3, "name": f'Psychic in {place}', "item": SITE + url}]},
          faq_ld(qs)]
    hoods = ''.join(f'<li><span class="rows__name">{e(a)}</span></li>' for a in x['areas'].replace(' and ', ', ').split(', '))
    pic = img(x['img'], x['alt'], lazy=False)
    lead = (f'Readings, healing and protection for people in {e(short)}, by WhatsApp video or phone, booked in your local time.' if x.get('abroad')
            else f'Readings, healing and protection for people in {e(short)}: by WhatsApp video, by phone, or in person in Brooklyn.')
    sv = lambda xs: ', '.join(f'<a href="{p["slug"]}.html">{e(p["short"].lower())}</a>' for p in xs)
    why = (f'<p>{NAME} is known for {sv(POPULAR[:3])} and {sv(POPULAR[3:4])}, and these are what people in {e(short)} ask him for most. '
           f'He also helps with {sv(POPULAR[4:7])} and {sv(POPULAR[7:8])}.</p>')
    subs = ''
    if x.get('subs'):
        label, items = x['subs']
        subs = f'''
<section class="section ground-surface" id="regions" aria-labelledby="regions-h">
  <div class="wrap">
    <div class="section-head"><h2 id="regions-h">{e(label)} in {e(short)}</h2></div>
    <ul class="state-list">{''.join(f'<li><a href="{sl}.html">{e(n)}</a></li>' for n, sl in items)}</ul>
  </div>
</section>
'''
    return head(title, desc, url, og=x['img'], ld=ld, noindex=x.get('noindex', False)) + hero(f'Psychic and spiritual healer for {e(short)}', lead, pic, f'Serving {place}, {x["region"]}' if place != x['region'] else f'Serving {short}', msg=msg, float_card=False) + f'''

<section class="section" id="help" style="--hm: 2" aria-labelledby="help-h">
  <div class="wrap">
    <div class="section-head"><h2 id="help-h">Why people in {e(short)} choose {NAME}</h2></div>
    <div class="grid grid--top">
      <div class="span-6 prose">{why}{''.join(f"<p>{e(p)}</p>" for p in x["body"])}
        <p class="t-small muted">For spiritual guidance and personal insight. Results vary and nothing is guaranteed.</p></div>
      <div class="span-6 start-7 signs"><h3>People write from</h3><ul class="rows">{hoods}</ul></div>
    </div>
  </div>
</section>

''' + subs + f'''<section class="section" id="related" aria-labelledby="rel-h">
  <div class="wrap">
    <div class="section-head section-head--split"><div><h2 id="rel-h">Most asked in {e(short)}</h2></div><a class="link" href="index.html#services">See all 28 services</a></div>
    <div class="grid tiles">{''.join(tile(s, line='') for s in POPULAR[:4])}</div>
  </div>
</section>

<section class="section" id="faq" aria-labelledby="faq-h">
  <div class="wrap">
    <div class="section-head"><h2 id="faq-h">Questions from {e(short)}</h2></div>
    {faq_cols(qs)}
  </div>
</section>
''' + closing(h2=f'Book a reading from {e(short)}', msg=msg)

def areas():
    slug = {x['place']: x['slug'] for x in L + STATES}
    states = ''.join(f'<li><a href="{slug[n]}.html">{e(n)}</a></li>' for n in STATE_ORDER)
    countries = ''.join(f'<li><a href="{COUNTRY_SLUG[c] + ".html" if c in COUNTRY_SLUG else "#states"}">{e(c)}</a></li>' for c in COUNTRIES)
    return head(f'Locations: {NAME}, psychic in Brooklyn and online', f'{NAME} reads for people in Brooklyn, Queens, Manhattan, the Bronx, Staten Island, Long Island and New Jersey, and worldwide by WhatsApp video.', '/areas.html') + hero(
        'Psychic readings across New York and worldwide',
        f'{NAME} works from Brooklyn. People nearby can meet him in person; everyone else talks to him by WhatsApp video or phone.',
        img('healing.jpg', 'A figure of soft light sitting in prayer', lazy=False), 'Brooklyn, New York and online', float_card=False) + f'''

<section class="section" id="nyc" style="--hm: 2" aria-labelledby="nyc-h">
  <div class="wrap">
    <div class="section-head"><h2 id="nyc-h">New York City and nearby</h2></div>
    <div class="grid tiles">{''.join(area_tile(x) for x in L)}</div>
  </div>
</section>

<section class="section" id="states" aria-labelledby="states-h">
  <div class="wrap">
    <div class="section-head"><h2 id="states-h">All 50 states</h2>
      <p class="t-lead muted">Readings by WhatsApp video or phone, most asked first.</p></div>
    <ul class="state-list">{states}</ul>
  </div>
</section>

<section class="section ground-surface" id="countries" aria-labelledby="countries-h">
  <div class="wrap">
    <div class="section-head"><h2 id="countries-h">Countries served</h2>
      <p class="t-lead muted">Outside the USA, readings are by WhatsApp video or phone, booked in your local time.</p></div>
    <ul class="state-list country-list">{countries}</ul>
  </div>
</section>

''' + closing()

def write(path, s):
    with open(os.path.join(ROOT, path), 'w') as f: f.write(s)

write('index.html', home())
for s in S: write(f'{s["slug"]}.html', service(s))
write('prayers.html', prayers())
write('404.html', not_found())
for x in L + STATES + COUNTRY_PAGES + SUB_PAGES: write(f'{x["slug"]}.html', location(x))
write('areas.html', areas())
urls = ['/'] + [f'/{s["slug"]}.html' for s in S] + ['/prayers.html', '/areas.html'] + [f'/{x["slug"]}.html' for x in L + STATES + COUNTRY_PAGES + SUB_PAGES]
today = datetime.date.today().isoformat()
write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod></url>\n' for u in urls) + '</urlset>\n')
write('robots.txt', f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
print('built', len(urls), 'pages')
