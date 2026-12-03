"""The consolidated urgent page: content of four live pages merged into one, de-duplicated.

Sources (all live on www.webpix.in):
  URG /services/urgent-temporary-internet-for-event-india          (the URL that stays)
  SN  /services/temporary-internet-on-short-notice-india            (301 -> URG#lead-times at go-live)
  UW  /services/urgent-event-wifi-for-short-duration-india          (301 -> URG#urgent-event-wifi)
  RD  /services/rapid-deployment-event-internet-connectivity-india  (301 -> URG#tight-deadlines)
Only connecting sentences are new; every fact comes from those pages.
"""
import copy, re
from bs4 import BeautifulSoup, Tag

LIVE = '/home/claude/webpix/public'
SRC = {
    'URG': 'services/urgent-temporary-internet-for-event-india.html',
    'SN': 'services/temporary-internet-on-short-notice-india.html',
    'UW': 'services/urgent-event-wifi-for-short-duration-india.html',
    'RD': 'services/rapid-deployment-event-internet-connectivity-india.html',
}


VOID = ('source', 'img', 'br', 'hr', 'input', 'wbr', 'track', 'embed', 'col', 'area', 'meta', 'link', 'param')


def parse(markup):
    """lxml applies HTML5 implied end tags (the live pages omit </p> and </li>), but it nests children inside
    <source>; move such children back out so the tree matches what browsers build."""
    soup = BeautifulSoup(markup, 'lxml')
    for t in soup.find_all(VOID):
        if t.contents:
            for child in reversed(list(t.contents)):
                t.insert_after(child.extract())
    return soup


def load(key):
    return parse(open(f'{LIVE}/{SRC[key]}').read()).select_one('article div.wrap')


def sections(wrap):
    """[(h2 text or '', [nodes...])] in document order."""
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
    """h3 + following p(s) -> [(q, html)]"""
    out = []
    for n in nodes:
        if n.name == 'h3':
            out.append([n.get_text(' ', strip=True), ''])
        elif out and n.name == 'p':
            out[-1][1] += n.decode(formatter='html5')
    return out


def build_body():
    urg, sn, uw, rd = (sections(load(k)) for k in ('URG', 'SN', 'UW', 'RD'))

    def first(sec, name='p'):
        return [n for n in sec if n.name == name][0]

    intro_urg = urg['']
    rd_intro = rd['']
    # ---- intro
    p1 = intro_urg[0].decode(formatter='html5').replace(
        'Here is how we get a dedicated line to your event when time is tight.',
        'Here is how we get a dedicated line, and our own WiFi, to your event when time is tight.')
    p2 = ('<p>It is easy to assume that getting internet to an event venue takes weeks. Often it does not: by coordinating with '
          'service providers, bringing our own equipment and keeping our engineers on site until the event ends, we have delivered '
          'connectivity within very short timelines.</p>')
    diagram = [n for n in rd_intro if n.name == 'div' and 'diagram' in (n.get('class') or [])]

    # ---- lead times (SN)
    lt = sn['How much notice a temporary internet line needs']

    # ---- two or three days: SN text + URG's RF paragraph, one gallery with three RF photos
    two = sn['If you have two or three days']
    two_p1 = [n for n in two if n.name == 'p'][0]
    two_p2 = [n for n in two if n.name == 'p'][1]
    rf_p = [n for n in urg['Why RF is usually the fastest route'] if n.name == 'p'][0]
    urg_rf_gallery = [n for n in urg['Why RF is usually the fastest route'] if n.name == 'div'][0]
    sn_gallery = [n for n in two if n.name == 'div'][0]
    figs = urg_rf_gallery.find_all('figure')[:1] + sn_gallery.find_all('figure')
    gallery3 = '<div class="gallery g3">' + ''.join(f.decode(formatter='html5') for f in figs) + '</div>'
    letv = ('<p>At some venues it is quicker still: when we returned to Buddh International Circuit in November 2026, the call came at '
            '10:30 PM and everything, rebuilt from scratch, was up and running by the next evening, and for the LeTV launch at Hyatt '
            'Regency, Delhi, we arranged and terminated a fibre leased line within one day. Our guide to <a href="/articles/rf-wireless-link-vs-optical-fibre-internet-for-events-india">'
            'RF wireless links and optical fibre</a> compares the two routes in detail, including line of sight and the Fresnel zone.</p>')

    week = sn['If you have a week or more']

    # ---- tight deadlines (RD)
    tight = rd['A last-minute leased line, delivered under tight deadlines']

    # ---- steps (URG)
    steps = urg['From your message to a working line, step by step']

    # ---- urgent WiFi (UW)
    uw_intro = uw['']
    bring = uw['What we bring, even for a single day']
    sizing = uw['Sizing WiFi for a short, busy event']
    wonly = uw['WiFi only, or WiFi with a dedicated line']
    wonly_html = html(wonly).replace(
        'our page on <a href="/services/urgent-temporary-internet-for-event-india">urgent temporary internet for events</a> explains how that works when time is short.',
        'the rest of this page explains how that works when time is short.')

    # ---- two lines (URG), fast deployment (RD), venues (RD), cannot shortcut (URG + SN)
    two_lines = urg['When an urgent event needs two lines']
    fast = rd['What makes a fast deployment possible']
    venues = rd['Connectivity readily available at multiple event venues across India']
    venues = [n for n in venues if not (n.name == 'div' and 'route-strip' in (n.get('class') or []))
              and not (n.name == 'p' and n.get_text(' ', strip=True).startswith('As a guide, these are our typical lead times'))]
    venues_html = html(venues).replace(
        'Our guide to <a href="/articles/rf-wireless-link-vs-optical-fibre-internet-for-events-india">RF wireless links and optical fibre</a> explains how we choose between the two routes.',
        'The lead-time table above sets out each route.')
    cannot = urg['What we cannot shortcut']
    not_change = sn['What short notice does not change']

    # ---- check your venue: SN list + RD form
    send = sn['What to send us so we can confirm quickly']
    form = [n for n in rd['How fast can we arrange connectivity at your venue?'] if n.name == 'form'][0]
    form = copy.copy(form)
    form['data-brief'] = 'Hello Webpix, please check internet connectivity availability for my event.'
    form['data-subject'] = 'Quick quote: event internet connectivity'
    labels = {'cf-venue': 'Venue and city', 'cf-dates': 'Event dates', 'cf-bw': 'Required bandwidth',
              'cf-people': 'Expected attendees', 'cf-needs': 'Requirements'}
    for fid, lab in labels.items():
        el = form.find(id=fid)
        el['data-k'] = fid
        el['data-label'] = lab
    mail = form.find(id='cf-mail')
    mail['data-mail'] = ''
    hid = form.find(id='cf-text')
    hid['value'] = 'Hello Webpix, please check internet connectivity availability for my event.'

    # ---- FAQ: union of the four pages, duplicates dropped
    faqs = []
    for q, a in qa_pairs(urg['Common questions']):
        if q.startswith('Do you bring the WiFi'):
            a = ('<p>Yes. The access points, controller and switches come from our own inventory; the section on '
                 '<a href="#urgent-event-wifi">urgent event WiFi</a> above covers how we size it.</p>')
        faqs.append((q, a))
    for q, a in qa_pairs(sn['Common questions']):
        if q.startswith('Can you set up temporary internet in two or three days'):
            continue
        faqs.append((q, a))
    for d in [n for n in rd['Frequently asked questions'] if n.name == 'div'][0].find_all('details'):
        q = d.summary.get_text(' ', strip=True)
        if q.startswith(('How quickly can Webpix', 'Can you also set up event WiFi', 'What do you need from us')):
            continue
        faqs.append((q, d.p.decode(formatter='html5')))
    for q, a in qa_pairs(uw['Common questions']):
        faqs.append((q, a))
    faq_html = ''.join(f'<h3>{q}</h3>{a}' for q, a in faqs)

    related = ('<p>Once the timing works, these pages cover the line, the WiFi and the cost in more detail:</p><ul>'
               '<li><a href="/services/internet-leased-line-for-short-term-india">Internet leased line for the short term</a></li>'
               '<li><a href="/services/dedicated-internet-bandwidth-for-events-across-india">Temporary internet for events in India</a></li>'
               '<li><a href="/services/managed-event-wifi-wired-lan-deployment-india">Managed event WiFi and wired LAN deployment</a></li>'
               '<li><a href="/articles/rf-wireless-link-vs-optical-fibre-internet-for-events-india">RF wireless link vs optical fibre</a></li>'
               '<li><a href="/internet-event-wifi-cctv-pricing-scoping-india">Event internet and WiFi pricing</a></li></ul>')

    body = (
        p1 + p2 + html(diagram) +
        '<h2 id="lead-times">How much notice a temporary internet line needs</h2>' + html(lt) +
        '<h2>If you have two or three days</h2>' + two_p1.decode(formatter='html5') + rf_p.decode(formatter='html5') + gallery3 + letv +
        '<h2>If you have a week or more</h2>' + html(week) +
        '<h2 id="tight-deadlines">Three deployments under tight deadlines</h2>' + html(tight) +
        '<h2>From your message to a working line, step by step</h2>' + html(steps) +
        '<h2 id="urgent-event-wifi">Urgent event WiFi for a one-day or short event</h2>' + html(uw_intro) +
        '<h3>What we bring, even for a single day</h3>' + html(bring) +
        '<h3>Sizing WiFi for a short, busy event</h3>' + html(sizing) +
        '<h3>WiFi only, or WiFi with a dedicated line</h3>' + wonly_html +
        '<h2>When an urgent event needs two lines</h2>' + html(two_lines) +
        '<h2>What makes a fast deployment possible</h2>' + html(fast) +
        '<h2>Venues where a line can often be arranged faster</h2>' + venues_html +
        '<h2>What we cannot shortcut</h2>' + html(cannot) + html(not_change) +
        '<h2 id="check-venue">Check your venue and dates</h2>' + html(send) + form.decode(formatter='html5') +
        '<h2>Common questions</h2>' + faq_html +
        '<h2>Related pages</h2>' + related
    )
    return body, faqs


if __name__ == '__main__':
    body, faqs = build_body()
    s = BeautifulSoup(body, 'html.parser')
    for t in s.find_all(['h2', 'h3']):
        print(t.name, t.get_text(' ', strip=True))
    print(len(s.get_text(' ').split()), 'words')
    for a in s.find_all('a', href=True):
        if 'short-notice' in a['href'] or 'urgent-event-wifi-for' in a['href'] or 'rapid-deployment' in a['href'] or 'urgent-temporary' in a['href']:
            print('LINK', a['href'], a.get_text(' ', strip=True))
