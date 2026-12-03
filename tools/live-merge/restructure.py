"""Content restructure, December 2026 (branch restructure-2026-12, worktree /home/claude/webpix-rs).

Thin pages folded into stronger ones:
  * 19 short case studies (86-192 words, the same facts as their event-log entries) become anchored, fuller
    entries in /event-log, with their photos. Buddh International Circuit and IFFCO Paradeep keep their pages.
  * /about/...portfolio, /about/...industries-served and /clients join /about/...infrastructure-experience-india
    as sections (#portfolio, #industries, #clients).
Every link is retargeted, the 22 URLs 301 to their new home (_redirects), and the sitemap drops them.
Facts: only what the event log, the case-study pages and the owner's verified notes already say.
"""
import glob
import json
import os
import re
import sys

from bs4 import BeautifulSoup

PUB = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('-') else '/home/claude/webpix-rs/public'
SITE = 'https://www.webpix.in'
EL = '/event-log'
AB = '/about/internet-event-wifi-cctv-infrastructure-experience-india'
BIC = '/case-studies/internet-wifi-buddh-international-circuit-greater-noida-delhi-ncr'

CASES = {   # removed case study slug -> (event-log anchor, entry text)
    'internet-wifi-indian-racing-league-chennai-hyderabad': ('indian-racing-league-chennai-hyderabad',
        'Across 2022 and 2023 the Indian Racing League ran as a six-day multi-city event, and Chennai and Hyderabad each needed '
        'their own deployment built to the same standard: 100 Mbps of dedicated bandwidth with complete WiFi and LAN infrastructure. '
        f'The series later moved to Delhi NCR, where we connected both of its 2026 events at <a href={BIC}>Buddh International Circuit</a>.'),
    'royal-enfield-rider-mania-event-wifi-goa': ('royal-enfield-rider-mania',
        'Rider Mania brings thousands of attendees to an open-air ground at Hilltop, Vagator, in Goa, with no fixed infrastructure '
        'to rely on, so coverage has to be planned across the whole ground rather than a single hall. We delivered it three times, '
        'with dedicated bandwidth and a full LAN and WiFi setup each year, on our '
        '<a href=/services/temporary-internet-event-wifi-access-points-india>outdoor event WiFi access points</a>.'),
    'iffco-sadan-elections-4k-cctv-delhi': ('iffco-sadan-elections',
        "For IFFCO's internal elections at IFFCO Sadan, its headquarters in Saket, Delhi, held in both 2024 and 2025, we deployed "
        '20 Ultra HD CCTV cameras for comprehensive coverage of the proceedings. Camera counts, NVR storage and on-site support are '
        'explained on our <a href=/services/4k-cctv-surveillance-for-events-across-india>4K CCTV surveillance page</a>.'),
    'google-for-india-internet-event-wifi-delhi': ('google-for-india',
        'For Google for India we built a complete WiFi and LAN network across Hyatt Regency and Jawaharlal Nehru Stadium in Delhi, '
        "with 850 Mbps of dedicated bandwidth for 1,200 attendees and the event's live streaming."),
    'youtube-brandcast-internet-event-wifi-nsci-dome-mumbai': ('youtube-brandcast',
        'YouTube Brandcast at NSCI Dome, Mumbai, in April 2019 was a high-profile media event that needed high-throughput, redundant '
        'connectivity: we ran two dedicated 400 Mbps lines in parallel, with full WiFi and LAN networking for the venue.'),
    'vivo-mobile-launch-internet-event-wifi': ('vivo-mobile-launch',
        'On 7 August 2019 we delivered 100 Mbps of internet bandwidth and a complete WiFi setup for the launch of Vivo Mobile, '
        'sized for a focused, single-venue launch.'),
    'thermo-fisher-internet-event-wifi-leonia-holistic-destination-hyderabad': ('thermo-fisher-hyderabad',
        "For Thermo Fisher Scientific's India Annual Leadership Meeting at Leonia Holistic Destination, Hyderabad, in February 2019, "
        'we delivered two dedicated 200 Mbps internet lines with WiFi and networking for approximately 900 employees.'),
    'novartis-multi-city-internet-event-wifi-india': ('novartis-multi-city',
        'In July 2018 we delivered two dedicated 400 Mbps internet lines in every city of a multi-city Novartis event, with the same '
        'WiFi and networking setup at each stop.'),
    'hotstar-ipl-2018-internet-event-wifi-3-cities': ('hotstar-ipl-2018',
        'During IPL 2018 we ran internet and WiFi for Hotstar at seven locations across three cities at the same time, with '
        'consistent connectivity at every site.'),
    'auto-expo-2018-maruti-event-wifi': ('auto-expo-2018-maruti',
        'We handled the complete WiFi setup for Maruti at Auto Expo 2018, built for an exhibition floor where hundreds of visitor '
        "devices compete for signal around a single brand's stand. It continued our work with Maruti, from Auto Expo 2014 to the "
        '<a href=#maruti-ignis-launch>Ignis launch for 7,000 visitors</a> in January 2017.'),
    'auto-expo-2014-2016-internet-event-wifi-greater-noida': ('auto-expo-2014-2016',
        'At Auto Expo 2014 and 2016 in Greater Noida, we were one of only two service providers on site, alongside TATA, delivering '
        '100 Mbps of dedicated internet bandwidth with WiFi and LAN setup to Maruti, Toyota and Honda.'),
    'enterprise-internet-event-wifi-case-studies-india': ('recurring-clients-2014-2018',
        'Between 2014 and 2018 the same brands kept coming back, among them Auto Expo exhibitors, Hotstar, Coca-Cola, IBM, LeTV and '
        'Novartis, with bandwidth, WiFi and LAN deployments across Greater Noida, Gurgaon and other Delhi NCR, Mumbai and Bangalore '
        'locations. Our in-house engineering team worked on every job, to the same standard each time.'),
    'google-developer-days-internet-event-wifi-biec-bangalore': ('google-developer-days',
        'Google Developer Days at BIEC, Bangalore, on 1 and 2 December 2017, drew 5,000+ attendees and needed connectivity that could '
        'not go down. We pulled 2.7 Gbps from three ISPs and installed more than 50 Ruckus access points, Cyberoam firewalls in high '
        'availability and all the passive fibre and CAT-5 cabling, as part of our '
        '<a href=/services/temporary-internet-event-wifi-network-design-india>event network design</a>.'),
    'amazon-fire-tv-stick-launch-internet-event-wifi-delhi': ('amazon-fire-tv-stick-launch',
        "Amazon's Fire TV Stick launch in Delhi, in April 2017, needed dependable internet for press uploads and live product demos: "
        'we delivered two dedicated 500 Mbps lines with a complete WiFi and network setup for the event.'),
    'maruti-ignis-launch-internet-event-wifi-ig-indoor-stadium-delhi': ('maruti-ignis-launch',
        'For the Maruti Ignis launch at IG Indoor Stadium, Delhi, in January 2017, we delivered two dedicated 150 Mbps lines and WiFi '
        'across the entire stadium for 7,000 visitors, with a LAN for Ethernet connections to the event team, the live Twitter walls '
        'and other on-site systems. The event also called for live webcasting and full video production, built on the same network.'),
    'ibm-global-think-forum-india-internet-event-wifi-leela-ambience-gurgaon': ('ibm-global-think-forum',
        "For IBM's Global Think Forum India at The Leela Ambience, Gurgaon, one of IBM's most significant events, we delivered two "
        "dedicated 100 Mbps lines with WiFi and LAN covering the hotel's entire first floor. Dignitaries including Sunil Bharti Mittal attended."),
    'gsma-mobile-360-india-internet-event-wifi-leela-ambience-gurgaon': ('gsma-mobile-360-india',
        'For GSMA Mobile 360 India at The Leela Ambience, Gurgaon, from 24 to 26 October 2016, we delivered 80 Mbps of 1:1 dedicated '
        'internet from two ISPs, with the complete WiFi and LAN setup for the summit.'),
    'letv-launch-internet-event-wifi-hyatt': ('letv-launch-hyatt-regency',
        'For a LeTV launch at Hyatt Regency, Delhi, we arranged a 250 Mbps dedicated line over optical fibre with the service provider, '
        'terminated it at the hotel and completed the deployment, with WiFi and LAN, within one day. Our '
        '<a href=/venues/temporary-internet-leased-line-event-wifi-hyatt-regency-delhi>Hyatt Regency Delhi venue guide</a> covers the hotel itself.'),
    'coca-cola-internet-event-wifi-gurgaon': ('coca-cola-gurgaon',
        'For a Coca-Cola event in Gurgaon we delivered a 500 Mbps dedicated link and managed the complete WiFi and LAN setup, so the '
        'event never competed with other tenants for bandwidth.'),
}
ABOUT = {
    '/clients': AB + '#clients',
    '/about/internet-event-wifi-cctv-portfolio-india': AB + '#portfolio',
    '/about/internet-event-wifi-cctv-industries-served-india': AB + '#industries',
}
TARGET = {f'/case-studies/{s}': f'{EL}#{a}' for s, (a, _) in CASES.items()}
TARGET.update(ABOUT)


def read(rel):
    return open(f'{PUB}/{rel}', encoding='utf-8').read()


def write(rel, s):
    open(f'{PUB}/{rel}', 'w', encoding='utf-8').write(s)


def must(s, old, new, n=1):
    c = s.count(old)
    assert c == n, (old[:80], c)
    return s.replace(old, new)


def galleries(slug):
    """The case study's own photo gallery (not its infographic), as it is on the page."""
    s = read(f'case-studies/{slug}.html')
    out = []
    for m in re.finditer(r'<div class="?gallery[^>]*>.*?</figure></div>', s, re.S):
        out.append(m.group(0))
    return ''.join(out)


# ---------------------------------------------------------------- 1. event log: the case studies themselves
def event_log():
    s = read('event-log.html')
    for slug, (anchor, text) in CASES.items():
        m = re.search(r'<div class=entry><div class=date>([^<]*)</div><div class=client><a href=/case-studies/' + re.escape(slug)
                      + r'>([^<]*)</a></div><div class=detail>([^<]*)</div></div>', s)
        assert m, slug
        date, label = m.group(1), m.group(2)
        new = (f'<div class=entry id={anchor}><div class=date>{date}</div><div class=client>{label}</div>'
               f'<div class=detail><p>{text}</p>{galleries(slug)}</div></div>')
        s = s[:m.start()] + new + s[m.end():]
    # intro: every entry is now the case study
    s = must(s, '<p>Every entry below links to the full case study - real bandwidth figures, real venues, real outcomes. Browse by client name or date, '
                'or see the brands themselves on the <a href=/clients>clients page</a>.',
             '<p>Each entry below is a case study: real bandwidth figures, real venues, real outcomes, with photos where we have them. '
             f'Two have their own pages with more detail: the <a href={BIC}>Indian Racing League at Buddh International Circuit</a> and '
             '<a href=/case-studies/iffco-paradeep-virtual-plant-visit-roaming-wifi-odisha>IFFCO\'s virtual plant visits</a>. '
             f'The brands themselves are on our <a href={AB}#clients>About page</a>.')
    old_title = re.search(r'<title>(.*?)</title>', s).group(1)
    title = 'Event Internet & WiFi Case Studies and Deployment Log'
    s = s.replace(old_title, title)
    s = must(s, '<h1>Temporary Internet Leased Line and Event WiFi and CCTV Event Log: A Decade of Deployments</h1>',
             '<h1>Case Studies and Deployment Log: Temporary Internet Leased Line, Event WiFi and CCTV</h1>')
    soup = BeautifulSoup(s, 'lxml')
    old_desc = soup.find('meta', attrs={'name': 'description'})['content']
    new_desc = ('Dated case studies of Webpix work across India: temporary internet leased lines, event WiFi and 4K CCTV for '
                'conferences, launches, plants and motorsport.')
    s = s.replace(old_desc, new_desc)
    write('event-log.html', s)
    return title, old_title


# ---------------------------------------------------------------- 2. one About page
def about():
    s = read(f'{AB[1:]}.html')
    parts = {}
    for key, rel in (('exp', f'{AB[1:]}.html'), ('ind', 'about/internet-event-wifi-cctv-industries-served-india.html'),
                     ('port', 'about/internet-event-wifi-cctv-portfolio-india.html'), ('cli', 'clients.html')):
        w = BeautifulSoup(read(rel), 'lxml').select_one('article div.wrap')
        parts[key] = [c for c in w.find_all(recursive=False)]

    def ps(key):
        return [c.decode(formatter='html5') for c in parts[key] if c.name == 'p']

    exp, ind, port, cli = ps('exp'), ps('ind'), ps('port'), ps('cli')
    assert len(exp) == 2 and len(ind) == 2 and len(port) == 2 and len(cli) == 1, (len(exp), len(ind), len(port), len(cli))
    diagram = [c.decode(formatter='html5') for c in parts['exp'] if c.name == 'div' and 'diagram' in (c.get('class') or [])]
    logos = [c.decode(formatter='html5') for c in parts['cli'] if c.name == 'div' and 'client-tags' in (c.get('class') or [])]
    assert len(diagram) == 1 and len(logos) == 1
    cli_p = cli[0].replace('see the <a href="/event-log">full event log</a> for the specific projects behind these names.',
                           'our <a href="/event-log">case studies</a> describe the projects behind these names.')
    assert cli_p != cli[0], cli[0]
    body = (exp[0] + diagram[0] + exp[1]
            + '<h2 id=industries>Industries we serve</h2>' + ind[0]
            + ind[1].replace('</p>', '') + ' Our <a href=/scenarios>event type guides</a> show how we approach each kind of event.</p>'
            + '<h2 id=portfolio>Portfolio highlights</h2>' + port[0] + port[1]
            + '<p>Each of these is written up in our <a href=/event-log>case studies and deployment log</a>, with the bandwidth, the venue and photos.</p>'
            + '<h2 id=clients>Clients</h2>' + cli_p + logos[0])
    a = s.index('<article class=article-body><div class=wrap>') + len('<article class=article-body><div class=wrap>')
    c = s.index('<div class=cta-block>', a)
    s = s[:a] + body + s[c:]
    title = 'About Webpix: 15+ Years of Event Internet, WiFi & CCTV'
    old_title = re.search(r'<title>(.*?)</title>', s).group(1)
    s = s.replace(old_title, title)
    h1 = re.search(r'<h1>(.*?)</h1>', s).group(1)
    s = s.replace(f'<h1>{h1}</h1>', '<h1>About Webpix: 15+ Years of Temporary Internet Leased Line, Event WiFi and CCTV in India</h1>')
    soup = BeautifulSoup(s, 'lxml')
    old_desc = soup.find('meta', attrs={'name': 'description'})['content']
    s = s.replace(old_desc, 'Webpix has built temporary internet leased lines, event WiFi and CCTV for events across India for 15+ years: sectors, portfolio and clients.')
    # breadcrumb label in JSON-LD
    for b in re.findall(r'<script type=application/ld\+json>(.*?)</script>', s, re.S):
        obj = json.loads(b)
        if obj.get('@type') == 'BreadcrumbList':
            obj['itemListElement'][-1]['name'] = 'About Webpix'
            s = s.replace(b, json.dumps(obj, ensure_ascii=False))
    write(f'{AB[1:]}.html', s)


# ---------------------------------------------------------------- 3. links everywhere
HREF = re.compile(r'href=(["\']?)(/(?:case-studies|clients|about)[^"\'\s>#]*)(#[\w-]+)?\1(?=[\s>])')


def retarget(s):
    def sub(m):
        q, base, frag = m.group(1), m.group(2), m.group(3)
        if base not in TARGET:
            return m.group(0)
        return f'href={q}{TARGET[base]}{q}'
    return HREF.sub(sub, s)


def all_pages():
    for f in sorted(glob.glob(f'{PUB}/**/*.html', recursive=True)):
        rel = os.path.relpath(f, PUB)
        if rel.startswith('new/'):
            continue
        yield rel


def main():
    removed = [f'case-studies/{s}.html' for s in CASES] + [p.lstrip('/') + '.html' for p in ABOUT]
    for r in removed:
        assert os.path.isfile(f'{PUB}/{r}'), r
    event_log()
    about()
    changed = 0
    for rel in all_pages():
        if rel in removed:
            continue
        s = read(rel)
        n = retarget(s)
        if rel == 'event-log.html':
            n = n.replace(f'href={EL}#', 'href=#')          # same-page anchors
        if n != s:
            write(rel, n)
            changed += 1
    print('pages with retargeted links:', changed)
    for r in removed:
        os.remove(f'{PUB}/{r}')
    # redirects
    lines = ['# 3 Dec 2026: short case studies folded into the event log; About, Portfolio, Industries and Clients joined into one About page']
    for old, new in TARGET.items():
        lines.append(f'{old} {new} 301')
    with open(f'{PUB}/_redirects', 'a', encoding='utf-8') as fh:
        fh.write('\n'.join(lines) + '\n')
    # sitemap
    sm = read('sitemap.xml')
    for old in TARGET:
        m = re.search(r'<url><loc>' + re.escape(SITE + old) + r'</loc>.*?</url>\n?', sm, re.S)
        assert m, old
        sm = sm.replace(m.group(0), '', 1)
    for page in (EL, AB):
        m = re.search(r'(<url><loc>' + re.escape(SITE + page) + r'</loc><lastmod>)([^<]+)(</lastmod>)', sm)
        assert m, page
        sm = sm.replace(m.group(0), m.group(1) + '2026-12-03' + m.group(3))
    write('sitemap.xml', sm)
    # leftovers
    left = []
    for rel in all_pages():
        s = read(rel)
        for old in TARGET:
            if re.search(r'href=["\']?' + re.escape(old) + r'(?=["\'\s>#])', s):
                left.append((rel, old))
    assert not left, left[:10]
    print('removed', len(removed), 'pages; redirects', len(TARGET))


if __name__ == '__main__':
    main()
