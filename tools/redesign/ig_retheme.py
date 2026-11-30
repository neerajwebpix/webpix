"""Re-render the 74 page infographics in design D's palette and type (Rajdhani, Hind, IBM Plex Mono).
Same specs and the same verified text as the live images; output goes to static/img/diagrams/ under the
same base names (a new folder, so the year-long immutable cache on /assets/img/infographics/ never serves a stale copy).
usage: python3 ig_retheme.py [base ...]"""
import os, re, sys, json
sys.path.insert(0, '/home/claude/work/tools')
import ig_engine as E
import ig_specs, ig_specs_nov20

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, 'static/fonts')
RAW = '/home/claude/work/newsite/ig_raw'
OUT = os.path.join(HERE, 'static/img/diagrams')

# old accent -> design D family: (accent, dark text/ink, light fill, border)
E.ACC = {
    'blue':    ('#2f7fe6', '#1b5fb8', '#eef4fc', '#bfd4f1'),   # WiFi blue
    'purple':  ('#1c3962', '#0c1b33', '#eef2f7', '#c3cedb'),   # night navy
    'teal':    ('#fc655a', '#b93a30', '#fff1ef', '#f5c6c1'),   # coral
    'magenta': ('#e5b800', '#7a5c00', '#fff7d6', '#ecd58a'),   # fibre gold
    'orange':  ('#e5b800', '#7a5c00', '#fff7d6', '#ecd58a'),
}


def font_faces():
    f = lambda n: f'url(file://{FONTS}/{n}.woff2) format("woff2");ascent-override:92%;descent-override:30%;line-gap-override:0%'
    return (f'@font-face{{font-family:SG;font-weight:500;src:{f("rajdhani-600")}}}'
            f'@font-face{{font-family:SG;font-weight:600;src:{f("rajdhani-600")}}}'
            f'@font-face{{font-family:SG;font-weight:700;src:{f("rajdhani-700")}}}'
            f'@font-face{{font-family:IN;font-weight:400;src:{f("hind-400")}}}'
            f'@font-face{{font-family:IN;font-weight:500;src:{f("hind-400")}}}'
            f'@font-face{{font-family:IN;font-weight:600;src:{f("hind-600")}}}'
            f'@font-face{{font-family:IN;font-weight:700;src:{f("hind-600")}}}'
            f'@font-face{{font-family:PM;font-weight:500;src:{f("plex-mono-500")}}}')


E.font_faces = font_faces

css = E.CSS
for old, new in (('#0f1420', '#0f2340'), ('#5b6472', '#4a5b71'), ('#4a5361', '#4a5b71'), ('#3d4554', '#2b3b52'),
                 ('#2f3744', '#2b3b52'), ('#525b69', '#4a5b71'), ('#e8ebf0', '#d6dee8'), ('#f6f7fa', '#f2f5f9'),
                 ('#eef0f4', '#e7edf4'), ('#e2e6ec', '#d6dee8'), ('#dfe3ea', '#d6dee8'), ('#d6dbe3', '#c3cedb')):
    css = css.replace(old, new)
# square-ish corners like the site (circles stay round)
css = re.sub(r'border-radius:(\d+)px', lambda m: 'border-radius:' + ('3px' if int(m.group(1)) <= 4 else '6px'), css)
css += """
h1{letter-spacing:0;font-size:68px;line-height:1.02;color:#0c1b33}h1.m{font-size:60px}h1.s{font-size:52px}
.eyebrow{font-family:PM;font-weight:500;font-size:21px;letter-spacing:.1em}
.eyebrow i{border-radius:2px;width:14px;height:14px}
.tag{font-family:PM;font-weight:500;font-size:20px;padding:9px 18px;letter-spacing:.04em}
.sub{font-size:28px}
body{border-top:14px solid #0c1b33;padding-top:40px}
footer{border-top-color:#d6dee8}
.stat b,.tile em,.big,.formula i{letter-spacing:0}
.tli .y{font-family:PM;font-weight:500;letter-spacing:0}
"""
E.CSS = css
# no tolerance for clipped borders: any overflow at all counts as a failure in the fit search
E.CHECK_JS = E.CHECK_JS.replace('return {over: Math.round(over),', 'return {over: over > 0.5 ? Math.round(over) + 4 : 0,')
assert 'over > 0.5' in E.CHECK_JS


def fix_specs(specs):
    """Owner's records: Rider Mania was connected in 2018, 2019 and 2022 (three editions, not three years running)."""
    def walk(x):
        if isinstance(x, tuple):
            if x == ('3 years', 'Rider Mania, Goa, built on open ground'):
                return ('3 editions', 'Rider Mania, Goa: 2018, 2019, 2022')
            return tuple(walk(i) for i in x)
        if isinstance(x, list):
            return [walk(i) for i in x]
        return x
    for s in specs:
        s['body'] = walk(s['body'])
    return specs


def main(only=None):
    specs = fix_specs(ig_specs.SPECS + ig_specs_nov20.SPECS)
    os.makedirs(OUT, exist_ok=True)
    report = E.render(specs, RAW, only=only)
    sizes = {}
    for s in specs:
        if only and s['img'] not in only:
            continue
        sizes[s['img']] = E.export(os.path.join(RAW, s['img'] + '-raw.png'), os.path.join(OUT, s['img']))
    bad = {k: v for k, v in report.items() if v['over'] > 3}
    json.dump({'report': report, 'sizes': sizes}, open(os.path.join(RAW, 'report.json'), 'w'), indent=1)
    print(len(report), 'rendered;', len(bad), 'overflowing:', bad)
    ks = sorted((v['k'], k) for k, v in report.items())
    print('smallest k:', ks[:5])


if __name__ == '__main__':
    main(sys.argv[1:] or None)
