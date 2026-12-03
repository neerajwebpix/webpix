"""Content audit of the /new site: thin pages, template (repeated) text, near-duplicates, competing titles.

Main content = <main> minus the site chrome that repeats by design: the end-of-page CTA band, sidebar,
mobile TOC, breadcrumbs. Everything else (hero, body, FAQs, related lists) counts, because that is what
Google sees as the page's own content.
"""
import collections
import csv
import glob
import itertools
import json
import os
import re

from bs4 import BeautifulSoup

ROOT = '/home/claude/webpix/public/new'
STOP = set('a an and are as at be by for from has have in into is it its of on or our that the their this to was we were with you your'.split())


def page_path(f):
    rel = os.path.relpath(f, ROOT)[:-5]
    return '/' if rel == 'index' else '/' + rel


pages = {}
for f in sorted(glob.glob(f'{ROOT}/**/*.html', recursive=True)):
    path = page_path(f)
    if path in ('/404',):
        continue
    s = BeautifulSoup(open(f, encoding='utf-8').read(), 'lxml')
    robots = s.find('meta', attrs={'name': 'robots'})
    main = s.find('main')
    for sel in ('.cta-band', '.side', '.toc-m', '.crumbs', 'script', 'style', 'form'):
        for el in main.select(sel):
            el.decompose()
    text = main.get_text(' ', strip=True)
    words = re.findall(r"[a-z0-9]+(?:['’][a-z]+)?", text.lower())
    links_out = [a['href'] for a in s.find('main').find_all('a', href=True)] if s.find('main') else []
    pages[path] = {
        'title': s.title.get_text(strip=True) if s.title else '',
        'h1': s.h1.get_text(' ', strip=True) if s.h1 else '',
        'desc': (s.find('meta', attrs={'name': 'description'}) or {}).get('content', ''),
        'words': words,
        'n': len(words),
    }


def shingles(ws, k=6):
    return {' '.join(ws[i:i + k]) for i in range(len(ws) - k + 1)}


S = {p: shingles(d['words']) for p, d in pages.items()}
df = collections.Counter(sh for p in S for sh in S[p])           # in how many pages each shingle appears

# inbound internal links (whole page, incl. nav/footer) and in-content links (main only)
inbound = collections.Counter()
inbound_body = collections.Counter()
for f in glob.glob(f'{ROOT}/**/*.html', recursive=True):
    src = page_path(f)
    s = BeautifulSoup(open(f, encoding='utf-8').read(), 'lxml')
    seen, seen_b = set(), set()
    for a in s.find_all('a', href=True):
        h = a['href'].split('#')[0]
        if h.startswith('/new'):
            t = h[4:] or '/'
            if t != src:
                seen.add(t)
    m = s.find('main')
    if m:
        for el in m.select('.cta-band,.side'):
            el.decompose()
        for a in m.find_all('a', href=True):
            h = a['href'].split('#')[0]
            if h.startswith('/new'):
                t = h[4:] or '/'
                if t != src:
                    seen_b.add(t)
    for t in seen:
        inbound[t] += 1
    for t in seen_b:
        inbound_body[t] += 1

rows = []
for p, d in pages.items():
    sh = S[p]
    unique = sum(1 for x in sh if df[x] == 1)
    template = sum(1 for x in sh if df[x] >= 4)          # wording shared with 3+ other pages
    rows.append({
        'path': p, 'section': p.strip('/').split('/')[0] if '/' in p.strip('/') else '(top)',
        'words': d['n'], 'unique_pct': round(100 * unique / max(1, len(sh))), 'template_pct': round(100 * template / max(1, len(sh))),
        'inbound_pages': inbound[p], 'inbound_in_text': inbound_body[p], 'title': d['title'], 'h1': d['h1'],
    })
rows.sort(key=lambda r: (r['section'], r['words']))

# near-duplicate pairs: share of the smaller page's wording found in the other
pairs = []
for a, b in itertools.combinations(pages, 2):
    inter = len(S[a] & S[b])
    if not inter:
        continue
    small = min(len(S[a]), len(S[b]))
    c = inter / max(1, small)
    if c >= 0.12:
        pairs.append((round(100 * c), a, b, inter))
pairs.sort(reverse=True)


# competing titles: same leading keyword phrase / heavy word overlap (ignoring stop words and brand)
def kw(t):
    t = re.sub(r'\|.*$', '', t.lower()).replace('&', ' and ')
    return {w for w in re.findall(r'[a-z0-9]+', t) if w not in STOP and w not in ('webpix', 'india')}


tpairs = []
for a, b in itertools.combinations(pages, 2):
    ka, kb = kw(pages[a]['title']), kw(pages[b]['title'])
    if not ka or not kb:
        continue
    j = len(ka & kb) / len(ka | kb)
    if j >= 0.5:
        tpairs.append((round(100 * j), a, b))
tpairs.sort(reverse=True)

json.dump({'rows': rows, 'pairs': pairs, 'tpairs': tpairs}, open('/tmp/content_audit.json', 'w'), indent=1)
with open('/home/claude/work/content-audit.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)

print(f'{len(rows)} pages (404 excluded)')
print('\nby section: pages / median words / min words')
by = collections.defaultdict(list)
for r in rows:
    by[r['section']].append(r['words'])
for sec, ws in sorted(by.items()):
    ws.sort()
    print(f'  {sec:14s} {len(ws):3d}  median {ws[len(ws) // 2]:5d}  min {ws[0]:5d}')
print('\nthinnest pages (main content words, % unique wording, % template wording, pages linking in, links from body text):')
for r in sorted(rows, key=lambda r: r['words'])[:25]:
    print(f"  {r['words']:5d}w  uniq {r['unique_pct']:3d}%  tmpl {r['template_pct']:3d}%  in {r['inbound_pages']:3d}/{r['inbound_in_text']:3d}  {r['path']}")
print('\nmost template-heavy pages:')
for r in sorted(rows, key=lambda r: -r['template_pct'])[:12]:
    print(f"  tmpl {r['template_pct']:3d}%  uniq {r['unique_pct']:3d}%  {r['words']:5d}w  {r['path']}")
print('\nnear-duplicate pairs (>=12% of the smaller page shared):')
for c, a, b, n in pairs[:30]:
    print(f'  {c:3d}%  ({n} shingles)  {a}  <->  {b}')
print('\ntitle pairs with >=50% keyword overlap:')
for j, a, b in tpairs[:40]:
    print(f"  {j:3d}%  {pages[a]['title']}\n        {pages[b]['title']}")
