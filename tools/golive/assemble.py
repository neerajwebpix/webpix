"""Go-live: replace the old webpix.in pages in public/ with the new design (built by newsite/build.py prod).

Run on a clean public/ (git HEAD), after `WEBPIX_LIVE=/home/claude/work/live-source python3 build.py prod`:
    python3 assemble.py
What it does
  1. removes every old page (*.html) except webpix-emailer01.html, and the /new preview folder
  2. writes the new pages, minified with minify-html (inline JS and JSON-LD left untouched)
  3. adds the new design's assets (css minified with rcssmin; js, fonts, logos, images copied); old assets stay,
     because sent emails, image search and cached pages still point at them
  4. _redirects: collapses redirect chains (old URL -> merged page -> /event-log#entry becomes one hop)
     and sends the retired /new preview to the same path on the root
  5. _headers: cache rules for the new fonts, logos and script; drops the /new noindex rule
  6. sitemap.xml: every indexable page with its content images
"""
import os, shutil, re, sys
from xml.sax.saxutils import escape
import minify_html, rcssmin
from bs4 import BeautifulSoup

PUB = '/home/claude/webpix/public'
OUT = '/home/claude/work/newsite/out-prod'
SITE = 'https://www.webpix.in'
TODAY = '2026-12-03'
KEEP = {'webpix-emailer01.html'}


def pages_in(root):
    for dp, dn, fn in os.walk(root):
        dn[:] = sorted(d for d in dn if d != 'assets')
        for f in sorted(fn):
            if f.endswith('.html'):
                full = os.path.join(dp, f)
                yield os.path.relpath(full, root), full


def url_of(rel):
    return '/' if rel == 'index.html' else '/' + rel[:-5]


# 1. old pages and the preview go
if os.path.isdir(PUB + '/new'):
    shutil.rmtree(PUB + '/new')
removed = 0
for rel, full in list(pages_in(PUB)):
    if rel not in KEEP:
        os.remove(full); removed += 1
for dp, dn, fn in sorted(os.walk(PUB), reverse=True):       # empty folders left behind
    if dp != PUB and not os.listdir(dp):
        os.rmdir(dp)

# 2. new pages, minified
written = 0
saved = 0
for rel, full in pages_in(OUT):
    html = open(full, encoding='utf-8').read()
    mini = minify_html.minify(html, minify_js=False, minify_css=True)
    saved += len(html.encode()) - len(mini.encode())
    dst = os.path.join(PUB, rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    open(dst, 'w', encoding='utf-8').write(mini)
    written += 1

# 3. new assets (never overwrite an existing file: /assets/img is cached as immutable for a year)
added = 0
for dp, dn, fn in os.walk(OUT + '/assets'):
    for f in fn:
        src = os.path.join(dp, f)
        rel = os.path.relpath(src, OUT)
        dst = os.path.join(PUB, rel)
        if os.path.exists(dst):
            sys.exit(f'asset already exists in public/: {rel} (restore public/ from git first)')
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if rel == 'assets/css/site.css':
            open(dst, 'w', encoding='utf-8').write(rcssmin.cssmin(open(src, encoding='utf-8').read()))
        else:
            shutil.copy2(src, dst)
        added += 1

# 4. _redirects
lines = open(PUB + '/_redirects', encoding='utf-8').read().splitlines()
rules = {}
for ln in lines:
    s = ln.strip()
    if s and not s.startswith('#'):
        p = s.split()
        rules[p[0]] = p[1]


def final(dest):
    seen = set()
    while True:
        base, _, frag = dest.partition('#')
        if base not in rules or base in seen:
            return dest
        seen.add(base)
        nxt = rules[base]
        if '#' not in nxt and frag:          # a fragment-less hop keeps the fragment it arrived with
            nxt = nxt + '#' + frag
        dest = nxt


out, collapsed = [], 0
for ln in lines:
    s = ln.strip()
    if s and not s.startswith('#'):
        p = s.split()
        f = final(p[1])
        if f != p[1]:
            collapsed += 1
            ln = ' '.join([p[0], f] + p[2:])
    out.append(ln)
if '/new/*' not in rules:
    out += ['', '# The redesign preview at /new became the live site on 3 Dec 2026: send its URLs to the same page on the root',
            '/new / 301', '/new/* /:splat 301']
open(PUB + '/_redirects', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n')

# 5. _headers
h = open(PUB + '/_headers', encoding='utf-8').read()
h = re.sub(r'\n# Redesign preview: never index /new/[^\n]*\n/new/\*\n  X-Robots-Tag: noindex, nofollow\n?', '\n', h)
# "/assets/*.png" also matched every image under /assets/img/, and Cloudflare joins the values of every matching
# rule, so those images were sent "max-age=31536000, immutable, public, max-age=2592000". Name the root files instead.
WILD = ('/assets/*.png\n  Cache-Control: public, max-age=2592000\n/assets/*.webp\n  Cache-Control: public, max-age=2592000\n'
        '/assets/*.jpg\n  Cache-Control: public, max-age=2592000\n')
if WILD in h:
    root_imgs = sorted(f for f in os.listdir(PUB + '/assets')
                       if os.path.isfile(os.path.join(PUB, 'assets', f)) and f.rsplit('.', 1)[-1] in ('png', 'webp', 'jpg'))
    h = h.replace(WILD, ''.join(f'/assets/{f}\n  Cache-Control: public, max-age=2592000\n' for f in root_imgs))
if '/assets/fonts/*' not in h:
    h = h.rstrip('\n') + ('\n\n# New design (3 Dec 2026): fonts never change under the same name; the script is versioned with ?v= like the CSS\n'
                          '/assets/fonts/*\n  Cache-Control: public, max-age=31536000, immutable\n\n'
                          '/assets/brand/*\n  Cache-Control: public, max-age=2592000\n\n'
                          '/assets/js/*\n  Cache-Control: public, max-age=3600, must-revalidate\n')
open(PUB + '/_headers', 'w', encoding='utf-8').write(h)

# 6. sitemap.xml: every indexable page (not the 404, not the emailer), with the images in its main content
entries = []
for rel, full in pages_in(PUB):
    if rel in KEEP or rel == '404.html':
        continue
    soup = BeautifulSoup(open(full, encoding='utf-8').read(), 'lxml')
    robots = soup.find('meta', attrs={'name': 'robots'})
    if robots and 'noindex' in robots.get('content', ''):
        continue
    canon = soup.find('link', rel='canonical')['href']
    if canon != SITE + url_of(rel):
        sys.exit(f'canonical mismatch on {rel}: {canon}')
    imgs = []
    for img in soup.find('main').find_all('img'):
        s = img.get('src', '')
        if s.startswith('/assets/img/') and s not in imgs:
            imgs.append(s)
    entries.append((canon, imgs))
entries.sort(key=lambda e: (e[0] != SITE + '/', e[0]))
xml = ['<?xml version="1.0" encoding="UTF-8"?>',
       '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
for loc, imgs in entries:
    im = ''.join(f'<image:image><image:loc>{escape(SITE + s)}</image:loc></image:image>' for s in imgs)
    xml.append(f'<url><loc>{escape(loc)}</loc><lastmod>{TODAY}</lastmod>{im}</url>')
xml.append('</urlset>')
open(PUB + '/sitemap.xml', 'w', encoding='utf-8').write('\n'.join(xml) + '\n')

print(f'removed {removed} old pages and /new; wrote {written} pages (minified, -{saved // 1024} KB); '
      f'added {added} assets; collapsed {collapsed} redirect chains; sitemap {len(entries)} URLs, '
      f'{sum(len(i) for _, i in entries)} images')
