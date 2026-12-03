"""One-off: merge the urgent / short-notice cluster into one live page (3 Dec 2026).

Sources (live www.webpix.in, read before the merge):
  URG /services/urgent-temporary-internet-for-event-india          (the URL that stays; its template is reused)
  SN  /services/temporary-internet-on-short-notice-india            (301 -> URG#lead-times)
  UW  /services/urgent-event-wifi-for-short-duration-india          (301 -> URG#urgent-event-wifi)
  RD  /services/rapid-deployment-event-internet-connectivity-india  (301 -> URG#tight-deadlines)

Same section plan, title, meta and H1 as the overhaul's consolidated page (newsite/urgent.py + seo_map.py),
in the live template. Only connecting sentences are new; every fact comes from the four pages.
Writes the merged page over URG and prints its outline. Does not touch the other files.
"""
import copy
import json
import re
import sys

import minify_html
from bs4 import BeautifulSoup, Tag

LIVE = '/home/claude/webpix/public'
BASE = '78cc5e4'   # last commit before the merge
SITE = 'https://www.webpix.in'
URG_PATH = '/services/urgent-temporary-internet-for-event-india'
SRC = {
    'URG': 'services/urgent-temporary-internet-for-event-india.html',
    'SN': 'services/temporary-internet-on-short-notice-india.html',
    'UW': 'services/urgent-event-wifi-for-short-duration-india.html',
    'RD': 'services/rapid-deployment-event-internet-connectivity-india.html',
}
TITLE = 'Urgent Event Internet & WiFi in India, on Short Notice'
META = ('Urgent event internet and WiFi in India: a dedicated line in 2–3 days on an existing fibre point or RF link, '
        'WiFi from our own stock and engineers on site.')
H1 = 'Urgent Event Internet and WiFi in India: What We Can Set Up in the Time You Have'
CRUMB = 'Urgent Event Internet and WiFi'
VOID = ('source', 'img', 'br', 'hr', 'input', 'wbr', 'track', 'embed', 'col', 'area', 'meta', 'link', 'param')


def parse(markup):
    """lxml applies HTML5 implied end tags (the live pages omit </p> and </li>) but nests children inside <source>;
    move those back out so the tree matches what browsers build."""
    soup = BeautifulSoup(markup, 'lxml')
    for t in soup.find_all(VOID):
        if t.contents:
            for child in reversed(list(t.contents)):
                t.insert_after(child.extract())
    return soup


def raw(key):
    # the pre-merge pages as committed (HEAD), so re-running after --write still reads the four originals
    import subprocess
    return subprocess.check_output(['git', '-C', '/home/claude/webpix', 'show', f'{BASE}:public/{SRC[key]}']).decode('utf-8')


def sections(wrap):
    out, cur = [], ('', [])
    for c in wrap.children:
        if not isinstance(c, Tag):
            continue
        if c.name == 'h2':
            out.append(cur)
            cur = (c.get_text(' ', strip=True), [])
        else:
            cur[1].append(c)
    out.append(cur)
    return {h: nodes for h, nodes in out}


def html(nodes):
    return ''.join(n.decode(formatter='html5') if isinstance(n, Tag) else str(n) for n in nodes)


def qa_pairs(nodes):
    out = []
    for n in nodes:
        if n.name == 'h3':
            out.append([n.get_text(' ', strip=True), ''])
        elif out and n.name == 'p':
            out[-1][1] += n.decode(formatter='html5')
    return out


def one(nodes, name, nth=0):
    return [n for n in nodes if n.name == name][nth]


def build():
    soups = {k: parse(raw(k)) for k in SRC}
    urg, sn, uw, rd = (sections(soups[k].select_one('article div.wrap')) for k in ('URG', 'SN', 'UW', 'RD'))

    # ---- intro (URG) + one connecting paragraph (RD) + the rapid-deployment infographic (RD)
    p1 = one(urg[''], 'p').decode(formatter='html5').replace(
        'Here is how we get a dedicated line to your event when time is tight.',
        'Here is how we get a dedicated line, and our own WiFi, to your event when time is tight.')
    assert 'and our own WiFi' in p1
    p2 = ('<p>It is easy to assume that getting internet to an event venue takes weeks. Often it does not: by coordinating with '
          'service providers, bringing our own equipment and keeping our engineers on site until the event ends, we have delivered '
          'connectivity within very short timelines.</p>')
    diagram = [n for n in rd[''] if n.name == 'div' and 'diagram' in (n.get('class') or [])]
    assert len(diagram) == 1

    # ---- lead times (SN)
    lt = sn['How much notice a temporary internet line needs']

    # ---- two or three days: SN text + URG's RF paragraph, one gallery of three RF photos, the fastest examples
    two = sn['If you have two or three days']
    rf_sec = urg['Why RF is usually the fastest route']
    figs = one(rf_sec, 'div').find_all('figure')[:1] + one(two, 'div').find_all('figure')
    assert len(figs) == 3
    gallery3 = '<div class="gallery g3">' + ''.join(f.decode(formatter='html5') for f in figs) + '</div>'
    quick = [n for n in two if n.name == 'p' and n.get_text(' ', strip=True).startswith('At some venues it is quicker still')]
    assert len(quick) == 1
    quick = quick[0].decode(formatter='html5').replace(
        'Our page on <a href="/services/rapid-deployment-event-internet-connectivity-india">rapid deployment of event internet connectivity</a> shows how we check a venue\'s availability, and our guide to',
        'Our guide to')
    assert 'rapid-deployment' not in quick, quick

    week = sn['If you have a week or more']
    tight = rd['A last-minute leased line, delivered under tight deadlines']
    steps = urg['From your message to a working line, step by step']

    # ---- urgent WiFi (UW)
    wonly = html(uw['WiFi only, or WiFi with a dedicated line'])
    old = ('our page on <a href="/services/urgent-temporary-internet-for-event-india">urgent temporary internet for events</a> '
           'explains how that works when time is short.')
    assert old in wonly
    wonly = wonly.replace(old, 'the rest of this page explains how that works when time is short.')

    two_lines = urg['When an urgent event needs two lines']
    fast = rd['What makes a fast deployment possible']
    venues = [n for n in rd['Connectivity readily available at multiple event venues across India']
              if not (n.name == 'div' and 'route-strip' in (n.get('class') or []))
              and not (n.name == 'p' and n.get_text(' ', strip=True).startswith('As a guide, these are our typical lead times'))]
    venues_html = html(venues)
    old = ('Our guide to <a href="/articles/rf-wireless-link-vs-optical-fibre-internet-for-events-india">RF wireless links and '
           'optical fibre</a> explains how we choose between the two routes.')
    assert old in venues_html
    venues_html = venues_html.replace(old, 'The lead-time table above sets out each route.')
    cannot = urg['What we cannot shortcut']
    not_change = sn['What short notice does not change']

    # ---- check your venue: SN checklist + RD form (RD's script comes along)
    send = sn['What to send us so we can confirm quickly']
    form = one(rd['How fast can we arrange connectivity at your venue?'], 'form')

    # ---- FAQ: union of the four pages, duplicates dropped
    faqs = []
    for q, a in qa_pairs(urg['Common questions']):
        if q.startswith('Do you bring the WiFi'):
            a = ('<p>Yes. The access points, controller and switches come from our own inventory; the section on '
                 '<a href="#urgent-event-wifi">urgent event WiFi</a> above covers how we size it.</p>')
        faqs.append((q, a))
    for q, a in qa_pairs(sn['Common questions']):
        if not q.startswith('Can you set up temporary internet in two or three days'):
            faqs.append((q, a))
    for d in one(rd['Frequently asked questions'], 'div').find_all('details'):
        q = d.summary.get_text(' ', strip=True)
        if not q.startswith(('How quickly can Webpix', 'Can you also set up event WiFi', 'What do you need from us')):
            faqs.append((q, d.p.decode(formatter='html5')))
    faqs += qa_pairs(uw['Common questions'])
    assert len(faqs) == 10, [q for q, _ in faqs]
    faq_html = ''.join(f'<h3>{q}</h3>{a}' for q, a in faqs)

    related = ('<p>Once you know the timing works, these pages cover the line, the WiFi and the cost in more detail:</p><ul class=rel-list>'
               '<li>A dedicated line for a single day or a short run: <a href=/services/internet-leased-line-for-short-term-india>internet leased line for short term</a>.</li>'
               '<li>How our 1:1 lines on fibre and RF work, and the bandwidth delivered: <a href=/services/dedicated-internet-bandwidth-for-events-across-india>temporary internet for events in India</a>.</li>'
               '<li>If the venue or your team already has internet: <a href=/services/managed-event-wifi-wired-lan-deployment-india>managed event WiFi and wired LAN deployment</a>.</li>'
               '<li>Line of sight, the Fresnel zone and when each route makes sense: <a href=/articles/rf-wireless-link-vs-optical-fibre-internet-for-events-india>RF wireless link vs optical fibre</a>.</li>'
               '<li>Real project sizes and the factors that move a quote: <a href=/internet-event-wifi-cctv-pricing-scoping-india>event internet and WiFi pricing</a>.</li></ul>')

    body = (
        p1 + p2 + html(diagram) +
        '<h2 id=lead-times>How much notice a temporary internet line needs</h2>' + html(lt) +
        '<h2 id=if-you-have-two-or-three-days>If you have two or three days</h2>' + one(two, 'p').decode(formatter='html5') +
        one(rf_sec, 'p').decode(formatter='html5') + gallery3 + quick +
        '<h2 id=if-you-have-a-week-or-more>If you have a week or more</h2>' + html(week) +
        '<h2 id=tight-deadlines>Three deployments under tight deadlines</h2>' + html(tight) +
        '<h2 id=from-your-message-to-a-working-line-step-by-step>From your message to a working line, step by step</h2>' + html(steps) +
        '<h2 id=urgent-event-wifi>Urgent event WiFi for a one-day or short event</h2>' + html(uw['']) +
        '<h3>What we bring, even for a single day</h3>' + html(uw['What we bring, even for a single day']) +
        '<h3>Sizing WiFi for a short, busy event</h3>' + html(uw['Sizing WiFi for a short, busy event']) +
        '<h3>WiFi only, or WiFi with a dedicated line</h3>' + wonly +
        '<h2 id=when-an-urgent-event-needs-two-lines>When an urgent event needs two lines</h2>' + html(two_lines) +
        '<h2 id=what-makes-a-fast-deployment-possible>What makes a fast deployment possible</h2>' + html(fast) +
        '<h2 id=venues-where-a-line-can-often-be-arranged-faster>Venues where a line can often be arranged faster</h2>' + venues_html +
        '<h2 id=what-we-cannot-shortcut>What we cannot shortcut</h2>' + html(cannot) + html(not_change) +
        '<h2 id=check-venue>Check your venue and dates</h2>' + html(send) + form.decode(formatter='html5') +
        '<h2 id=common-questions>Common questions</h2>' + faq_html +
        '<h2 id=related-pages>Related pages</h2>' + related
    )

    # ---- page: URG template, new head, H1, body, schema; RD's form script before </body>
    page = raw('URG')
    # RD's components (feature grid, note box, form buttons) size their icons under .rich
    assert page.count('<article class=article-body><div class=wrap>') == 1
    page = page.replace('<article class=article-body><div class=wrap>', '<article class="article-body rich"><div class=wrap>')
    a = page.index('<div class=wrap>', page.index('<article')) + len('<div class=wrap>')
    cta = page.index('<div class=cta-block>', a)
    page = page[:a] + body + page[cta:]

    old_title = 'Urgent Temporary Internet for Events in India | Webpix'
    old_desc = ('Urgent temporary internet for your event in India: send the venue and dates, we check fibre or RF feasibility, '
                'install a dedicated line and stay on site.')
    old_h1 = 'Urgent Temporary Internet for Your Event in India: How We Handle It'
    assert page.count(old_title) == 3 and page.count(old_h1) == 1
    page = page.replace(old_title, TITLE).replace(old_h1, H1)
    n = page.count(old_desc)
    assert n == 4, n          # meta, og, twitter, Service schema
    page = page.replace(old_desc, META)

    def ld(obj):
        return '<script type=application/ld+json>' + json.dumps(obj, ensure_ascii=False) + '</script>'
    faq_ld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': BeautifulSoup(a_, 'html.parser').get_text(' ', strip=True)}}
        for q, a_ in faqs]}
    blocks = re.findall(r'<script type=application/ld\+json>.*?</script>', page, re.S)
    assert len(blocks) == 3
    for b in blocks:
        obj = json.loads(b[len('<script type=application/ld+json>'):-len('</script>')])
        if obj['@type'] == 'BreadcrumbList':
            obj['itemListElement'][-1]['name'] = CRUMB
            page = page.replace(b, ld(obj))
        elif obj['@type'] == 'FAQPage':
            page = page.replace(b, ld(faq_ld))
        elif obj['@type'] == 'Service':
            obj['name'] = 'Urgent Event Internet and WiFi in India'
            obj['image'] = SITE + '/assets/img/infographics/rapid-deployment-event-internet-connectivity-india-infographic-v2-1080.png'
            obj = {k: obj[k] for k in ('@context', '@type', 'serviceType', 'name', 'url', 'description', 'image', 'provider', 'areaServed')}
            page = page.replace(b, ld(obj))

    rd_raw = raw('RD')
    script = [s for s in re.findall(r'<script>.*?</script>', rd_raw[rd_raw.index('<body'):], re.S) if 'check-form' in s]
    assert len(script) == 1
    # the minified live pages end with the menu script and omit </body></html>
    assert page.rstrip().endswith('</script>') and '</body>' not in page
    page = page.rstrip() + script[0]

    out = minify_html.minify(page, minify_js=False, minify_css=False)
    return out, faqs


if __name__ == '__main__':
    out, faqs = build()
    if '--write' in sys.argv:
        open(f'{LIVE}/{SRC["URG"]}', 'w', encoding='utf-8').write(out)
        print('written', SRC['URG'], len(out), 'bytes')
    s = BeautifulSoup(out, 'lxml')
    print('title:', s.title.string, '\nmeta:', s.find('meta', attrs={'name': 'description'})['content'], '\nh1:', s.h1.get_text(' ', strip=True))
    w = s.select_one('article div.wrap')
    for t in w.find_all(['h2', 'h3']):
        print(' ', t.name, t.get('id', ''), '|', t.get_text(' ', strip=True)[:90])
    print(len(w.get_text(' ').split()), 'words in article')
    for a_ in w.find_all('a', href=True):
        if any(k in a_['href'] for k in ('short-notice', 'urgent-event-wifi-for', 'rapid-deployment', 'urgent-temporary')):
            print('  LINK TO CLUSTER:', a_['href'], '|', a_.get_text(' ', strip=True))
