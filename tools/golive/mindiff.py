"""Does minification change how any page looks? Screenshot every page from the minified build (:8810) and the
unminified build (:8811) at phone and desktop widths, and compare pixel by pixel.
usage: mindiff.py [width ...]"""
import os, sys, io
from playwright.sync_api import sync_playwright
from PIL import Image, ImageChops

ROOT = '/home/claude/webpix/public'
pages = []
for dp, dn, fn in os.walk(ROOT):
    dn[:] = [d for d in dn if d != 'assets']
    for f in fn:
        if f.endswith('.html') and f != 'webpix-emailer01.html':
            rel = os.path.relpath(os.path.join(dp, f), ROOT)
            pages.append('/' if rel == 'index.html' else '/' + rel[:-5])
pages.sort()
widths = [int(w) for w in sys.argv[1:] if w.isdigit()] or [390, 1366]
only = [a for a in sys.argv[1:] if a.startswith('/')]
if only:
    pages = only
FREEZE = '*,*::before,*::after{animation:none!important;transition:none!important;caret-color:transparent!important}'
PREP = """async () => {
  document.querySelectorAll('img[loading=lazy]').forEach(i => i.loading = 'eager');
  await document.fonts.ready;
  await Promise.all(Array.from(document.images).map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; })));
  await Promise.all(Array.from(document.images).map(i => i.decode().catch(() => 0)));
}"""


def shot(pg, url):
    pg.goto(url, wait_until='load')
    pg.add_style_tag(content=FREEZE)
    pg.evaluate(PREP)
    pg.wait_for_timeout(600)
    return Image.open(io.BytesIO(pg.screenshot(full_page=True))).convert('RGB')


bad = []
with sync_playwright() as p:
    b = p.chromium.launch()
    for w in widths:
        mobile = w < 800
        ctx = b.new_context(viewport={'width': w, 'height': 900}, device_scale_factor=1, is_mobile=mobile,
                            has_touch=mobile, reduced_motion='reduce')
        ctx.route('**/*', lambda r: r.continue_() if r.request.url.startswith('http://127.0.0.1') else r.abort())
        pg = ctx.new_page()
        for path in pages:
            a = shot(pg, 'http://127.0.0.1:8810' + path)
            c = shot(pg, 'http://127.0.0.1:8811' + path)
            if a.size != c.size:
                bad.append((w, path, f'size {c.size} -> {a.size}'))
                continue
            box = ImageChops.difference(a, c).getbbox()
            if box:
                bad.append((w, path, f'pixels differ in {box}'))
                a.crop(box).save(f'/tmp/mindiff-{w}-{path.strip("/").replace("/", "_") or "home"}-min.png')
                c.crop(box).save(f'/tmp/mindiff-{w}-{path.strip("/").replace("/", "_") or "home"}-raw.png')
        ctx.close()
    b.close()
print(f'{len(pages)} pages x {widths}: {len(bad)} differ')
for x in bad:
    print('  ', x)
