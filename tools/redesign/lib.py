"""Shared building blocks for the overhauled webpix.in (design D).

Two build modes:
  preview  pages live under /new/ on www.webpix.in: noindex,nofollow, no canonical, no analytics,
           no structured data, no sitemap entries. Existing photos and logos are used from /assets/.
  prod     the go-live build: canonical URLs, analytics first in <head>, JSON-LD, sitemap.
"""
import html, json, os, re, sys

sys.path.insert(0, '/home/claude/work/redesign/src')
import content as C          # verified facts shared with the redesign options
from seo_map import MAP, MERGED

SITE = 'https://www.webpix.in'
LIVE = os.environ.get('WEBPIX_LIVE', '/home/claude/webpix/public')   # the live pages the preview is built from
CSS_VER = '20261203b'

esc = lambda s: html.escape(str(s), quote=True)

# links to the three merged pages land on the matching section of the consolidated urgent page
MERGED_FRAG = {
    '/services/temporary-internet-on-short-notice-india': 'lead-times',
    '/services/urgent-event-wifi-for-short-duration-india': 'urgent-event-wifi',
    '/services/rapid-deployment-event-internet-connectivity-india': 'tight-deadlines',
    '/case-studies/internet-wifi-indian-racing-league-chennai-hyderabad': 'indian-racing-league-chennai-hyderabad',
    '/case-studies/royal-enfield-rider-mania-event-wifi-goa': 'royal-enfield-rider-mania',
    '/case-studies/iffco-sadan-elections-4k-cctv-delhi': 'iffco-sadan-elections',
    '/case-studies/google-for-india-internet-event-wifi-delhi': 'google-for-india',
    '/case-studies/youtube-brandcast-internet-event-wifi-nsci-dome-mumbai': 'youtube-brandcast',
    '/case-studies/vivo-mobile-launch-internet-event-wifi': 'vivo-mobile-launch',
    '/case-studies/thermo-fisher-internet-event-wifi-leonia-holistic-destination-hyderabad': 'thermo-fisher-hyderabad',
    '/case-studies/novartis-multi-city-internet-event-wifi-india': 'novartis-multi-city',
    '/case-studies/hotstar-ipl-2018-internet-event-wifi-3-cities': 'hotstar-ipl-2018',
    '/case-studies/auto-expo-2018-maruti-event-wifi': 'auto-expo-2018-maruti',
    '/case-studies/auto-expo-2014-2016-internet-event-wifi-greater-noida': 'auto-expo-2014-2016',
    '/case-studies/enterprise-internet-event-wifi-case-studies-india': 'recurring-clients-2014-2018',
    '/case-studies/google-developer-days-internet-event-wifi-biec-bangalore': 'google-developer-days',
    '/case-studies/amazon-fire-tv-stick-launch-internet-event-wifi-delhi': 'amazon-fire-tv-stick-launch',
    '/case-studies/maruti-ignis-launch-internet-event-wifi-ig-indoor-stadium-delhi': 'maruti-ignis-launch',
    '/case-studies/ibm-global-think-forum-india-internet-event-wifi-leela-ambience-gurgaon': 'ibm-global-think-forum',
    '/case-studies/gsma-mobile-360-india-internet-event-wifi-leela-ambience-gurgaon': 'gsma-mobile-360-india',
    '/case-studies/letv-launch-internet-event-wifi-hyatt': 'letv-launch-hyatt-regency',
    '/case-studies/coca-cola-internet-event-wifi-gurgaon': 'coca-cola-gurgaon',
    '/clients': 'clients',
    '/about/internet-event-wifi-cctv-portfolio-india': 'portfolio',
    '/about/internet-event-wifi-cctv-industries-served-india': 'industries',
}
ROOT_FILES = ('/favicon.ico', '/favicon.svg', '/apple-touch-icon.png', '/site.webmanifest', '/robots.txt', '/sitemap.xml')

URGENT = '/services/urgent-temporary-internet-for-event-india'
SHORT_TERM = '/services/internet-leased-line-for-short-term-india'
SERVICES_HUB = '/services'

WA = 'https://wa.me/918920986080'


def wa(text):
    from urllib.parse import quote
    return f'{WA}?text={quote(text)}'


WA_DEFAULT = wa('Hello Webpix, I need temporary internet and event WiFi for an event. Venue and city: | Dates: | Attendees: ')


class Ctx:
    def __init__(self, mode, path):
        self.mode = mode
        self.path = path
        self.base = '/new' if mode == 'preview' else ''

    # ------------------------------------------------------------ links
    def href(self, url):
        if not url:
            return url
        if url.startswith(('http://', 'https://', 'mailto:', 'tel:', '#', 'data:', '//')):
            if url.startswith(SITE + '/') and not url.startswith(SITE + '/assets/'):
                return self.href(url[len(SITE):])
            return url
        if not url.startswith('/'):
            return url
        if url.startswith('/assets/') or url in ROOT_FILES:
            return url
        if url.startswith('/new/') or url == '/new':
            return url
        base, _, frag = url.partition('#')
        if base.endswith('.html'):
            base = base[:-5]
        if base in MERGED:
            frag = frag or MERGED_FRAG.get(base, '')
            base = MERGED[base]
        if base == '/index':
            base = '/'
        frag = ('#' + frag) if frag else ''
        if base == self.path and frag:
            return frag
        if base == '/':
            return (self.base + '/' if self.base else '/') + frag
        return self.base + base + frag

    def asset(self, rel):
        """New design assets (css, js, fonts, diagrams)."""
        return f'{self.base}/assets/{rel}'

    def a(self, url, text, cls=None, extra=''):
        c = f' class="{cls}"' if cls else ''
        cur = ' aria-current="page"' if url == self.path else ''
        return f'<a href="{esc(self.href(url))}"{c}{cur}{extra}>{text}</a>'


# ------------------------------------------------------------------ icons (decorative, aria-hidden)
ICONS = {
    'wa': '<path d="M3.5 20.5l1.3-4.2A8.6 8.6 0 1 1 8 19.4z"/><path d="M9 8.6c.2 1.6 1.1 3.4 2.6 4.8 1.5 1.4 3.2 2.2 4.6 2.3l1-1.4-2-1.1-1 .9c-1-.4-2.2-1.5-2.7-2.6l.8-1-1.1-2.1z"/>',
    'phone': '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>',
    'mail': '<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>',
    'arrow': '<path d="M5 12h14"/><path d="m13 6 6 6-6 6"/>',
    'chev': '<path d="m6 9 6 6 6-6"/>',
    'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
    'close': '<path d="M6 6l12 12M18 6 6 18"/>',
    'pin': '<path d="M20 10c0 5-5.5 10.2-7.4 11.8a1 1 0 0 1-1.2 0C9.5 20.2 4 15 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>',
    'rupee': '<path d="M6 3h12M6 8h12M6 13l8.5 8M6 13h3c6.7 0 6.7-10 0-10"/>',
    'check': '<path d="M20 6 9 17l-5-5"/>',
}


def icon(name, cls='ic'):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{ICONS[name]}</svg>')


# ------------------------------------------------------------------ analytics (prod only, first in <head>)
ANALYTICS = """<script async src="https://www.googletagmanager.com/gtag/js?id=G-NJXKSHJTQV"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-NJXKSHJTQV');
</script>
<script type="text/javascript">
    (function(c,l,a,r,i,t,y){
        c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};
        t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;
        y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);
    })(window, document, "clarity", "script", "yf26lpqqg6");
</script>
<script src="https://analytics.ahrefs.com/analytics.js" data-key="ciFPOR3eCgy+IDxkfy04RA" async></script>
"""


def head(ctx, title, description, schema=(), preload_img=None, extra=''):
    p = ctx.path
    canonical = SITE + ('/' if p == '/' else p)
    out = ['<!DOCTYPE html>\n<html lang="en-IN">\n<head>\n<meta charset="utf-8">\n']
    if ctx.mode == 'prod':          # top of <head> on every page, the 404 included (CLAUDE.md: all pages except the emailer)
        out.append(ANALYTICS)
    out.append('<meta name="viewport" content="width=device-width, initial-scale=1">\n')
    out.append(f'<title>{esc(title)}</title>\n<meta name="description" content="{esc(description)}">\n')
    if ctx.mode == 'preview':
        out.append('<meta name="robots" content="noindex, nofollow">\n')
    elif p == '/404':
        out.append('<meta name="robots" content="noindex">\n')
    else:
        out.append('<meta name="robots" content="index, follow, max-image-preview:large">\n')
        out.append(f'<link rel="canonical" href="{esc(canonical)}">\n')
    out.append('<meta name="theme-color" content="#0c1b33">\n')
    out.append('<link rel="icon" href="/favicon.ico" sizes="32x32">\n<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
               '<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n<link rel="manifest" href="/site.webmanifest">\n')
    for f in ('rajdhani-700', 'hind-400'):
        out.append(f'<link rel="preload" href="{ctx.asset("fonts/" + f + ".woff2")}" as="font" type="font/woff2" crossorigin>\n')
    if preload_img:
        out.append(preload_img)
    out.append(f'<link rel="stylesheet" href="{ctx.asset("css/site.css")}?v={CSS_VER}">\n')
    og_url = canonical if ctx.mode == 'prod' else None
    out.append(f'<meta property="og:type" content="website">\n<meta property="og:site_name" content="Webpix">\n'
               f'<meta property="og:locale" content="en_IN">\n<meta property="og:title" content="{esc(title)}">\n'
               f'<meta property="og:description" content="{esc(description)}">\n')
    if og_url:
        out.append(f'<meta property="og:url" content="{esc(og_url)}">\n')
    out.append(f'<meta property="og:image" content="{SITE}/assets/webpix-share.jpg">\n'
               '<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
               '<meta property="og:image:alt" content="Webpix - Temporary Internet Leased Line and Event WiFi in India">\n'
               '<meta name="twitter:card" content="summary_large_image">\n')
    if ctx.mode == 'prod':
        for blk in schema:
            out.append('<script type="application/ld+json">' + json.dumps(blk, ensure_ascii=False, separators=(',', ':')) + '</script>\n')
    out.append(extra)
    out.append('</head>\n')
    return ''.join(out)


# ------------------------------------------------------------------ navigation
SERVICE_MENU = [
    ('Temporary internet for events', '/services/dedicated-internet-bandwidth-for-events-across-india'),
    ('Event WiFi services', '/services/temporary-internet-leased-line-event-wifi-india'),
    ('High-density access points', '/services/temporary-internet-event-wifi-access-points-india'),
    ('Network design and cabling', '/services/temporary-internet-event-wifi-network-design-india'),
    ('4K CCTV for events', '/services/4k-cctv-surveillance-for-events-across-india'),
    ('On-site engineers', '/services/temporary-internet-event-wifi-in-house-engineers-india'),
    ('Managed WiFi on your internet', '/services/managed-event-wifi-wired-lan-deployment-india'),
    ('Urgent event internet and WiFi', URGENT),
    ('Short-term leased line', SHORT_TERM),
]
NAV = [('Case studies', '/event-log'), ('Venues', '/venues'), ('Cities', '/cities'), ('Guides', '/guides'), ('Contact', '/contact')]
PRICING = ('How We Price', '/internet-event-wifi-cctv-pricing-scoping-india')


def logo(ctx, dark_bg=True, cls='logo'):
    v = 'light' if dark_bg else 'dark'
    return (f'<a class="{cls}" href="{ctx.href("/")}" aria-label="Webpix home">'
            f'<picture><source type="image/webp" srcset="{ctx.asset("brand/logo-" + v + "-120.webp")} 1x, {ctx.asset("brand/logo-" + v + ".webp")} 2x">'
            f'<img src="{ctx.asset("brand/logo-" + v + ".png")}" alt="Webpix" width="120" height="34"></picture></a>')


def topbar(ctx):
    items = ''.join(f'<li>{ctx.a(u, esc(t))}</li>' for t, u in SERVICE_MENU)
    in_services = ctx.path.startswith('/services')
    svc = (f'<li class="nav-dd"><details class="dd"><summary{" class=cur" if in_services else ""}>Services{icon("chev", "ic dd-ic")}</summary>'
           f'<ul class="dd-menu"><li>{ctx.a(SERVICES_HUB, "All services")}</li>{items}</ul></details></li>')
    nav = ''.join(f'<li>{ctx.a(u, esc(t))}</li>' for t, u in NAV)
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="topbar" id="top">
<div class="wrap bar">
{logo(ctx)}
<nav class="nav" id="site-nav" aria-label="Main">
<ul class="nav-list">{svc}{nav}</ul>
<div class="nav-contact">
<p>Talk to us: <a href="tel:+918920986080">+91 89209 86080</a> · <a href="tel:+919818406080">+91 98184 06080</a> · <a href="mailto:sales@webpix.in">sales@webpix.in</a></p>
</div>
</nav>
<div class="bar-acts">
{ctx.a(PRICING[1], PRICING[0], cls='btn btn-ghost btn-sm price-btn')}
<a class="btn btn-coral btn-sm wa-btn" href="{esc(WA_DEFAULT)}" target="_blank" rel="noopener">{icon('wa')}<span>WhatsApp</span></a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="Open menu">{icon('menu', 'ic i-open')}{icon('close', 'ic i-close')}</button>
</div>
</div>
</header>
"""


# ------------------------------------------------------------------ calls to action
def contact_line(cls='contact-line'):
    return (f'<p class="{cls}">Call <a href="tel:+919818406080">+91 98184 06080</a> (Amit) or '
            f'<a href="tel:+918920986080">+91 89209 86080</a> (Neeraj) · Email <a href="mailto:sales@webpix.in">sales@webpix.in</a></p>')


def cta_band(ctx, heading=None, text=None, wa_href=None, button='Send your venue and dates on WhatsApp'):
    heading = heading or 'Tell us your venue, dates and headcount'
    text = text or ('We will come back with a bandwidth, WiFi and camera plan within a day, '
                    'and tell you honestly which route to your venue is fastest.')
    return f"""<section class="cta-band" aria-labelledby="cta-h">
<div class="wrap cta-grid">
<div>
<p class="kicker on-dark">Next step</p>
<h2 id="cta-h">{heading}</h2>
<p class="cta-text">{text}</p>
</div>
<div class="cta-acts">
<a class="btn btn-coral" href="{esc(wa_href or WA_DEFAULT)}" target="_blank" rel="noopener">{icon('wa')}<span>{esc(button)}</span></a>
{contact_line()}
{ctx.a(PRICING[1], 'How we price event internet, WiFi and CCTV', cls='text-link on-dark')}
</div>
</div>
</section>
"""


# ------------------------------------------------------------------ footer
FOOT_COMPANY = [
    ('About Webpix: 15+ years on site', '/about/internet-event-wifi-cctv-infrastructure-experience-india'),
    ('Clients', '/about/internet-event-wifi-cctv-infrastructure-experience-india#clients'),
    ('Case studies', '/event-log'),
    ('How we price', '/internet-event-wifi-cctv-pricing-scoping-india'),
    ('FAQ', '/faq/internet-event-wifi-cctv-faq-india'),
    ('Contact', '/contact'),
]


def footer(ctx):
    svc = ''.join(f'<li>{ctx.a(u, esc(t))}</li>' for t, u in SERVICE_MENU)
    types = ''.join(f'<li>{ctx.a(s["href"], esc(s["name"]))}</li>' for s in C.SCENARIOS)
    comp = ''.join(f'<li>{ctx.a(u, esc(t))}</li>' for t, u in FOOT_COMPANY)
    cities = ''.join(f'<li>{ctx.a(u, esc(n))}</li>' for n, u in C.CITIES)
    co = C.COMPANY
    return f"""<footer class="footer">
<div class="wrap">
<div class="foot-top">
<div class="foot-brand">
{logo(ctx)}
<p>Temporary Internet Leased Line and Event WiFi, high-density WiFi, wired LAN and 4K CCTV for events across India, installed and run by our own engineers for 15+ years.</p>
</div>
<nav class="foot-cols" aria-label="Footer">
<div><h2 class="foot-h">{ctx.a(SERVICES_HUB, 'Services')}</h2><ul>{svc}</ul></div>
<div><h2 class="foot-h">{ctx.a('/scenarios', 'Event types')}</h2><ul>{types}</ul></div>
<div><h2 class="foot-h">Company</h2><ul>{comp}</ul></div>
<div><h2 class="foot-h">{ctx.a('/cities', 'Cities')}</h2><ul>{cities}<li>{ctx.a('/venues', 'Delhi NCR venues')}</li></ul></div>
</nav>
</div>
<p class="foot-iae">Free planning guides for event internet and WiFi, published by Webpix: <a href="https://internetatevents.com/">InternetAtEvents.com</a></p>
<div class="foot-legal">
<p><strong>{esc(co['legal'])}</strong></p>
<p>{esc(co['hub_label'])}: {esc(co['hub'])}</p>
<p class="muted">{esc(co['reg_label'])}: {esc(co['reg'])} · CIN: {esc(co['cin'])} · <a href="mailto:info@webpix.in">info@webpix.in</a></p>
{contact_line('muted foot-contact')}
<p class="muted">© 2026 {esc(co['legal'])}. Serving events across Delhi NCR, Mumbai, Bengaluru, Hyderabad, Pune, Chennai, Ahmedabad, Kolkata, Goa and Kochi.</p>
</div>
</div>
</footer>
"""


def scripts(ctx):
    return f'<script src="{ctx.asset("js/site.js")}?v={CSS_VER}" defer></script>\n'


# ------------------------------------------------------------------ breadcrumbs
SECTIONS = {
    'services': ('Services', SERVICES_HUB),
    'articles': ('Guides', '/guides'),
    'case-studies': ('Case studies', '/event-log'),
    'cities': ('Cities', '/cities'),
    'venues': ('Venues', '/venues'),
    'scenarios': ('Event types', '/scenarios'),
}


def crumbs_for(path, name):
    trail = [('Home', '/')]
    seg = path.strip('/').split('/')
    if len(seg) > 1 and seg[0] in SECTIONS:
        trail.append(SECTIONS[seg[0]])
    trail.append((name, path))
    return trail


def breadcrumb_html(ctx, trail):
    items = []
    for i, (n, u) in enumerate(trail):
        if i == len(trail) - 1:
            items.append(f'<li aria-current="page">{esc(n)}</li>')
        else:
            items.append(f'<li><a href="{esc(ctx.href(u))}">{esc(n)}</a></li>')
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{"".join(items)}</ol></nav>'


def breadcrumb_schema(trail):
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + ('/' if u == '/' else u)}
        for i, (n, u) in enumerate(trail)]}


def page(ctx, title, description, body, schema=(), preload_img=None, body_cls=''):
    return (head(ctx, title, description, schema, preload_img) +
            f'<body class="{body_cls}">\n' + topbar(ctx) + body + footer(ctx) + scripts(ctx) + '</body>\n</html>\n')
