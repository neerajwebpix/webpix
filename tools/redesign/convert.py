"""Re-render every live inner page in design D: same content, new template, new titles/metas/H1s,
links kept inside the build (/new/ in preview), the urgent cluster merged, two factual fixes."""
import copy, json, os, re
from bs4 import BeautifulSoup, Tag, NavigableString
import lib
from lib import (C, Ctx, esc, icon, wa, head, topbar, footer, scripts, cta_band, contact_line, crumbs_for,
                 breadcrumb_html, breadcrumb_schema, PRICING, URGENT, SHORT_TERM, SERVICES_HUB, SERVICE_MENU, LIVE, WA_DEFAULT)
from seo_map import MAP, MERGED, CITY_NAMES, VENUE_TITLES
from urgent import parse, build_body as urgent_body

SKIP = {'index.html', 'webpix-emailer01.html'}
WIDE = {'/cities', '/venues', '/scenarios', '/guides', '/event-log', '/404'}
HERO_ACTS = ('/services/', '/cities/', '/venues/', '/scenarios/')
HERO_ACTS_EXTRA = {'/internet-event-wifi-cctv-pricing-scoping-india', '/services'}
SVC_NAMES = {u: t for t, u in SERVICE_MENU}
SCEN_NAMES = {s['href']: s['name'] for s in C.SCENARIOS}
VENUE_NAMES = {v['href']: v['name'] for v in C.VENUES}
VENUE_NAMES['/venues/temporary-internet-leased-line-event-wifi-yashobhoomi-delhi'] = 'Yashobhoomi'
PAGE_NAMES = {
    '/cities': 'Cities', '/venues': 'Venues', '/scenarios': 'Event types', '/guides': 'Guides', '/event-log': 'Case studies',
    '/clients': 'Clients', '/contact': 'Contact', '/404': 'Page not found', '/faq/internet-event-wifi-cctv-faq-india': 'FAQ',
    '/internet-event-wifi-cctv-pricing-scoping-india': 'How we price',
    '/about/internet-event-wifi-cctv-industries-served-india': 'Industries we serve',
    '/about/internet-event-wifi-cctv-infrastructure-experience-india': 'About Webpix',
    '/about/internet-event-wifi-cctv-portfolio-india': 'Portfolio',
}

# ------------------------------------------------------------------ text corrections (owner's records)
FIXES = {
    '/scenarios/temporary-internet-event-wifi-trade-shows-exhibitions-india': [(
        'Across Auto Expo 2014, 2016, and 2018 at Greater Noida, we were one of only two service providers on-site (alongside TATA), '
        'delivering dedicated internet, WiFi, and LAN to Maruti, Toyota, and Honda simultaneously.',
        'At Auto Expo 2014 and 2016 in Greater Noida, we were one of only two service providers on site (alongside TATA), '
        'delivering dedicated internet, WiFi and LAN to Maruti, Toyota and Honda simultaneously. At Auto Expo 2018, we handled the '
        'complete WiFi setup for Maruti.')],
    '/scenarios/temporary-internet-event-wifi-concerts-music-festivals-india': [(
        "a large outdoor gathering delivered three years running", "a large outdoor gathering we have connected three times, in 2018, 2019 and 2022")],
    '/scenarios/temporary-internet-event-wifi-weddings-destination-weddings-india': [(
        "delivered three years running", "connected three times, in 2018, 2019 and 2022")],
}

# paragraphs that linked to two or three of the merged pages, rewritten to point once at the consolidated page
U, S = URGENT, SHORT_TERM
REWRITES = {
    '/articles/internet-bandwidth-planning-for-events-india': [(
        'Bandwidth planning still applies when the event is days away',
        f'Bandwidth planning still applies when the event is days away; it just has to happen faster. Our page on <a href="{U}#lead-times">urgent event internet and WiFi</a> sets out the lead time for each route to the venue and how we size WiFi for a short, busy event.')],
    '/articles/sim-bonding-vs-temporary-internet-leased-line-events-india': [(
        'Organisers often turn to SIM bonding because the event is close',
        f'Organisers often turn to SIM bonding because the event is close and a line seems out of reach. In many venues it is not: our page on <a href="{U}">urgent event internet and WiFi</a> shows a dedicated line on an existing fibre point or an RF link typically going live in 2-3 days, and walks through how we do it.')],
    '/articles/temporary-internet-leased-line-vs-venue-wifi-for-events-india': [(
        'Deciding late that the venue WiFi will not be enough is common.',
        f'Deciding late that the venue WiFi will not be enough is common. Our page on <a href="{U}">urgent event internet and WiFi</a> walks through how we add a dedicated line when time is short, and how we bring in our own WiFi for a one-day event.')],
    '/contact': [(
        'Writing to us because your event is close?',
        f'Writing to us because your event is close? Our page on <a href="{U}">urgent event internet and WiFi</a> explains what we will ask for and how quickly each route can be ready.')],
    '/faq/internet-event-wifi-cctv-faq-india': [(
        'Many questions we get are about how soon we can be ready.',
        f'Many questions we get are about how soon we can be ready. Our page on <a href="{U}">urgent event internet and WiFi</a> lays out the lead time for each route to a venue and what happens after you message us. If you need a line only for one or two days, see the <a href="{S}">internet leased line for short term</a>.'), (
        'For our fastest deliveries and how we check a venue',
        f'For our fastest deliveries and how we check a venue, see <a href="{U}#tight-deadlines">three deployments under tight deadlines</a>. If your venue already provides internet, our <a href="/services/managed-event-wifi-wired-lan-deployment-india">managed event WiFi and wired LAN</a> service covers the network only.')],
    '/guides': [(
        'If you are reading these because an event is already close',
        f'If you are reading these because an event is already close, our page on <a href="{U}">urgent event internet and WiFi</a> answers the timing question directly, route by route.')],
    '/scenarios': [(
        'Whatever the event type, the timeline can be tight.',
        f'Whatever the event type, the timeline can be tight. If yours is only days away, start with <a href="{U}">urgent event internet and WiFi</a>; for an event that needs a line only for a day or two, see the <a href="{S}">internet leased line for short term</a>.')],
    '/scenarios/temporary-internet-event-wifi-corporate-conferences-summits-india': [(
        'For a one-day conference or a summit announced at short notice',
        f'For a one-day conference or a summit announced at short notice, our page on <a href="{U}#urgent-event-wifi">urgent event internet and WiFi</a> covers how we size WiFi for a single busy day and the lead time on the line.')],
    '/services/dedicated-internet-bandwidth-for-events-across-india': [(
        'If the event is only days away, the route to the venue decides what is possible.',
        f'If the event is only days away, the route to the venue decides what is possible. Our page on <a href="{U}">urgent event internet and WiFi</a> sets out the lead time for each route and walks through what happens after you message us. If you need a line only for a day or a short run, see <a href="{S}">internet leased line for short term</a>.'), (
        'Our fastest deliveries are',
        f'Our fastest deliveries are set out on our <a href="{U}#tight-deadlines">urgent event internet page</a>: the Indian Racing League connectivity at Buddh International Circuit, rebuilt from scratch within a day of a 10:30 PM call in November 2026 and set up within three days for the first event there, and a fibre leased line at Hyatt Regency in one day. To choose between the two routes to a venue, read <a href="/articles/rf-wireless-link-vs-optical-fibre-internet-for-events-india">RF wireless link vs optical fibre</a>.')],
    '/services/temporary-internet-event-wifi-network-design-india': [(
        'Network design is scaled to the time available.',
        f'Network design is scaled to the time available. When the event is close, our page on <a href="{U}">urgent event internet and WiFi</a> explains which route to the venue fits the timeline and how we plan WiFi for a short event.')],
    '/services/temporary-internet-leased-line-event-wifi-india': [(
        'Not every event is planned months ahead.',
        f'Not every event is planned months ahead. If yours is close, start with <a href="{U}">urgent event internet and WiFi</a>. For a one-day or two-day event that needs a line only for its dates, see the <a href="{S}">internet leased line for short term</a>.')],
    '/internet-event-wifi-cctv-pricing-scoping-india': [(
        'Short events and late bookings follow the same pricing logic.',
        f'Short events and late bookings follow the same pricing logic. If you need a line just for your event dates, our page on the <a href="{S}">internet leased line for short term</a> shows the short runs we have delivered; if the date is close, <a href="{U}#lead-times">urgent event internet and WiFi</a> sets out what each route to the venue needs in lead time.')],
    '/articles/temporary-internet-leased-line-for-events-across-india': [(
        'Whether the line should come in on fibre or over RF is a decision in itself',
        f'Whether the line should come in on fibre or over RF is a decision in itself; our <a href="/articles/rf-wireless-link-vs-optical-fibre-internet-for-events-india">RF wireless link vs optical fibre</a> guide compares the two in detail. Where time is short, our page on <a href="{U}#tight-deadlines">urgent event internet and WiFi</a> shows what we have delivered within one to three days.'), (
        'If your event is close or short, two pages go further',
        f'If your event is close or short, two pages go further on timing and duration: <a href="{U}#lead-times">urgent event internet and WiFi</a> compares what each route to the venue needs, and the <a href="{S}">internet leased line for short term</a> page covers lines taken for a single day or a few days.')],
    '/scenarios/temporary-internet-event-wifi-trade-shows-exhibitions-india': [(
        'Exhibitors often book connectivity after the floor plan is final.',
        f'Exhibitors often book connectivity after the floor plan is final. Our page on the <a href="{S}">internet leased line for short term</a> covers dedicated lines for the run of a show, and <a href="{U}#lead-times">urgent event internet and WiFi</a> gives the lead times when the opening day is close.'), (
        'Already have a connection at the stand?',
        f'Already have a connection at the stand? Our <a href="/services/managed-event-wifi-wired-lan-deployment-india">managed event WiFi and wired LAN deployment</a> page covers dedicated LAN for exhibitors and stand WiFi on your own internet. For a tight build-up, our page on <a href="{U}#tight-deadlines">urgent event internet and WiFi</a> shows how quickly we can arrange connectivity at a venue.')],
}
LI_REWRITES = {
    '/services/managed-event-wifi-wired-lan-deployment-india': [
        ('WiFi for a one-day or two-day event:', f'WiFi for a one-day or two-day event: <a href="{U}#urgent-event-wifi">urgent event internet and WiFi</a>.'),
        ('If you need the internet line from us as well:',
         f'If you need the internet line from us as well: <a href="/services/dedicated-internet-bandwidth-for-events-across-india">temporary internet for events in India</a>, or how fast we can arrange it on our <a href="{U}#tight-deadlines">urgent event internet and WiFi</a> page.'),
    ],
}


def slugify(t):
    t = re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')
    return t[:60].rstrip('-') or 'section'


def crumb_name(path, title):
    if path in PAGE_NAMES:
        return PAGE_NAMES[path]
    if path in SVC_NAMES:
        return SVC_NAMES[path]
    if path in SCEN_NAMES:
        return SCEN_NAMES[path]
    if path in VENUE_NAMES:
        return VENUE_NAMES[path]
    if path.startswith('/cities/'):
        return CITY_NAMES[path.rsplit('event-wifi-', 1)[1]].replace(' & ', ' and ')
    t = title.split(' | ')[0]
    return re.split(r':\s', t)[0]


def fix_text(node, old, new):
    for s in node.find_all(string=lambda x: x and old in x):
        s.replace_with(s.replace(old, new))
        return True
    return False


def rewrite_paragraphs(wrap, path):
    done = 0
    for start, new in REWRITES.get(path, []):
        for p in wrap.find_all('p'):
            if p.get_text(' ', strip=True).startswith(start):
                p.clear()
                p.append(BeautifulSoup(new, 'html.parser'))
                done += 1
                break
        else:
            raise SystemExit(f'rewrite not found on {path}: {start}')
    for start, new in LI_REWRITES.get(path, []):
        for li in wrap.find_all('li'):
            if li.get_text(' ', strip=True).startswith(start):
                li.clear()
                li.append(BeautifulSoup(new, 'html.parser'))
                break
        else:
            raise SystemExit(f'li rewrite not found on {path}: {start}')


def dedupe_link_lists(ctx, wrap):
    """In lists of links, two items pointing at the same page (after the merge) collapse into one."""
    for ul in wrap.find_all(['ul', 'ol']):
        seen = set()
        for li in ul.find_all('li', recursive=False):
            links = li.find_all('a', href=True)
            if len(links) != 1:
                continue
            target = links[0]['href'].split('#')[0]
            only_link = li.get_text(' ', strip=True) == links[0].get_text(' ', strip=True)
            if only_link and target.rstrip('/').endswith(URGENT.rsplit('/', 1)[1]):
                links[0].string = 'Urgent event internet and WiFi'
            if target in seen and only_link:
                li.decompose()
                continue
            seen.add(target)


def fix_assets(wrap):
    for t in wrap.find_all(['img', 'source', 'iframe']):
        for attr in ('src', 'srcset'):
            v = t.get(attr)
            if not v:
                continue
            parts = []
            for part in v.split(','):
                part = part.strip()
                if part.startswith('assets/'):
                    part = '/' + part
                parts.append(part)
            t[attr] = ','.join(parts) if attr == 'srcset' else parts[0]


DIAGRAMS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'static/img/diagrams')


def swap_infographics(ctx, wrap):
    """Point the page infographics at the re-themed copies (same names, new folder)."""
    have = set(os.listdir(DIAGRAMS)) if os.path.isdir(DIAGRAMS) else set()
    for t in wrap.find_all(['img', 'source']):
        for attr in ('src', 'srcset'):
            v = t.get(attr)
            if not v or '/assets/img/infographics/' not in v:
                continue
            parts = []
            for part in v.split(','):
                url, *rest = part.strip().split(' ')
                name = url.rsplit('/', 1)[1]
                if url.startswith('/assets/img/infographics/') and name in have:
                    url = ctx.asset('img/diagrams/' + name)
                parts.append(' '.join([url] + rest))
            t[attr] = ','.join(parts)


def clean_styles(wrap):
    """Inline styles from the old design: keep image focal points, map the few that carry meaning to classes, drop the rest."""
    for t in wrap.find_all(style=True):
        st = t['style'].replace(' ', '')
        if t.name == 'img' and ('object-position' in st or 'aspect-ratio' in st):
            continue
        if '--a:' in st:
            t['style'] = st.replace('var(--teal)', 'var(--cctv)').replace('var(--blue)', 'var(--wifi)').replace('var(--magenta)', 'var(--coral)').replace('var(--orange)', '#e5b800').replace('var(--purple)', 'var(--night)')
            continue
        cls = t.get('class') or []
        if 'var(--muted)' in st:
            cls += ['muted-h'] if t.name in ('h2', 'h3') else ['muted']
            m = re.search(r'font-size:(\d+)px', st)
            if m and int(m.group(1)) <= 15 and t.name not in ('h2', 'h3'):
                cls.append('small')
        elif 'font-size:19px' in st and 'font-weight:600' in st:
            cls.append('addr')
        if cls:
            t['class'] = cls
        del t['style']


def ensure_ids(wrap):
    used = set()
    out = []
    for h in wrap.find_all('h2'):
        hid = h.get('id') or slugify(h.get_text(' ', strip=True))
        base, i = hid, 2
        while hid in used:
            hid = f'{base}-{i}'; i += 1
        used.add(hid)
        h['id'] = hid
        out.append((hid, h.get_text(' ', strip=True)))
    return out


def toc_html(items):
    lis = ''.join(f'<li><a href="#{esc(i)}">{esc(t)}</a></li>' for i, t in items)
    return lis


def side(ctx, toc):
    t = f'<nav class="toc" aria-label="On this page"><h2>On this page</h2><ol>{toc}</ol></nav>' if toc else ''
    return f"""<aside class="side" aria-label="Contact and contents">
{t}
<div class="side-cta">
<h2>Planning an event?</h2>
<p>Send the venue, dates and headcount. We reply with a bandwidth, WiFi and camera plan within a day.</p>
<a class="btn btn-coral" href="{esc(WA_DEFAULT)}" target="_blank" rel="noopener">{icon('wa')}<span>WhatsApp us</span></a>
{contact_line()}
{ctx.a(PRICING[1], 'How we price' + icon('arrow'), cls='text-link')}
</div>
</aside>"""


def hero(ctx, crumbs, kicker, h1, meta, lede=None, acts=True):
    m = f'<p class="meta">{esc(meta)}</p>' if meta else ''
    l = f'<p class="hero-lede">{lede}</p>' if lede else ''
    a = ''
    if acts:
        a = (f'<div class="hero-acts"><a class="btn btn-coral" href="{esc(WA_DEFAULT)}" target="_blank" rel="noopener">{icon("wa")}<span>WhatsApp your venue and dates</span></a>'
             f'<a class="btn btn-ghost" href="tel:+918920986080">{icon("phone")}<span>Call +91 89209 86080</span></a></div>')
    return f"""<header class="phero on-night blueprint">
<div class="wrap">
{crumbs}
<p class="kicker on-dark">{esc(kicker)}</p>
<h1>{esc(h1)}</h1>
{m}{l}{a}
</div>
</header>"""


def extract_cta(wrap):
    cta = wrap.select_one('div.cta-block')
    if not cta:
        return None
    h = cta.find(['h2', 'h3'])
    ps = [p for p in cta.find_all('p') if 'cta-call' not in (p.get('class') or [])]
    btn = cta.select_one('a.btn-primary')
    info = dict(heading=h.decode_contents(formatter='html5').strip() if h else None,
                text=' '.join(p.decode_contents(formatter='html5').strip() for p in ps) or None,
                wa=btn['href'] if btn and btn.get('href', '').startswith('https://wa.me') else None,
                button=re.sub(r'\s*[→›]\s*$', '', btn.get_text(' ', strip=True)) if btn else None)
    return cta, info


def eager_first_image(wrap, max_block=3):
    """The first picture in the body usually sits in the first screen on desktop and is the largest thing there
    (the LCP element), so it must not wait for lazy loading. Images further down stay lazy."""
    img = wrap.find('img')
    if not img or img.get('loading') != 'lazy':
        return
    block = img
    while block.parent is not wrap and block.parent is not None:
        block = block.parent
    tops = [c for c in wrap.children if getattr(c, 'name', None)]
    if block in tops and tops.index(block) <= max_block:
        del img['loading']


def live_schema(soup):
    out = []
    for s in soup.find_all('script', type='application/ld+json'):
        try:
            d = json.loads(s.string)
        except Exception:
            continue
        if isinstance(d, dict) and d.get('@type') == 'BreadcrumbList':
            continue
        out.append(d)
    return out


def contact_body(ctx, wrap):
    """Contact page: the 3-step brief form replaces the mid-page call-to-action box."""
    import home
    cta = wrap.select_one('div.cta-block')
    block = BeautifulSoup('<section class="contact-brief" aria-label="Send us your event brief">' +
                          home.brief_form(fid='cbrief') + '</section>', 'html.parser')
    cta.replace_with(block)


def convert(mode, rel):
    path = '/' + rel[:-5]
    ctx = Ctx(mode, path)
    soup = parse(open(os.path.join(LIVE, rel)).read())
    hero_el = soup.select_one('header.article-hero')
    kicker = hero_el.select_one('.eyebrow').get_text(' ', strip=True) if hero_el.select_one('.eyebrow') else ''
    old_h1 = hero_el.h1.get_text(' ', strip=True)
    meta = hero_el.select_one('p.meta')
    meta = meta.get_text(' ', strip=True) if meta else ''
    lede = hero_el.select_one('.hero-lede')
    lede = lede.decode_contents(formatter='html5') if lede else None

    title, desc, h1 = MAP[path]
    desc = desc or soup.find('meta', attrs={'name': 'description'})['content']
    h1 = h1 or old_h1

    if path == URGENT:
        body_html, faqs = urgent_body()
        wrap = BeautifulSoup(f'<div class="wrap">{body_html}</div>', 'html.parser').div
        # the URG page's own call-to-action box
        _, cta_info = extract_cta(soup.select_one('article div.wrap'))
    else:
        wrap = soup.select_one('article div.wrap')
        res = extract_cta(wrap)
        cta_info = None
        if res:
            cta_el, cta_info = res
            if path != '/contact':
                cta_el.decompose()
        for b in wrap.select('a.back-link'):
            b.decompose()
        for old, new in FIXES.get(path, []):
            if not fix_text(wrap, old, new):
                raise SystemExit(f'fix not applied on {path}: {old[:40]}')
        rewrite_paragraphs(wrap, path)
        if path == '/contact':
            contact_body(ctx, wrap)

    # links inside the content stay inside the build
    for a in wrap.find_all('a', href=True):
        a['href'] = ctx.href(a['href'])
    for f in wrap.find_all('form', action=True):
        f['action'] = ctx.href(f['action'])
    dedupe_link_lists(ctx, wrap)
    clean_styles(wrap)
    fix_assets(wrap)
    swap_infographics(ctx, wrap)
    toc_items = ensure_ids(wrap)
    eager_first_image(wrap)

    name = crumb_name(path, title)
    trail = crumbs_for(path, name)
    crumbs = breadcrumb_html(ctx, trail) if path not in ('/404',) else ''
    acts = path.startswith(HERO_ACTS) or path in HERO_ACTS_EXTRA
    wide = path in WIDE
    toc = toc_html(toc_items) if len(toc_items) >= 3 and not wide else ''
    content = wrap.decode_contents(formatter='html5')
    toc_m = f'<details class="toc-m"><summary>On this page</summary><ol>{toc}</ol></details>' if toc else ''
    aside = '' if wide else side(ctx, toc)
    cta = cta_info or {}
    band = cta_band(ctx, heading=cta.get('heading'), text=cta.get('text'), wa_href=cta.get('wa'),
                    button=cta.get('button') or 'Send your venue and dates on WhatsApp')
    body = (f'<main id="main"{" class=\"pg-wide\"" if wide else ""}>\n{hero(ctx, crumbs, kicker or "Webpix", h1, meta, lede, acts)}\n'
            f'<div class="wrap body-grid{" wide" if wide else ""}">\n<article class="prose">\n{toc_m}{content}\n</article>\n{aside}\n</div>\n'
            f'{band}</main>\n')

    schema = []
    if mode == 'prod' and path != '/404':
        schema = live_schema(soup)
        if path == URGENT:
            schema = [s for s in schema if not (isinstance(s, dict) and s.get('@type') == 'FAQPage')]
            schema.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
                {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': BeautifulSoup(a, 'html.parser').get_text(' ', strip=True)}}
                for q, a in faqs]})
        schema.insert(0, breadcrumb_schema(trail))
    html = (head(ctx, title, desc, schema) + '<body>\n' + topbar(ctx) + body + footer(ctx) + scripts(ctx) + '</body>\n</html>\n')
    return path, html


def services_hub(mode):
    """The /services hub: every service in one place, grouped by where it sits (the line, the room, the crew).
    Its text is its own: each service is described by that page's own summary rather than the homepage's cards,
    so the hub no longer repeats the homepage (79% shared wording before 3 Dec 2026)."""
    path = SERVICES_HUB
    ctx = Ctx(mode, path)
    title, desc, h1 = MAP[path]
    trail = [('Home', '/'), ('Services', path)]
    name = {u: t for t, u in SERVICE_MENU}
    groups = [
        ('the-line', 'The line: internet into the venue', 'A dedicated line, sized for your event and timed to your dates.',
         ['/services/dedicated-internet-bandwidth-for-events-across-india', URGENT, SHORT_TERM]),
        ('the-room', 'The room: WiFi, network and cameras', 'Everything between the line and the last device in the hall.',
         ['/services/temporary-internet-leased-line-event-wifi-india', '/services/temporary-internet-event-wifi-access-points-india',
          '/services/temporary-internet-event-wifi-network-design-india', '/services/4k-cctv-surveillance-for-events-across-india']),
        ('the-crew', 'The crew: who runs it', 'Our own engineers and inventory, including WiFi on internet you already have.',
         ['/services/temporary-internet-event-wifi-in-house-engineers-india', '/services/managed-event-wifi-wired-lan-deployment-india']),
    ]
    assert sorted(u for g in groups for u in g[3]) == sorted(u for _, u in SERVICE_MENU)

    def summary(u):
        d = (MAP.get(u) or (None, None, None))[1]
        if not d:
            live = BeautifulSoup(open(os.path.join(LIVE, u.lstrip('/') + '.html'), encoding='utf-8').read(), 'lxml')
            d = live.find('meta', attrs={'name': 'description'})['content']
        return d

    intro = (f'<p>We provide {len(SERVICE_MENU)} services for events in India, grouped below by where they sit: the internet line coming '
             'into the venue, the network inside it, and the people who run it. Each service page explains what is included, how we '
             'deploy it and the events where we have delivered it.</p>')
    blocks = ''
    for gid, h, lead, urls in groups:
        items = ''.join(f'<li><h3>{ctx.a(u, esc(name[u]))}</h3><p>{esc(summary(u))}</p></li>' for u in urls)
        blocks += f'<h2 id="{gid}">{esc(h)}</h2><p class="svc-lead">{esc(lead)}</p><ul class="svc-list">{items}</ul>'
    more = (f'<h2 id="by-event-type">By event type</h2><p>Different events stress a network in different ways. Our '
            f'{ctx.a("/scenarios", "event type guides")} cover conferences, launches, trade shows, sports, concerts, weddings, government events and remote sites.</p>'
            f'<h2 id="pricing">What it costs</h2><p>Pricing depends on the venue, the hardware and the bandwidth. Our '
            f'{ctx.a(PRICING[1], "pricing and scoping page")} shows real project sizes and the three factors that move a quote.</p>')
    body = (f'<main id="main" class="pg-wide">\n{hero(ctx, breadcrumb_html(ctx, trail), "Services", h1, "", None, True)}\n'
            f'<div class="wrap body-grid wide"><article class="prose">{intro}{blocks}{more}</article></div>\n'
            f'{cta_band(ctx)}</main>\n')
    schema = [breadcrumb_schema(trail)] if mode == 'prod' else []
    if mode == 'prod':
        schema.append({'@context': 'https://schema.org', '@type': 'ItemList', 'name': 'Webpix services', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': t, 'url': lib.SITE + u} for i, (t, u) in enumerate(SERVICE_MENU)]})
    return path, head(ctx, title, desc, schema) + '<body>\n' + topbar(ctx) + body + footer(ctx) + scripts(ctx) + '</body>\n</html>\n'


def build_all(mode, only=None):
    pages = {}
    rels = []
    for root, dirs, files in os.walk(LIVE):
        dirs[:] = [d for d in dirs if d not in ('new', 'assets')]
        for f in files:
            if f.endswith('.html'):
                rels.append(os.path.relpath(os.path.join(root, f), LIVE))
    for rel in sorted(rels):
        if rel in SKIP:
            continue
        path = '/' + rel[:-5]
        if path in MERGED:
            continue
        if only and path not in only:
            continue
        p, html = convert(mode, rel)
        pages[p] = html
    if not only or SERVICES_HUB in only:
        p, html = services_hub(mode)
        pages[p] = html
    return pages
