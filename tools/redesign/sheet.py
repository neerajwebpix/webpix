"""Contact sheet of several pages: sheet.py name path1 path2 ... [--m]  (desktop 1280 or mobile 390)"""
import sys, os
from playwright.sync_api import sync_playwright
from PIL import Image
a = sys.argv[1:]
mobile = '--m' in a
a = [x for x in a if x != '--m']
name, paths = a[0], a[1:]
W = 390 if mobile else 1280
col_w = 330 if mobile else 420
col_h = 2400 if mobile else 1500
tiles = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-proxy-server'])
    ctx = b.new_context(viewport={'width': W, 'height': 900}, device_scale_factor=1, is_mobile=mobile, has_touch=mobile)
    pg = ctx.new_page()
    for path in paths:
        pg.goto('http://127.0.0.1:8810' + path, wait_until='networkidle')
        H = pg.evaluate('document.documentElement.scrollHeight')
        for y in range(0, H, 700):
            pg.evaluate(f'window.scrollTo(0,{y})'); pg.wait_for_timeout(60)
        pg.evaluate('window.scrollTo(0,0)'); pg.wait_for_timeout(500)
        f = f'/tmp/sheet-{len(tiles)}.png'
        pg.screenshot(path=f, full_page=True)
        im = Image.open(f).convert('RGB')
        im = im.resize((col_w, int(im.height * col_w / im.width)))
        tiles.append(im)
    b.close()
# each page becomes one or more columns of height col_h
cols = []
for im in tiles:
    for y in range(0, im.height, col_h):
        cols.append(im.crop((0, y, col_w, min(im.height, y + col_h))))
per = 6 if mobile else 5
outs = []
for k in range(0, len(cols), per):
    grp = cols[k:k + per]
    sheet = Image.new('RGB', (len(grp) * (col_w + 8), col_h), 'white')
    for i, c in enumerate(grp):
        sheet.paste(c, (i * (col_w + 8), 0))
    fn = f'shots/{name}-{k // per}.jpg'
    sheet.save(fn, quality=70)
    outs.append(fn)
print(outs)
