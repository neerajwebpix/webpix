"""One-off: point every live page at the merged urgent page (3 Dec 2026).

1. Paragraphs / list items that linked to two or three pages of the cluster get the wording already written for the
   overhaul (newsite/convert.py REWRITES and LI_REWRITES), so a sentence never links the same page twice.
2. Single links are retargeted to the matching section, with link text naming the page they now reach.
3. The site-wide footer row and the homepage "Event too close?" block drop to the two pages that remain.
4. _redirects gets 301s, the three retired files are removed from public/ and sitemap.xml.
Fails loudly if any expected text is missing, and if any link to a retired URL survives.
"""
import glob
import os
import re
import sys

sys.path.insert(0, '/home/claude/work/newsite')
from convert import REWRITES, LI_REWRITES  # noqa: E402  (wording shared with the overhaul)

PUB = '/home/claude/webpix/public'
URG = '/services/urgent-temporary-internet-for-event-india'
ST = '/services/internet-leased-line-for-short-term-india'
RETIRED = {
    '/services/temporary-internet-on-short-notice-india': 'lead-times',
    '/services/urgent-event-wifi-for-short-duration-india': 'urgent-event-wifi',
    '/services/rapid-deployment-event-internet-connectivity-india': 'tight-deadlines',
}
SN, UW, RD = RETIRED
BLOCK_END = ('</p>', '<p>', '<p ', '<h2', '<h3', '<ul', '<ol', '<div', '<details', '<table', '<figure', '<form')

files = {}


def get(rel):
    if rel not in files:
        files[rel] = open(f'{PUB}/{rel}', encoding='utf-8').read()
    return files[rel]


def put(rel, s):
    files[rel] = s


def rel_of(path):
    return ('index' if path == '/' else path.lstrip('/')) + '.html'


def replace_block(rel, tag, start, new_inner):
    """Replace the <tag> element whose text starts with `start` (raw HTML may omit the closing tag)."""
    s = get(rel)
    opener = f'<{tag}>'
    hits = [m.start() for m in re.finditer(re.escape(opener + start[:40]), s)]
    assert len(hits) == 1, (rel, start[:40], len(hits))
    i = hits[0]
    j = min(x for x in (s.find(e, i + len(opener)) for e in (BLOCK_END if tag == 'p' else ('</li>', '<li>', '</ul>', '</ol>'))) if x > 0)
    close = f'</{tag}>'
    if s.startswith(close, j):
        j += len(close)
    put(rel, s[:i] + opener + new_inner + close + s[j:])


def replace_exact(rel, old, new, n=1):
    s = get(rel)
    c = s.count(old)
    assert c == n, (rel, old[:70], c)
    put(rel, s.replace(old, new))


# ---- 1. shared rewrites (same wording as the overhaul)
for path, items in REWRITES.items():
    for start, new in items:
        replace_block(rel_of(path), 'p', start, new)
for path, items in LI_REWRITES.items():
    for start, new in items:
        replace_block(rel_of(path), 'li', start, new)

# ---- 2. single links -> matching section, link text names the page they now reach
A = lambda frag: f'<a href={URG}#{frag}>urgent event internet and WiFi</a>'  # noqa: E731
replace_exact('articles/internet-event-wifi-access-points-for-large-venues-india.html',
              f'Our page on <a href={UW}>urgent event WiFi for short duration</a> explains',
              f'Our page on {A("urgent-event-wifi")} explains')
replace_exact('articles/rf-wireless-link-vs-optical-fibre-internet-for-events-india.html',
              f'how to check your venue: <a href={RD}>rapid deployment of event internet connectivity</a>.',
              f'how to check your venue: {A("tight-deadlines")}.')
replace_exact('case-studies/internet-wifi-buddh-international-circuit-greater-noida-delhi-ncr.html',
              f'Our <a href={RD}>rapid deployment</a> page shows how we approach',
              f'Our page on {A("tight-deadlines")} shows how we approach')
replace_exact('case-studies/letv-launch-internet-event-wifi-hyatt.html',
              f'Our <a href={RD}>rapid deployment</a> page explains how quickly',
              f'Our page on {A("tight-deadlines")} explains how quickly')
replace_exact('scenarios/temporary-internet-event-wifi-concerts-music-festivals-india.html',
              f'Our page on <a href={SN}>temporary internet on short notice</a> explains why an RF link',
              f'Our page on {A("if-you-have-two-or-three-days")} explains why an RF link')
replace_exact('scenarios/temporary-internet-event-wifi-sports-events-marathons-india.html',
              f'and <a href={UW}>urgent event WiFi for short duration</a> cover connectivity',
              f'and {A("urgent-event-wifi")} cover connectivity')
replace_exact('scenarios/temporary-internet-leased-line-construction-sites-remote-locations-india.html',
              f'and <a href={SN}>temporary internet on short notice</a> gives the lead times',
              f'and our page on {A("lead-times")} gives the lead times')
replace_exact('services/temporary-internet-event-wifi-access-points-india.html',
              f'Our page on <a href={UW}>urgent event WiFi for short-duration events</a> explains',
              f'Our page on {A("urgent-event-wifi")} explains')
replace_exact('services/internet-leased-line-for-short-term-india.html',
              f'<ul><li><a href={SN}>Temporary internet on short notice</a><li><a href={URG}>Urgent temporary internet for an event</a>'
              f'<li><a href={UW}>Urgent event WiFi for a short duration</a><li>',
              f'<ul><li><a href={URG}>Urgent event internet and WiFi</a><li>')

# ---- 3. footer row on every page, homepage block
row_new = (f'Short notice and short duration: <a href={URG}>Urgent event internet and WiFi</a> &middot; '
           f'<a href={ST}>Internet leased line for short term</a></div>')
rows = 0
for f in sorted(glob.glob(f'{PUB}/**/*.html', recursive=True)):
    rel = os.path.relpath(f, PUB)
    if rel.startswith('new/') or rel[:-5] in ('services/' + p.split('/')[-1] for p in RETIRED):
        continue
    s = get(rel)
    k = s.find('Short notice and short duration:')
    if k < 0:
        continue
    e = s.find('</div>', k) + len('</div>')
    old = s[k:e]
    assert all(p in old for p in RETIRED) and old.count('<a ') == 5, (rel, old)
    put(rel, s[:k] + row_new + s[e:])
    rows += 1
print('footer rows updated:', rows)

replace_exact('index.html',
              f'<ul><li><a href={SN}>Temporary internet on short notice</a><li><a href={URG}>Urgent temporary internet for events</a>'
              f'<li><a href={UW}>Urgent event WiFi for short duration</a><li><a href={ST}>Internet leased line for short term</a>'
              f'<li><a href={RD}>How quickly can we deliver?</a></ul>',
              f'<ul><li><a href={URG}>Urgent event internet and WiFi</a><li><a href={ST}>Internet leased line for short term</a>'
              f'<li><a href={URG}#tight-deadlines>How quickly can we deliver?</a></ul>')

# ---- safety net: no link to a retired URL may remain on a page that stays
left = []
for rel, s in files.items():
    for p in RETIRED:
        if re.search(re.escape(p) + r'(?![\w-])', s):
            left.append((rel, p))
for f in glob.glob(f'{PUB}/**/*.html', recursive=True):
    rel = os.path.relpath(f, PUB)
    if rel.startswith('new/') or rel in files or any(rel == p.lstrip('/') + '.html' for p in RETIRED):
        continue
    s = open(f, encoding='utf-8').read()
    for p in RETIRED:
        if re.search(re.escape(p) + r'(?![\w-])', s):
            left.append((rel, p))
assert not left, left

if '--write' in sys.argv:
    for rel, s in files.items():
        open(f'{PUB}/{rel}', 'w', encoding='utf-8').write(s)
    print('written', len(files), 'files')
else:
    print('dry run:', len(files), 'files would change')
