"""The consolidated urgent page for the overhaul.

Since 3 Dec 2026 the merge is live: www.webpix.in/services/urgent-temporary-internet-for-event-india carries the content
of the three retired pages, which now 301 to its sections:
  /services/temporary-internet-on-short-notice-india            -> #lead-times
  /services/urgent-event-wifi-for-short-duration-india          -> #urgent-event-wifi
  /services/rapid-deployment-event-internet-connectivity-india  -> #tight-deadlines
(The live page was assembled by work/live-merge/merge_urgent.py, with the section plan this module used to build here.)
The overhaul takes that body as it is, minus the live CTA box and back link (convert.py builds its own CTA band from the
box), and adds the data attributes the new site's form script reads.
"""
from bs4 import BeautifulSoup, Tag

import os
LIVE = os.environ.get('WEBPIX_LIVE', '/home/claude/webpix/public')
SRC = 'services/urgent-temporary-internet-for-event-india.html'
VOID = ('source', 'img', 'br', 'hr', 'input', 'wbr', 'track', 'embed', 'col', 'area', 'meta', 'link', 'param')
FORM_TEXT = 'Hello Webpix, please check internet connectivity availability for my event.'
LABELS = {'cf-venue': 'Venue and city', 'cf-dates': 'Event dates', 'cf-bw': 'Required bandwidth',
          'cf-people': 'Expected attendees', 'cf-needs': 'Requirements'}


def parse(markup):
    """lxml applies HTML5 implied end tags (the live pages omit </p> and </li>), but it nests children inside
    <source>; move such children back out so the tree matches what browsers build."""
    soup = BeautifulSoup(markup, 'lxml')
    for t in soup.find_all(VOID):
        if t.contents:
            for child in reversed(list(t.contents)):
                t.insert_after(child.extract())
    return soup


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
    wrap = parse(open(f'{LIVE}/{SRC}', encoding='utf-8').read()).select_one('article div.wrap')
    for el in wrap.select('div.cta-block, a.back-link'):
        el.decompose()

    form = wrap.find('form', id='check-form')
    form['data-brief'] = FORM_TEXT
    form['data-subject'] = 'Quick quote: event internet connectivity'
    for fid, lab in LABELS.items():
        el = form.find(id=fid)
        el['data-k'] = fid
        el['data-label'] = lab
    form.find(id='cf-mail')['data-mail'] = ''
    form.find(id='cf-text')['value'] = FORM_TEXT

    faq_nodes = []
    for sib in wrap.find('h2', id='common-questions').find_next_siblings():
        if sib.name == 'h2':
            break
        faq_nodes.append(sib)
    faqs = qa_pairs(faq_nodes)
    assert len(faqs) >= 8, len(faqs)

    body = ''.join(c.decode(formatter='html5') if isinstance(c, Tag) else str(c) for c in wrap.children)
    return body, faqs


if __name__ == '__main__':
    body, faqs = build_body()
    s = BeautifulSoup(body, 'html.parser')
    for t in s.find_all(['h2', 'h3']):
        print(t.name, t.get('id', ''), t.get_text(' ', strip=True))
    print(len(s.get_text(' ').split()), 'words,', len(faqs), 'FAQs')
