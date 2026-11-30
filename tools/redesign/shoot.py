"""Screenshot pages of the local site (served from the repo's public/ dir). usage: shoot.py <path> [--m] [--w N] [--h N] [--top]"""
import sys, os, subprocess, time, socket
from playwright.sync_api import sync_playwright
from PIL import Image
PORT = 8810
SHOTS = '/home/claude/work/newsite/shots'

def ensure_server():
    s = socket.socket()
    try:
        s.connect(('127.0.0.1', PORT)); s.close(); return
    except OSError:
        pass
    subprocess.Popen([sys.executable, '/home/claude/work/redesign/tools/serve.py', 'site', '/home/claude/webpix/public', '127.0.0.1', str(PORT)],
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.2)

def shoot(path, mobile=False, width=1440, height=None, full=True, tag=None, clicks=()):
    ensure_server()
    os.makedirs(SHOTS, exist_ok=True)
    name = tag or (('m-' if mobile else 'd-') + (path.strip('/').replace('/', '_') or 'home'))
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-proxy-server'])
        if mobile:
            ctx = b.new_context(viewport={'width': 390, 'height': height or 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
        else:
            ctx = b.new_context(viewport={'width': width, 'height': height or 900}, device_scale_factor=1)
        pg = ctx.new_page()
        errs = []
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('requestfailed', lambda r: errs.append('FAILED ' + r.url))
        pg.on('response', lambda r: errs.append(f'{r.status} {r.url}') if r.status >= 400 else None)
        pg.goto(f'http://127.0.0.1:{PORT}{path}', wait_until='networkidle')
        pg.evaluate('document.fonts.ready')
        # load lazy images
        pg.evaluate("""async () => { const imgs=[...document.querySelectorAll('img')]; imgs.forEach(i=>i.loading='eager');
          await Promise.all(imgs.map(i=>i.complete && i.naturalWidth ? 1 : new Promise(r=>{i.onload=i.onerror=r; setTimeout(r,6000);}))); }""")
        H = pg.evaluate('document.documentElement.scrollHeight')
        for y in range(0, H, 600):
            pg.evaluate(f'window.scrollTo(0,{y})'); pg.wait_for_timeout(90)
        pg.evaluate('window.scrollTo(0,0)')
        pg.wait_for_timeout(300)
        for c in clicks:
            pg.click(c)
        pg.wait_for_timeout(2200)
        out = os.path.join(SHOTS, name + '.png')
        pg.screenshot(path=out, full_page=full)
        b.close()
    print(out, Image.open(out).size, 'errors:', errs[:8])
    return out

def slices(png, h=1800, maxw=1000):
    im = Image.open(png).convert('RGB')
    if im.width > maxw:
        im = im.resize((maxw, int(im.height * maxw / im.width)))
    outs = []
    for i, y in enumerate(range(0, im.height, h)):
        fn = png.replace('.png', f'-{i}.jpg')
        im.crop((0, y, im.width, min(im.height, y + h))).save(fn, quality=80)
        outs.append(fn)
    print(outs)
    return outs

if __name__ == '__main__':
    a = sys.argv[1:]
    path = a[0]
    mobile = '--m' in a
    w = int(a[a.index('--w') + 1]) if '--w' in a else 1440
    png = shoot(path, mobile=mobile, width=w, full='--top' not in a)
    slices(png, h=1400 if not mobile else 2400, maxw=1000 if not mobile else 780)
