"""Final go-live checks on /home/claude/webpix/public with a real parser (BeautifulSoup + lxml).
usage: validate_public.py [old_sitemap.xml ...]   (old sitemaps: every URL in them must still resolve)"""
import os, re, sys, json, collections
from urllib.parse import unquote
from bs4 import BeautifulSoup
from lxml import etree

PUB = '/home/claude/webpix/public'
SITE = 'https://www.webpix.in'
EMAILER = 'webpix-emailer01.html'
errors, warns, notes = [], [], []

pages = {}
for dp, dn, fn in os.walk(PUB):
    dn[:] = [d for d in dn if d != 'assets']
    for f in fn:
        if f.endswith('.html'):
            rel = os.path.relpath(os.path.join(dp, f), PUB)
            pages['/' if rel == 'index.html' else '/' + rel[:-5]] = os.path.join(dp, f)

# ------------------------------------------------------------------ redirects
rules = []
for ln in open(PUB + '/_redirects', encoding='utf-8'):
    s = ln.strip()
    if s and not s.startswith('#'):
        p = s.split()
        rules.append((p[0], p[1], p[2] if len(p) > 2 else '302'))
static = {s: (d, c) for s, d, c in rules if '*' not in s and ':' not in s}
dynamic = [(s, d, c) for s, d, c in rules if '*' in s or ':' in s]


def resolve_file(path):
    """root-relative path (no query/fragment) -> served file or None (Workers assets with auto-trailing-slash)"""
    p = unquote(path)
    if p.endswith('.html'):
        return None                      # Workers redirects .html to the clean URL; links must not use it
    f = PUB + p
    if not p.endswith('/') and os.path.isfile(f):
        return f
    key = p.rstrip('/') or '/'
    return pages.get(key)


ids_cache = {}


def ids_of(file):
    if file not in ids_cache:
        ids_cache[file] = {t['id'] for t in BeautifulSoup(open(file, encoding='utf-8').read(), 'lxml').find_all(id=True)}
    return ids_cache[file]


def follow(url, hops=0):
    """-> (final file, fragment, hops) through _redirects, or (None, reason, hops)"""
    base, _, frag = url.partition('#')
    base = base.split('?')[0]
    if resolve_file(base):
        return resolve_file(base), frag, hops
    if hops > 5:
        return None, 'redirect loop', hops
    key = base if base in static else (base.rstrip('/') if base.rstrip('/') in static else None)
    if key:
        d = static[key][0]
        if '#' not in d and frag:
            d += '#' + frag
        return follow(d, hops + 1)
    for s, d, c in dynamic:
        pre = s.split('*')[0]
        if s.endswith('*') and base.startswith(pre):
            return follow(d.replace(':splat', base[len(pre):]), hops + 1)
    return None, 'no page and no redirect', hops


for s, d, c in rules:
    if c != '301':
        errors.append(f'_redirects: {s} uses {c}, not 301')
    if '*' not in s and resolve_file(s):
        errors.append(f'_redirects: source {s} is a live file (the rule would shadow or be shadowed)')
    if '*' in s:
        continue
    f, frag, hops = follow(d)
    if not f:
        errors.append(f'_redirects: {s} -> {d}: {frag}')
    elif hops:
        errors.append(f'_redirects: {s} -> {d} is a chain ({hops + 1} hops)')
    elif frag and f.endswith('.html') and frag not in ids_of(f):
        errors.append(f'_redirects: {s} -> {d}: no #{frag} on the target page')
if len(static) > 2000 or len(dynamic) > 100:
    errors.append(f'_redirects over the Workers limits: {len(static)} static, {len(dynamic)} dynamic')
notes.append(f'_redirects: {len(static)} static + {len(dynamic)} dynamic rules')

# ------------------------------------------------------------------ pages
titles, metas, canons = collections.defaultdict(list), collections.defaultdict(list), collections.defaultdict(list)
img_total = img_no_picture = img_no_dims = img_lazy = 0
for url, file in sorted(pages.items()):
    raw = open(file, encoding='utf-8').read()
    b = BeautifulSoup(raw, 'lxml')
    is_emailer = file.endswith(EMAILER)
    head_end = raw.find('<body') if '<body' in raw else len(raw)
    ttl = raw.find('<title')
    if not is_emailer:
        for k in ('googletagmanager.com/gtag/js?id=G-NJXKSHJTQV', 'clarity.ms/tag/', 'yf26lpqqg6', 'analytics.ahrefs.com/analytics.js'):
            i = raw.find(k)
            if i < 0 or i > ttl:
                errors.append(f'{url}: analytics {k} missing or not at the top of <head>')
        h1 = b.find_all('h1')
        if len(h1) != 1:
            errors.append(f'{url}: {len(h1)} h1')
        t = b.title.get_text() if b.title else ''
        d = (b.find('meta', attrs={'name': 'description'}) or {}).get('content', '')
        titles[t].append(url); metas[d].append(url)
        robots = (b.find('meta', attrs={'name': 'robots'}) or {}).get('content', '')
        canon = b.find('link', rel='canonical')
        if url == '/404':
            if 'noindex' not in robots:
                errors.append('/404 is indexable')
        else:
            if 'noindex' in robots or 'nofollow' in robots:
                errors.append(f'{url}: robots {robots}')
            if not canon or canon['href'] != SITE + url:
                errors.append(f'{url}: canonical {canon and canon["href"]}')
            else:
                canons[canon['href']].append(url)
            if not t or len(t) > 60:
                warns.append(f'{url}: title length {len(t)}')
            if not (120 <= len(d) <= 160):
                warns.append(f'{url}: meta description length {len(d)}')
        if 'X-Robots' in raw or '/new/' in raw:
            errors.append(f'{url}: leftover preview reference')
        for s in b.find_all('script', type='application/ld+json'):
            try:
                json.loads(s.string)
            except Exception as e:
                errors.append(f'{url}: bad JSON-LD {e}')
        if url != '/404' and not b.find('script', type='application/ld+json'):
            errors.append(f'{url}: no JSON-LD')
    c = collections.Counter(t['id'] for t in b.find_all(id=True))
    for k, v in c.items():
        if v > 1:
            errors.append(f'{url}: duplicate id {k}')
    for img in b.find_all('img'):
        img_total += 1
        if img.get('alt') is None:
            errors.append(f'{url}: img without alt {img.get("src")}')
        if not (img.get('width') and img.get('height')):
            img_no_dims += 1; errors.append(f'{url}: img without width/height {img.get("src")}')
        src = img.get('src', '')
        if src.startswith('data:'):
            errors.append(f'{url}: base64 image')
        pic = img.find_parent('picture')         # libxml2 does not know <source> is void, so it may nest the img in it
        if not src.endswith('.svg') and not (pic and pic.find('source', type='image/webp')):
            img_no_picture += 1; warns.append(f'{url}: img not in <picture> with a WebP source: {src}')
        if img.get('loading') == 'lazy':
            img_lazy += 1
    refs = []
    for tag, attr in (('a', 'href'), ('link', 'href'), ('script', 'src'), ('img', 'src'), ('source', 'srcset'),
                      ('img', 'srcset'), ('iframe', 'src'), ('form', 'action'), ('meta', 'content')):
        for el in b.find_all(tag):
            v = el.get(attr)
            if not v:
                continue
            if tag == 'meta':
                if el.get('property') in ('og:image', 'og:url') or el.get('name') == 'twitter:image':
                    if v.startswith(SITE + '/'):
                        refs.append((tag, v[len(SITE):]))
                continue
            vals = [x.strip().split(' ')[0] for x in v.split(',')] if attr == 'srcset' else [v]
            refs += [(tag, x) for x in vals]
    for tag, v in refs:
        if v.startswith(SITE + '/') and tag == 'a':
            v = v[len(SITE):]
        if v.startswith(('http://', 'https://', 'mailto:', 'tel:', '//')):
            continue
        if v.startswith('#'):
            if v != '#' and v[1:] not in ids_of(file):
                errors.append(f'{url}: missing anchor {v}')
            continue
        if not v.startswith('/'):
            errors.append(f'{url}: relative ref {v}')
            continue
        base, _, frag = v.partition('#')
        f = resolve_file(base.split('?')[0])
        if not f:
            errors.append(f'{url}: broken {tag} {v}' + (' (redirects; link the final URL)' if follow(v)[0] else ''))
        elif frag and f.endswith('.html') and frag not in ids_of(f):
            errors.append(f'{url}: missing anchor {v}')
for t, us in titles.items():
    if len(us) > 1:
        errors.append(f'duplicate title {t!r}: {us}')
for d, us in metas.items():
    if len(us) > 1:
        errors.append(f'duplicate description {d[:60]!r}: {us}')
notes.append(f'{len(pages)} pages; {img_total} images ({img_lazy} lazy, {img_no_picture} outside <picture>, {img_no_dims} without size)')

# ------------------------------------------------------------------ sitemap, robots
sm = etree.parse(PUB + '/sitemap.xml')
ns = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9', 'i': 'http://www.google.com/schemas/sitemap-image/1.1'}
locs = [e.text for e in sm.findall('.//s:url/s:loc', ns)]
if len(locs) != len(set(locs)):
    errors.append('sitemap: duplicate <loc>')
indexable = {SITE + u for u in pages if u != '/404' and not pages[u].endswith(EMAILER)}
for l in locs:
    if l not in indexable:
        errors.append(f'sitemap: {l} is not an indexable page')
for u in indexable - set(locs):
    errors.append(f'sitemap: page missing {u}')
for e in sm.findall('.//i:loc', ns):
    if not e.text.startswith(SITE + '/') or not resolve_file(e.text[len(SITE):]):
        errors.append(f'sitemap: image missing {e.text}')
for e in sm.findall('.//s:lastmod', ns):
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', e.text):
        errors.append(f'sitemap: bad lastmod {e.text}')
notes.append(f'sitemap: {len(locs)} URLs, {len(sm.findall(".//i:loc", ns))} images')
rb = open(PUB + '/robots.txt').read()
if 'Sitemap: https://www.webpix.in/sitemap.xml' not in rb or re.search(r'(?m)^Disallow: /\s*$', rb):
    errors.append('robots.txt: sitemap line missing or the whole site disallowed')

# ------------------------------------------------------------------ every URL Google knew must still land on a page
for old in sys.argv[1:]:
    t = etree.parse(old)
    n = 0
    for e in t.findall('.//s:url/s:loc', ns):
        u = e.text[len(SITE):] or '/'
        f, frag, hops = follow(u)
        n += 1
        if not f:
            errors.append(f'old sitemap URL {u}: {frag}')
        elif hops > 1:
            errors.append(f'old sitemap URL {u}: {hops} redirect hops')
        elif frag and frag not in ids_of(f):
            errors.append(f'old sitemap URL {u}: lands on missing #{frag}')
    notes.append(f'{old}: {n} URLs all checked')

for x in notes:
    print('NOTE', x)
print(f'{len(errors)} errors, {len(warns)} warnings')
for e in errors[:100]:
    print('ERR ', e)
for w in warns[:40]:
    print('WARN', w)
