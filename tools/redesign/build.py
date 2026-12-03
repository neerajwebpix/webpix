"""Build the overhauled webpix.in.

WENT LIVE on 3 Dec 2026 (main dc8d8df): the pages in public/ are now the source of truth and are edited directly.
This builder is kept to document how they were made and to allow a full rebuild if ever needed. Its input was the
old-design pages as they stood at commit 92d238c (public/ minus /new); export that first, e.g.
    mkdir -p /tmp/live-source && git -C <repo> archive 92d238c public | tar -x -C /tmp/live-source --strip-components=1 --exclude=public/new
    WEBPIX_LIVE=/tmp/live-source python3 build.py prod      -> out-prod/
then tools/golive/assemble.py turned out-prod into public/ (minify, assets, _redirects, _headers, sitemap.xml).

usage: python3 build.py preview   -> <repo>/public/new  (retired: /new now redirects to the root)
       python3 build.py prod      -> out-prod
"""
import os, shutil, sys
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lib
from lib import Ctx

OUT = {'preview': '/home/claude/webpix/public/new', 'prod': os.path.join(HERE, 'out-prod')}
LIBF = '/usr/share/fonts/truetype/liberation/'
SAMPLE = ('The quick brown fox jumps over the lazy dog. Temporary internet leased line and event WiFi in India, '
          'dedicated lines over fibre, venue, attendees, 2.7 Gbps.')


def _avg(path, text):
    f = TTFont(path)
    cmap, hmtx, upm = f.getBestCmap(), f['hmtx'], f['head'].unitsPerEm
    tot = sum(hmtx[cmap.get(ord(ch), cmap[32])][0] for ch in text)
    return tot / upm / len(text), f


def fallback(alias, web, fb_file, local_names):
    w_web, f = _avg(os.path.join(HERE, 'static/fonts', web + '.woff2'), SAMPLE)
    w_fb, _ = _avg(LIBF + fb_file, SAMPLE)
    sa = w_web / w_fb
    hh, upm = f['hhea'], f['head'].unitsPerEm
    asc, desc, gap = hh.ascent / upm / sa, abs(hh.descent) / upm / sa, hh.lineGap / upm / sa
    src = ','.join(f'local("{n}")' for n in local_names)
    return (f'@font-face{{font-family:"{alias}";src:{src};size-adjust:{sa*100:.1f}%;'
            f'ascent-override:{asc*100:.1f}%;descent-override:{desc*100:.1f}%;line-gap-override:{gap*100:.1f}%}}')


SANS = ['Arial', 'ArialMT', 'Liberation Sans', 'LiberationSans-Regular', 'Helvetica']
SANS_B = ['Arial Bold', 'Arial-BoldMT', 'Liberation Sans Bold', 'LiberationSans-Bold']
MONO = ['Menlo', 'Consolas', 'Liberation Mono', 'LiberationMono-Regular', 'Courier New']


def write_assets(out, ctx):
    a = os.path.join(out, 'assets')
    for d in ('css', 'js', 'fonts', 'brand', 'img'):
        os.makedirs(os.path.join(a, d), exist_ok=True)
    fb = '\n'.join([fallback('Rajdhani fb', 'rajdhani-700', 'LiberationSans-Bold.ttf', SANS_B),
                    fallback('Hind fb', 'hind-400', 'LiberationSans-Regular.ttf', SANS),
                    fallback('Plex Mono fb', 'plex-mono-500', 'LiberationMono-Regular.ttf', MONO)])
    css = open(os.path.join(HERE, 'site.css')).read().replace('/*FALLBACKS*/', fb)
    open(os.path.join(a, 'css', 'site.css'), 'w').write(css)
    shutil.copy(os.path.join(HERE, 'site.js'), os.path.join(a, 'js', 'site.js'))
    for f in os.listdir(os.path.join(HERE, 'static/fonts')):
        shutil.copy(os.path.join(HERE, 'static/fonts', f), os.path.join(a, 'fonts', f))
    brand = '/home/claude/work/redesign/assets/brand'
    for f in ('logo-light.png', 'logo-light.webp', 'logo-light-120.webp', 'logo-dark.png', 'logo-dark.webp', 'logo-dark-120.webp'):
        shutil.copy(os.path.join(brand, f), os.path.join(a, 'brand', f))
    img = '/home/claude/work/redesign/assets/img'
    for f in ('irl-2026-start-gantry-wide-480.webp', 'irl-2026-start-gantry-wide-900.webp', 'irl-2026-start-gantry-wide-900.jpg'):
        shutil.copy(os.path.join(img, f), os.path.join(a, 'img', f))
    extra = os.path.join(HERE, 'static/img')
    if os.path.isdir(extra):
        for root, _, files in os.walk(extra):
            for f in files:
                rel = os.path.relpath(os.path.join(root, f), extra)
                os.makedirs(os.path.dirname(os.path.join(a, 'img', rel)), exist_ok=True)
                shutil.copy(os.path.join(root, f), os.path.join(a, 'img', rel))


def out_file(out, path):
    if path == '/':
        return os.path.join(out, 'index.html')
    return os.path.join(out, path.lstrip('/') + '.html')


def write(out, path, html):
    fn = out_file(out, path)
    os.makedirs(os.path.dirname(fn), exist_ok=True)
    open(fn, 'w').write(html)


def build(mode, only=None):
    out = OUT[mode]
    if only is None and os.path.isdir(out):
        shutil.rmtree(out)
    os.makedirs(out, exist_ok=True)
    write_assets(out, Ctx(mode, '/'))
    import home
    pages = {}
    if not only or '/' in only:
        pages['/'] = home.build(Ctx(mode, '/'))
    try:
        import convert
        pages.update(convert.build_all(mode, only))
    except ImportError:
        pass
    for p, h in pages.items():
        write(out, p, h)
    print(mode, len(pages), 'pages ->', out)
    return pages


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'preview'
    only = sys.argv[2:] or None
    build(mode, only)
