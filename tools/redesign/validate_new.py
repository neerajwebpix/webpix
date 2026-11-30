"""Validate the built site with a real parser (BeautifulSoup + lxml).
usage: validate_new.py preview|prod"""
import os, re, sys, json, collections
from urllib.parse import urlparse, unquote
from bs4 import BeautifulSoup

MODE = sys.argv[1] if len(sys.argv) > 1 else 'preview'
PUBLIC = '/home/claude/webpix/public'
ROOT = PUBLIC + '/new' if MODE == 'preview' else '/home/claude/work/newsite/out-prod'
BASE = '/new' if MODE == 'preview' else ''

errors, warns = [], []
pages = {}
for dp, dn, fn in os.walk(ROOT):
    dn[:] = [d for d in dn if d != 'assets']
    for f in fn:
        if f.endswith('.html'):
            full = os.path.join(dp, f)
            rel = os.path.relpath(full, ROOT)
            url = BASE + '/' + ('' if rel == 'index.html' else rel[:-5])
            pages[url] = full


def resolve(u):
    """root-relative URL -> file path or None"""
    p = unquote(u.split('#')[0].split('?')[0])
    if MODE == 'preview':
        if p.startswith('/new/assets/') or p.startswith('/assets/') or p in ('/favicon.ico', '/favicon.svg', '/apple-touch-icon.png', '/site.webmanifest'):
            f = PUBLIC + p
            return f if os.path.isfile(f) else None
    else:
        if p.startswith('/assets/') and os.path.isfile(ROOT + p):
            return ROOT + p
        if p.startswith('/assets/') or p in ('/favicon.ico', '/favicon.svg', '/apple-touch-icon.png', '/site.webmanifest'):
            f = PUBLIC + p
            return f if os.path.isfile(f) else None
    key = p.rstrip('/') if p not in ('/', BASE + '/') else (BASE + '/' if BASE else '/')
    if key == BASE:
        key = BASE + '/'
    for cand in (key, key + '/'):
        if cand in pages:
            return pages[cand]
    if (BASE + '/') == key and (BASE + '/') in pages:
        return pages[BASE + '/']
    return None


ids_cache = {}


def ids_of(file):
    if file not in ids_cache:
        b = BeautifulSoup(open(file).read(), 'lxml')
        ids_cache[file] = {t['id'] for t in b.find_all(id=True)}
    return ids_cache[file]


titles, metas = collections.defaultdict(list), collections.defaultdict(list)
for url, file in sorted(pages.items()):
    raw = open(file).read()
    b = BeautifulSoup(raw, 'lxml')
    h1 = b.find_all('h1')
    if len(h1) != 1:
        errors.append(f'{url}: {len(h1)} h1')
    t = b.title.get_text() if b.title else ''
    d = b.find('meta', attrs={'name': 'description'})
    d = d['content'] if d else ''
    titles[t].append(url); metas[d].append(url)
    if not t or len(t) > 60:
        warns.append(f'{url}: title length {len(t)}')
    if not url.endswith('/404') and not (120 <= len(d) <= 160):
        warns.append(f'{url}: meta length {len(d)}')
    robots = b.find('meta', attrs={'name': 'robots'})
    canon = b.find('link', rel='canonical')
    if MODE == 'preview':
        if not robots or robots['content'] != 'noindex, nofollow':
            errors.append(f'{url}: robots meta missing or wrong')
        if canon:
            errors.append(f'{url}: canonical present in preview')
        if b.find('script', type='application/ld+json'):
            errors.append(f'{url}: JSON-LD present in preview')
        if 'googletagmanager' in raw or 'clarity.ms' in raw or 'analytics.ahrefs' in raw:
            errors.append(f'{url}: analytics present in preview')
    else:
        for s in b.find_all('script', type='application/ld+json'):
            try:
                json.loads(s.string)
            except Exception as e:
                errors.append(f'{url}: bad JSON-LD {e}')
    # duplicate ids
    c = collections.Counter(t['id'] for t in b.find_all(id=True))
    for k, v in c.items():
        if v > 1:
            errors.append(f'{url}: duplicate id {k}')
    # label/for
    for lab in b.find_all('label', attrs={'for': True}):
        if not b.find(id=lab['for']):
            errors.append(f'{url}: label for missing #{lab["for"]}')
    # images
    for img in b.find_all('img'):
        if img.get('alt') is None:
            errors.append(f'{url}: img without alt {img.get("src")}')
        if not (img.get('width') and img.get('height')):
            warns.append(f'{url}: img without width/height {img.get("src")}')
    refs = []
    for tag, attr in (('a', 'href'), ('link', 'href'), ('script', 'src'), ('img', 'src'), ('source', 'srcset'), ('img', 'srcset'), ('iframe', 'src'), ('form', 'action')):
        for el in b.find_all(tag):
            v = el.get(attr)
            if not v:
                continue
            vals = [x.strip().split(' ')[0] for x in v.split(',')] if attr == 'srcset' else [v]
            refs += [(tag, x) for x in vals]
    for tag, v in refs:
        if v.startswith(('http://', 'https://', 'mailto:', 'tel:', 'data:', '//')):
            if v.startswith('https://www.webpix.in/') and tag == 'a':
                warns.append(f'{url}: absolute link to live site {v}')
            continue
        if v.startswith('#'):
            if v != '#' and v[1:] not in ids_of(file):
                errors.append(f'{url}: missing anchor {v}')
            continue
        if not v.startswith('/'):
            errors.append(f'{url}: relative ref {v}')
            continue
        if MODE == 'preview' and tag == 'a' and not v.startswith('/new'):
            errors.append(f'{url}: link leaves the preview {v}')
        f = resolve(v)
        if not f:
            errors.append(f'{url}: broken {tag} {v}')
        elif '#' in v and tag == 'a' and f.endswith('.html'):
            frag = v.split('#', 1)[1]
            if frag and frag not in ids_of(f):
                errors.append(f'{url}: missing anchor {v}')

for t, us in titles.items():
    if len(us) > 1:
        errors.append(f'duplicate title {t!r}: {us}')
for d, us in metas.items():
    if len(us) > 1 and d:
        errors.append(f'duplicate meta {d[:60]!r}: {us}')

print(f'{MODE}: {len(pages)} pages, {len(errors)} errors, {len(warns)} warnings')
for e in errors[:80]:
    print('ERR ', e)
for w in warns[:40]:
    print('WARN', w)
