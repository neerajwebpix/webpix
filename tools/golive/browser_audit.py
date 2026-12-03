"""Browser pass over the final public/ (served on :8810): sideways scroll, script errors, broken images,
lazy-loading placement. usage: browser_audit.py [width ...]"""
import os, sys, collections
from playwright.sync_api import sync_playwright

ROOT = '/home/claude/webpix/public'
pages = []
for dp, dn, fn in os.walk(ROOT):
    dn[:] = [d for d in dn if d != 'assets']
    for f in fn:
        if f.endswith('.html') and f != 'webpix-emailer01.html':
            rel = os.path.relpath(os.path.join(dp, f), ROOT)
            pages.append('/' if rel == 'index.html' else '/' + rel[:-5])
pages.sort()
widths = [int(w) for w in sys.argv[1:]] or [320, 360, 390, 768, 1024, 1366, 1920]
JS = """async () => {
  const vw = document.documentElement.clientWidth, vh = window.innerHeight;
  const sw = document.documentElement.scrollWidth;
  const imgs = Array.from(document.images).map(i => {
    const r = i.getBoundingClientRect();
    return {src: i.currentSrc || i.src, lazy: i.loading === 'lazy', top: r.top + scrollY, h: r.height, w: r.width,
            visible: r.width > 0 && r.height > 0};
  });
  document.querySelectorAll('img[loading=lazy]').forEach(i => i.loading = 'eager');
  await Promise.all(Array.from(document.images).map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; })));
  const broken = Array.from(document.images).filter(i => i.naturalWidth === 0).map(i => i.currentSrc || i.src);
  return {sw, vw, vh, imgs, broken};
}"""
over, errs, broken, lazy_above, eager_below = {}, collections.defaultdict(set), set(), set(), set()
with sync_playwright() as p:
    b = p.chromium.launch()
    for w in widths:
        mobile = w < 800
        ctx = b.new_context(viewport={'width': w, 'height': 800 if mobile else 900}, device_scale_factor=1,
                            is_mobile=mobile, has_touch=mobile)
        ctx.route('**/*', lambda r: r.continue_() if r.request.url.startswith('http://127.0.0.1') else r.abort())
        pg = ctx.new_page()
        cur = {'path': ''}
        pg.on('pageerror', lambda e: errs[cur['path']].add('pageerror: ' + str(e)[:160]))
        pg.on('console', lambda m: m.type == 'error' and '127.0.0.1' in (m.location or {}).get('url', '127.0.0.1')
              and 'ERR_FAILED' not in m.text and errs[cur['path']].add('console: ' + m.text[:160]))
        for path in pages:
            cur['path'] = path
            pg.goto('http://127.0.0.1:8810' + path, wait_until='load')
            r = pg.evaluate(JS)
            if r['sw'] > r['vw']:
                over.setdefault(path, []).append(w)
            for s in r['broken']:
                broken.add((path, s))
            if w in (390, 1366):
                for i in r['imgs']:
                    if not i['visible']:
                        continue
                    if i['lazy'] and i['top'] < r['vh']:
                        lazy_above.add((w, path, i['src'].split('/')[-1]))
                    if not i['lazy'] and i['top'] > r['vh'] * 1.25:
                        eager_below.add((w, path, i['src'].split('/')[-1]))
        ctx.close()
    b.close()
print(f'{len(pages)} pages at {widths}')
print('sideways scroll:', over or 'none')
print('script errors:', dict(errs) or 'none')
print('broken images:', sorted(broken) or 'none')
print('lazy images above the fold:', sorted(lazy_above) or 'none')
print('eager images well below the fold:', len(eager_below))
for x in sorted(e for e in eager_below if "logo-light" not in e[2] and "logo-dark" not in e[2]):
    print('  ', x)
