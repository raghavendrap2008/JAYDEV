# The home page, laid out like masteragastyaguruji.com (the family's other site): banner slider, intro,
# saffron poster band, ask form, contact strip, why, six special services, banner, all services, specialities,
# prayers, problem strip, questions, countries. Imported by build.py, which supplies the shared helpers.

def home_v2(g):
    NAME, PHONE, TEL, WA, HELLO = g['NAME'], g['PHONE'], g['TEL'], g['WA'], g['HELLO']
    e, img, wa, head, closing, MARK = g['e'], g['img'], g['wa'], g['head'], g['closing'], g['MARK']
    S, GROUPS, PRAYERS, HOME_FAQ, COUNTRIES, COUNTRY_SLUG = g['S'], g['GROUPS'], g['PRAYERS'], g['HOME_FAQ'], g['COUNTRIES'], g['COUNTRY_SLUG']
    BIZ, SITE, faq_ld = g['BIZ'], g['SITE'], g['faq_ld']
    I_WA, I_TEL, I_LEFT, I_RIGHT, I_GLOBE, I_LOCK, I_LAMP = g['I_WA'], g['I_TEL'], g['I_LEFT'], g['I_RIGHT'], g['I_GLOBE'], g['I_LOCK'], g['I_LAMP']

    title = f'Best psychic and astrologer in Brooklyn, NY and worldwide | {NAME}'
    desc = f'Psychic readings and spiritual healing for love, family, bad luck and black magic. Talk to {NAME} in person in Brooklyn, or by WhatsApp video and phone from anywhere in the world.'
    by = {x['slug']: x for x in S}
    call = (f'<a class="sai-call" href="tel:{TEL}"><span class="sai-call__ic" aria-hidden="true">{I_TEL}</span>'
            f'<span><b>{PHONE}</b><small>Call today</small></span></a>')
    orn = '<span class="sai-orn" aria-hidden="true"></span>'

    slides = [
        ('Resolve', 'your love problems', 'rama-sita.jpg', 'Rama and Sita together in a painting of gold and red', '50% 20%'),
        ('Remove', 'black magic and negative energy', 'pray-shiva.jpg', 'Shiva in meditation with his trident before a red sun', '50% 30%'),
        ('Heal', 'your mind, body and soul', 'healing.jpg', 'A figure of soft light sitting in prayer', '50% 30%'),
    ]
    slide_html = ''
    for i, (a, t, f, alt, pos) in enumerate(slides):
        on = ' is-on' if i == 0 else ''
        hid = '' if i == 0 else ' aria-hidden="true"'
        slide_html += (f'<div class="sai-slide{on}" role="group" aria-roledescription="slide" aria-label="{i + 1} of {len(slides)}"{hid}>'
                       f'<div class="sai-slide__panel"><p class="sai-slide__t"><span class="sai-script">{a}</span> {e(t)}</p>'
                       f'<p class="sai-slide__with"><span>with the help of psychic</span></p>'
                       f'<p class="sai-slide__name"><b>{e(NAME)}</b></p>{call}</div>'
                       f'<div class="sai-slide__img">{img(f, alt, lazy=(i > 0), pos=pos)}</div></div>')
    dots = ''.join(f'<button type="button" aria-label="Show slide {i + 1}"' + (' aria-current="true"' if i == 0 else '') + '></button>' for i in range(len(slides)))
    hero_html = f'''
<section class="sai-hero" aria-label="Jaydev" data-slider>
  <div class="wrap">
    <h1 class="sr-only">Psychic and spiritual healer in Brooklyn, New York</h1>
    <div class="sai-slider">{slide_html}
      <button class="sai-arrow sai-arrow--prev" type="button" aria-label="Previous slide" data-dir="-1">{I_LEFT}</button>
      <button class="sai-arrow sai-arrow--next" type="button" aria-label="Next slide" data-dir="1">{I_RIGHT}</button>
      <div class="sai-dots">{dots}</div>
    </div>
  </div>
</section>'''

    posters = [
        ('family-fight.jpg', 'A family arguing in a living room', 'Family problem', 'solution', ['Peace at home', 'Husband and wife problems', 'Property and money disputes'], 'family-problems'),
        ('voodoo.jpg', 'A stitched cloth doll with pins on old newspaper', 'Negative energy', 'removal', ['Black magic removal', 'Evil eye and evil spirits', 'Protection for your home'], 'black-magic-removal'),
        ('meditation.jpg', 'A figure of soft light sitting in meditation', 'Spiritual healing', 'and balance', ['Rest when you feel drained', 'Chakra healing', 'Prayers performed for you'], 'spiritual-healing'),
    ]
    poster_html = ''.join(
        f'<a class="sai-poster" href="{sl}.html"><div class="sai-poster__img">{img(f, alt)}</div><div class="sai-poster__body">'
        f'<p class="sai-poster__brand">{MARK}<span>Jaydev</span></p><h3>{e(t1)} <span>{e(t2)}</span></h3>'
        f'<ul>{"".join(f"<li>{e(x)}</li>" for x in pts)}</ul>'
        f'<p class="sai-poster__tel">{I_TEL}<span>Call or WhatsApp</span><b>{PHONE}</b></p></div></a>'
        for f, alt, t1, t2, pts, sl in posters)

    special = ['black-magic-removal', 'love-problem-solution', 'psychic-reading', 'get-your-ex-love-back', 'evil-eye-removal', 'spiritual-healing']
    special_html = ''.join(
        f'<a class="sai-svc" href="{k}.html"><div class="sai-svc__ring"><div class="sai-svc__img">{img(by[k]["img"], "", pos=by[k].get("img_pos"))}</div></div>'
        f'<h3>{e(by[k]["short"])}</h3><p>{e(by[k]["lead"])}</p><span class="sai-btn sai-btn--sm">Read more</span></a>' for k in special)

    pills = ''.join(f'<div class="sai-pills__g"><h3>{e(gname)}</h3><ul>'
                    + ''.join(f'<li><a href="{x["slug"]}.html">{e(x["name"])}</a></li>' for x in S if x['group'] == k) + '</ul></div>' for k, gname in GROUPS)

    issues = [('black-magic.jpg', 'Black magic', 'black-magic-removal'), ('spirit.jpg', 'Evil spirits', 'evil-spirit-removal'), ('divorce.jpg', 'Divorce', 'divorce-separation'),
              ('breakup.jpg', 'Breakups', 'breakup-relationship-problems'), ('dreams.jpg', 'Bad dreams', 'bad-dreams'), ('addiction.jpg', 'Drinking', 'addiction-problems')]
    issue_html = ''.join(f'<a class="sai-issue" href="{sl}.html"><div class="sai-issue__img">{img(f, "")}</div><span>{e(t)}</span></a>' for f, t, sl in issues)
    wall = ''.join(f'<a class="pr-item" href="prayers.html#{p["id"]}"><div class="tile__media">{img(p["img"], p["name"], pos=p["pos"])}</div><h3>{e(p["name"])}</h3></a>' for p in PRAYERS)

    FLAG = {'United States': 'us', 'Canada': 'ca', 'United Kingdom': 'gb', 'India': 'in', 'Australia': 'au', 'United Arab Emirates': 'ae', 'Trinidad and Tobago': 'tt',
            'Guyana': 'gy', 'Jamaica': 'jm', 'South Africa': 'za', 'Singapore': 'sg', 'New Zealand': 'nz', 'Ireland': 'ie', 'Germany': 'de', 'Fiji': 'fj', 'Kenya': 'ke',
            'Saudi Arabia': 'sa', 'Qatar': 'qa', 'Malaysia': 'my', 'Mauritius': 'mu'}
    flags = ''.join(f'<a class="sai-flag" href="{COUNTRY_SLUG[c]}.html"><img src="assets/flags/{FLAG[c]}.svg" alt="" width="64" height="48" loading="lazy"><span>{e(c)}</span></a>' for c in COUNTRIES)
    faq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in HOME_FAQ)
    hello = e(wa(HELLO))

    body = f'''

<section class="sai-sec sai-om" id="about" aria-labelledby="about-h">
  <div class="wrap sai-about">
    <div class="sai-about__text">
      <h2 class="sai-title" id="about-h">Know more about Jaydev</h2>{orn}
      <a class="sai-btn" href="tel:{TEL}">{I_TEL} Click here to call</a>
      <p>{NAME} is a psychic, astrologer and spiritual healer in Brooklyn, New York. People come to him when ordinary advice has not helped: love that has gone cold, a family that keeps fighting, money that will not stay, or a heaviness at home nobody can explain.</p>
      <p>He listens first, reads what is really going on, and tells you the truth, even when it is not what you hoped to hear. Where it helps, he performs prayers for you and gives you simple remedies to follow at home.</p>
      <a class="sai-btn sai-btn--wa" href="{hello}">{I_WA} Message him on WhatsApp</a>
    </div>
    <div class="sai-about__art"><div class="sai-mandala">{img('golden-reader.jpg', 'A robed figure of gold light reading an open book', pos='50% 25%')}</div></div>
  </div>
</section>

<section class="sai-wave" aria-label="What Jaydev helps with">
  <div class="wrap sai-posters">{poster_html}</div>
</section>

<section class="sai-sec sai-om" id="ask" aria-labelledby="ask-h">
  <div class="wrap sai-ask">
    <div class="sai-ask__text">
      <h2 class="sai-title sai-title--left" id="ask-h">Psychic and spiritual healer in Brooklyn</h2>
      <p>{NAME} reads for people across New York City and, by WhatsApp video or phone, for people all over the world. You do not need to explain everything at once. A few lines about what is weighing on you is enough to begin.</p>
      <div class="sai-btns"><a class="sai-btn sai-btn--wa" href="{hello}">{I_WA} WhatsApp us now</a><a class="sai-btn" href="tel:{TEL}">{I_TEL} Click here to call</a></div>
      <p>Readings cover love and marriage, family quarrels, career and business, bad luck, evil eye and black magic. When the cause is something ordinary, he says so, and helps with the real problem instead.</p>
    </div>
    <form class="sai-form" data-wa-form="{e(WA)}" aria-labelledby="form-h">
      <h3 id="form-h">Ask your question now</h3>
      <label><span>Your name</span><input name="name" autocomplete="name" required></label>
      <label><span>Phone number</span><input name="phone" type="tel" autocomplete="tel"></label>
      <label><span>Where you live</span><input name="place" autocomplete="address-level2"></label>
      <label><span>Your question</span><textarea name="msg" rows="4" required></textarea></label>
      <button class="sai-btn sai-btn--wa" type="submit">{I_WA} Send on WhatsApp</button>
      <p class="sai-form__note">This opens WhatsApp with your message ready to send. Nothing is stored on this website.</p>
    </form>
  </div>
</section>

<section class="sai-strip" aria-label="Get in touch">
  <div class="wrap sai-strip__in">
    <div class="sai-strip__box"><span class="sai-strip__ic" aria-hidden="true">{I_TEL}</span><div><h2>Get in touch with Jaydev</h2><p>Call or message him today for guidance on love, family, work and the problems that matter most.</p></div></div>
    <a class="sai-btn" href="tel:{TEL}">{I_TEL} Call {PHONE}</a>
  </div>
</section>

<section class="sai-sec sai-om" aria-labelledby="why-h">
  <div class="wrap">
    <div class="sai-why">
      <h2 id="why-h">Why people choose Jaydev</h2>
      <ul>
        <li><b>He listens first.</b> Your session starts with your story, not a script.</li>
        <li><b>He tells you the truth.</b> If he sees no sign of negative work, he will say so.</li>
        <li><b>Private.</b> What you share stays between you and him.</li>
        <li><b>Wherever you are.</b> In person in Brooklyn, or by WhatsApp video and phone worldwide.</li>
      </ul>
    </div>
  </div>
</section>

<section class="sai-sec sai-saffron" id="services" aria-labelledby="svc-h">
  <div class="wrap">
    <div class="sai-head"><h2 class="sai-title" id="svc-h">Our special services</h2>{orn}
      <p>Readings, healing and protection for the problems people bring to {NAME} most often.</p></div>
    <div class="sai-svcs">{special_html}</div>
  </div>
</section>

<section class="sai-sec sai-om" aria-labelledby="exp-h">
  <div class="wrap">
    <div class="sai-head"><p class="sai-eyebrow sai-eyebrow--gold">What to expect</p><h2 class="sai-title" id="exp-h">A reading with Jaydev</h2>{orn}
      <p>In his own words &mdash; what he promises everyone who comes to him.</p></div>
    <div class="sai-quotes">
      <figure class="sai-quote"><p>&ldquo;I listen to your whole story first, then tell you honestly what I see &mdash; even when it is not what you hoped to hear.&rdquo;</p><figcaption>Honest from the first call</figcaption></figure>
      <figure class="sai-quote"><p>&ldquo;What you share stays between you and me. No judgment, ever.&rdquo;</p><figcaption>Completely private</figcaption></figure>
      <figure class="sai-quote"><p>&ldquo;Where it helps, I perform the prayers for you and give simple remedies to follow at home.&rdquo;</p><figcaption>Real, practical help</figcaption></figure>
    </div>
    <p class="sai-quotes__by">&mdash; {e(NAME)}, psychic and spiritual healer in Brooklyn</p>
  </div>
</section>

<section class="sai-sec sai-om sai-sec--tight" aria-label="Spiritual solutions">
  <div class="wrap">
    <div class="sai-banner">
      {img('tarot.jpg', 'Tarot cards and a candle on a dark cloth', pos='50% 60%')}
      <div class="sai-banner__body">
        <p class="sai-poster__brand">{MARK}<span>Jaydev</span></p>
        <h2>Spiritual <span>solutions</span></h2>
        <p class="sai-banner__line">Honest guidance &middot; Prayers performed for you &middot; Simple remedies</p>
        <ul class="sai-banner__icons"><li>Love and relationships</li><li>Family problems</li><li>Negative energy</li><li>Career and business</li></ul>
        <a class="sai-banner__tel" href="tel:{TEL}">{I_TEL}<span>Call or WhatsApp</span><b>{PHONE}</b></a>
      </div>
    </div>
  </div>
</section>

<section class="sai-sec sai-om" aria-labelledby="all-h">
  <div class="wrap sai-allsvc">
    <a class="sai-wacard" href="{hello}">
      <span class="sai-wacard__name">Jaydev</span>
      <span class="sai-wacard__pill">Has guidance for your problem</span>
      <span class="sai-wacard__big">Message him on WhatsApp</span>
      <span class="sai-wacard__ic" aria-hidden="true">{I_WA}</span>
      <span class="sai-btn sai-btn--wa">{I_WA} Click here to WhatsApp</span>
    </a>
    <div>
      <div class="sai-head sai-head--left"><h2 class="sai-title" id="all-h">Our services</h2>{orn}</div>
      <div class="sai-pills">{pills}</div>
    </div>
  </div>
</section>

<section class="sai-sec sai-sec--tight" aria-labelledby="spec-h">
  <div class="wrap">
    <div class="sai-head"><h2 class="sai-title" id="spec-h">Know more about our specialities</h2>{orn}</div>
    <div class="sai-specs">
      <div><span aria-hidden="true">{I_GLOBE}</span><h3>Brooklyn and worldwide</h3><p>Meet him in person in Brooklyn, or talk by WhatsApp video or phone from anywhere.</p></div>
      <div><span aria-hidden="true">{I_LOCK}</span><h3>Private consultation</h3><p>A safe, confidential space to talk about what is really happening.</p></div>
      <div><span aria-hidden="true">{I_LAMP}</span><h3>Prayers performed for you</h3><p>Kali Mata, Hanuman, Shiva and more, performed for you and your family.</p></div>
    </div>
  </div>
</section>

<section class="sai-sec sai-om" id="prayers" aria-labelledby="pr-h">
  <div class="wrap">
    <div class="sai-head"><h2 class="sai-title" id="pr-h">Prayers performed for you</h2>{orn}
      <p>For protection, love and peace at home. <a href="prayers.html">Read about each prayer</a></p></div>
    <div class="sai-wall">{wall}</div>
  </div>
</section>

<section class="sai-issues" aria-label="Problems Jaydev helps with">
  <div class="wrap sai-issues__row">{issue_html}</div>
</section>

<section class="sai-sec sai-om" id="faq" aria-labelledby="faq-h">
  <div class="wrap">
    <div class="sai-head"><h2 class="sai-title" id="faq-h">Questions before you call</h2>{orn}</div>
    <div class="sai-faq">{faq}</div>
  </div>
</section>

<section class="sai-world" id="world" aria-labelledby="world-h">
  <div class="wrap">
    <h2 id="world-h">Our services all over the world</h2>
    <div class="sai-flags">{flags}</div>
    <p class="sai-world__more"><a href="areas.html">See all locations, including every US state</a></p>
  </div>
</section>
'''
    ld = [BIZ, {"@context": "https://schema.org", "@type": "WebSite", "name": f"Psychic {NAME}", "url": SITE + "/"}, faq_ld(HOME_FAQ)]
    return head(title, desc, '/', ld=ld) + hero_html + body + closing()
