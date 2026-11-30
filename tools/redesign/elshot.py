"""Element screenshot: elshot.py <path> <css selector> <out name> [--m] [--click sel]"""
import sys
from playwright.sync_api import sync_playwright
a = sys.argv[1:]
path, sel, name = a[0], a[1], a[2]
mobile = '--m' in a
clicks = [a[i + 1] for i, x in enumerate(a) if x == '--click']
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-proxy-server'])
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, is_mobile=True, has_touch=True) if mobile else \
        b.new_context(viewport={'width': 1440, 'height': 900})
    pg = ctx.new_page()
    pg.goto('http://127.0.0.1:8810' + path, wait_until='networkidle')
    for c in clicks:
        pg.click(c); pg.wait_for_timeout(300)
    el = pg.locator(sel).first
    el.scroll_into_view_if_needed(); pg.wait_for_timeout(1800)
    el.screenshot(path=f'shots/{name}.png')
    b.close()
print('shots/' + name + '.png')
