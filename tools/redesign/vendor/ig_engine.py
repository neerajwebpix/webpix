"""Infographic engine: spec -> 1080x1080 HTML -> PNG/WebP (Playwright).

A spec is a dict:
  img     base file name (no extension)
  acc     accent: blue | teal | magenta | orange | purple
  eyebrow small uppercase label
  tag     optional pill on the right of the eyebrow
  h1, sub heading and sub-heading
  body    list of blocks (see render_block)
"""
import html, os, io
from PIL import Image

FONT_DIR = '/home/claude/work/ig/fonts'
esc = lambda t: html.escape(str(t), quote=True)

ACC = {
    'blue':    ('#0b84ff', '#0a64c2', '#eef6ff', '#bcdcff'),
    'teal':    ('#00c4a5', '#047a67', '#eafaf6', '#a3e6d8'),
    'magenta': ('#ff2e88', '#c8125c', '#fff1f7', '#ffc3dc'),
    'orange':  ('#ff8a00', '#b35600', '#fff5e9', '#ffd3a1'),
    'purple':  ('#8b5cf6', '#6338d4', '#f4f0ff', '#d6c8fb'),
}

ICONS = {
 'wifi': '<path d="M5 12.55a11 11 0 0 1 14.08 0"/><path d="M1.42 9a16 16 0 0 1 21.16 0"/><path d="M8.53 16.11a6 6 0 0 1 6.95 0"/><circle cx="12" cy="20" r="1"/>',
 'rf': '<path d="M4.9 19.1C1 15.2 1 8.8 4.9 4.9"/><path d="M7.8 16.2c-2.3-2.3-2.3-6.1 0-8.5"/><circle cx="12" cy="12" r="2"/><path d="M16.2 7.8c2.3 2.3 2.3 6.1 0 8.5"/><path d="M19.1 4.9C23 8.8 23 15.1 19.1 19"/>',
 'cable': '<path d="M4 9a2 2 0 0 1-2-2V5h6v2a2 2 0 0 1-2 2Z"/><path d="M3 5V3"/><path d="M7 5V3"/><path d="M19 15V6.5a3.5 3.5 0 0 0-7 0v11a3.5 3.5 0 0 1-7 0V9"/><path d="M17 21v-2"/><path d="M21 21v-2"/><path d="M22 19h-6v-2a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2Z"/>',
 'router': '<rect width="20" height="8" x="2" y="14" rx="2"/><path d="M6.01 18H6"/><path d="M10.01 18H10"/><path d="M15 10v4"/><path d="M17.84 7.17a4 4 0 0 0-5.66 0"/><path d="M20.66 4.34a8 8 0 0 0-11.31 0"/>',
 'shield': '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/>',
 'cctv': '<path d="M16.75 12h3.632a1 1 0 0 1 .894 1.447l-2.034 4.069a1 1 0 0 1-1.708.134l-2.124-2.97"/><path d="M17.106 9.053a1 1 0 0 1 .447 1.341l-3.106 6.211a1 1 0 0 1-1.342.447L3.61 12.3a2.92 2.92 0 0 1-1.3-3.91L3.69 5.6a2.92 2.92 0 0 1 3.92-1.3z"/><path d="M2 19h3.76a2 2 0 0 0 1.8-1.1L9 15"/><path d="M2 21v-4"/><path d="M7 9h.01"/>',
 'users': '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
 'clock': '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 'video': '<path d="m16 13 5.223 3.482a.5.5 0 0 0 .777-.416V7.87a.5.5 0 0 0-.752-.432L16 10.5"/><rect x="2" y="6" width="14" height="12" rx="2"/>',
 'lock': '<rect width="18" height="11" x="3" y="11" rx="2" ry="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
 'pin': '<path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>',
 'check': '<path d="M20 6 9 17l-5-5"/>',
 'network': '<rect x="16" y="16" width="6" height="6" rx="1"/><rect x="2" y="16" width="6" height="6" rx="1"/><rect x="9" y="2" width="6" height="6" rx="1"/><path d="M5 16v-3a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v3"/><path d="M12 12V8"/>',
 'zap': '<path d="M4 14a1 1 0 0 1-.78-1.63l9.9-10.2a.5.5 0 0 1 .86.46l-1.92 6.02A1 1 0 0 0 13 10h7a1 1 0 0 1 .78 1.63l-9.9 10.2a.5.5 0 0 1-.86-.46l1.92-6.02A1 1 0 0 0 11 14z"/>',
 'ticket': '<path d="M2 9a3 3 0 0 1 0 6v2a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-2a3 3 0 0 1 0-6V7a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2Z"/><path d="M13 5v2"/><path d="M13 17v2"/><path d="M13 11v2"/>',
 'server': '<rect width="20" height="8" x="2" y="2" rx="2" ry="2"/><rect width="20" height="8" x="2" y="14" rx="2" ry="2"/><path d="M6 6h.01"/><path d="M6 18h.01"/>',
 'tool': '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>',
 'calendar': '<path d="M8 2v4"/><path d="M16 2v4"/><rect width="18" height="18" x="3" y="4" rx="2"/><path d="M3 10h18"/>',
 'building': '<rect width="16" height="20" x="4" y="2" rx="2" ry="2"/><path d="M9 22v-4h6v4"/><path d="M8 6h.01"/><path d="M16 6h.01"/><path d="M12 6h.01"/><path d="M12 10h.01"/><path d="M12 14h.01"/><path d="M16 10h.01"/><path d="M16 14h.01"/><path d="M8 10h.01"/><path d="M8 14h.01"/>',
 'sun': '<circle cx="12" cy="12" r="4"/><path d="M12 2v2"/><path d="M12 20v2"/><path d="m4.93 4.93 1.41 1.41"/><path d="m17.66 17.66 1.41 1.41"/><path d="M2 12h2"/><path d="M20 12h2"/><path d="m6.34 17.66-1.41 1.41"/><path d="m19.07 4.93-1.41 1.41"/>',
 'gauge': '<path d="m12 14 4-4"/><path d="M3.34 19a10 10 0 1 1 17.32 0"/>',
 'layers': '<path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"/><path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"/>',
 'phone': '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>',
 'rupee': '<path d="M6 3h12"/><path d="M6 8h12"/><path d="m6 13 8.5 8"/><path d="M6 13h3"/><path d="M9 13c6.667 0 6.667-10 0-10"/>',
 'flag': '<path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1z"/><path d="M4 22v-7"/>',
 'mic': '<path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><path d="M12 19v3"/>',
 'eye': '<path d="M2.062 12.348a1 1 0 0 1 0-.696 10.75 10.75 0 0 1 19.876 0 1 1 0 0 1 0 .696 10.75 10.75 0 0 1-19.876 0"/><circle cx="12" cy="12" r="3"/>',
 'hardhat': '<path d="M10 10V5a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1v5"/><path d="M14 6a6 6 0 0 1 6 6v3"/><path d="M4 15v-3a6 6 0 0 1 6-6"/><rect x="2" y="15" width="20" height="4" rx="1"/>',
 'heart': '<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/>',
 'music': '<path d="M9 18V5l12-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="18" cy="16" r="3"/>',
 'rocket': '<path d="M4.5 16.5c-1.5 1.26-2 5-2 5s3.74-.5 5-2c.71-.84.7-2.13-.09-2.91a2.18 2.18 0 0 0-2.91-.09z"/><path d="m12 15-3-3a22 22 0 0 1 2-3.95A12.88 12.88 0 0 1 22 2c0 2.72-.78 7.5-6 11a22.35 22.35 0 0 1-4 2z"/><path d="M9 12H4s.55-3.03 2-4c1.62-1.08 5 0 5 0"/><path d="M12 15v5s3.03-.55 4-2c1.08-1.62 0-5 0-5"/>',
 'landmark': '<path d="M3 22h18"/><path d="M6 18v-7"/><path d="M10 18v-7"/><path d="M14 18v-7"/><path d="M18 18v-7"/><path d="M12 2 20 7H4z"/>',
 'store': '<path d="m2 7 4.41-4.41A2 2 0 0 1 7.83 2h8.34a2 2 0 0 1 1.42.59L22 7"/><path d="M4 12v8a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8"/><path d="M15 22v-4a2 2 0 0 0-2-2h-2a2 2 0 0 0-2 2v4"/><path d="M2 7h20"/><path d="M22 7v3a2 2 0 0 1-2 2 2.7 2.7 0 0 1-1.59-.63.7.7 0 0 0-.82 0A2.7 2.7 0 0 1 16 12a2.7 2.7 0 0 1-1.59-.63.7.7 0 0 0-.82 0A2.7 2.7 0 0 1 12 12a2.7 2.7 0 0 1-1.59-.63.7.7 0 0 0-.82 0A2.7 2.7 0 0 1 8 12a2.7 2.7 0 0 1-1.59-.63.7.7 0 0 0-.82 0A2.7 2.7 0 0 1 4 12a2 2 0 0 1-2-2V7"/>',
 'briefcase': '<path d="M16 20V4a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/><rect width="20" height="14" x="2" y="6" rx="2"/>',
 'activity': '<path d="M22 12h-2.48a2 2 0 0 0-1.93 1.46l-2.35 8.36a.25.25 0 0 1-.48 0L9.24 2.18a.25.25 0 0 0-.48 0l-2.35 8.36A2 2 0 0 1 4.49 12H2"/>',
 'doc': '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M10 9H8"/><path d="M16 13H8"/><path d="M16 17H8"/>',
 'mail': '<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>',
 'chat': '<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/>',
 'package': '<path d="M11 21.73a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73z"/><path d="M12 22V12"/><path d="m3.3 7 7.703 4.734a2 2 0 0 0 1.994 0L20.7 7"/>',
 'globe': '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>',
 'monitor': '<rect width="20" height="14" x="2" y="3" rx="2"/><path d="M8 21h8"/><path d="M12 17v4"/>',
 'card': '<rect width="20" height="14" x="2" y="5" rx="2"/><path d="M2 10h20"/>',
 'car': '<path d="M19 17h2c.6 0 1-.4 1-1v-3c0-.9-.7-1.7-1.5-1.9C18.7 10.6 16 10 16 10s-1.3-1.4-2.2-2.3c-.5-.4-1.1-.7-1.8-.7H5c-.6 0-1.1.4-1.4.9l-1.4 2.9A3.7 3.7 0 0 0 2 12v4c0 .6.4 1 1 1h2"/><circle cx="7" cy="17" r="2"/><path d="M9 17h6"/><circle cx="17" cy="17" r="2"/>',
 'factory': '<path d="M2 20a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V8l-7 5V8l-7 5V4a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2Z"/><path d="M17 18h1"/><path d="M12 18h1"/><path d="M7 18h1"/>',
 'repeat': '<path d="m17 2 4 4-4 4"/><path d="M3 11v-1a4 4 0 0 1 4-4h14"/><path d="m7 22-4-4 4-4"/><path d="M21 13v1a4 4 0 0 1-4 4H3"/>',
 'search': '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
 'plug': '<path d="M12 22v-5"/><path d="M9 8V2"/><path d="M15 8V2"/><path d="M18 8v5a4 4 0 0 1-4 4h-4a4 4 0 0 1-4-4V8Z"/>',
 'split': '<path d="M16 3h5v5"/><path d="M8 3H3v5"/><path d="M12 22v-8.3a4 4 0 0 0-1.172-2.872L3 3"/><path d="m15 9 6-6"/>',
 'star': '<path d="M11.525 2.295a.53.53 0 0 1 .95 0l2.31 4.679a2.123 2.123 0 0 0 1.595 1.16l5.166.756a.53.53 0 0 1 .294.904l-3.736 3.638a2.123 2.123 0 0 0-.611 1.878l.882 5.14a.53.53 0 0 1-.771.56l-4.618-2.428a2.122 2.122 0 0 0-1.973 0L6.396 21.01a.53.53 0 0 1-.77-.56l.881-5.139a2.122 2.122 0 0 0-.611-1.879L2.16 9.795a.53.53 0 0 1 .294-.906l5.165-.755a2.122 2.122 0 0 0 1.597-1.16z"/>',
}

def antenna_svg(kind):
    import math
    W, H = 260, 150
    if kind == 'omni':
        cx, cy = W / 2, H / 2
        rings = ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="var(--a)" fill-opacity="{o}" stroke="var(--ad)" stroke-opacity=".35" stroke-width="2"/>'
                        for r, o in ((68, .10), (48, .16), (28, .26)))
        return f'<svg viewBox="0 0 {W} {H}">{rings}<circle cx="{cx}" cy="{cy}" r="9" fill="var(--ad)"/></svg>'
    spread, rad = (110, 200) if kind == 'wide' else (26, 222)
    cx, cy = 20, H / 2
    def sector(r, op):
        a0, a1 = math.radians(-spread / 2), math.radians(spread / 2)
        x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        return (f'<path d="M{cx} {cy} L{x0:.1f} {y0:.1f} A{r} {r} 0 0 1 {x1:.1f} {y1:.1f} Z" fill="var(--a)" fill-opacity="{op}" '
                f'stroke="var(--ad)" stroke-opacity=".35" stroke-width="2"/>')
    body = sector(rad, .10) + sector(rad * .66, .16) + sector(rad * .36, .26)
    return f'<svg viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid meet">{body}<circle cx="{cx}" cy="{cy}" r="9" fill="var(--ad)"/></svg>'

def icon(name, cls='ic'):
    return (f'<svg class={cls} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>')

ARROW = '<div class=arrow><svg viewBox="0 0 30 30"><path d="M15 2v22M6 15l9 11 9-11" fill="none" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg></div>'

def font_faces():
    out = []
    rng_ext = 'U+0100-02AF,U+0304,U+0308,U+0329,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF'
    for fam, pre, ws in (('SG', 'sg', (500, 700)), ('IN', 'in', (400, 500, 600, 700))):
        for w in ws:
            out.append(f"@font-face{{font-family:{fam};font-weight:{w};src:url(file://{FONT_DIR}/{pre}-{w}.woff)}}")
            out.append(f"@font-face{{font-family:{fam};font-weight:{w};src:url(file://{FONT_DIR}/{pre}-ext-{w}.woff);unicode-range:{rng_ext}}}")
    return ''.join(out)

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1080px;overflow:hidden}
body{background:#fff;font-family:IN;color:#0f1420;padding:46px 54px 32px;display:flex;flex-direction:column}
.top{display:flex;align-items:center;justify-content:space-between;gap:20px;margin-bottom:14px;min-height:46px}
.eyebrow{font-family:SG;font-weight:500;font-size:22px;letter-spacing:.12em;text-transform:uppercase;color:var(--ad);display:flex;align-items:center;gap:12px}
.eyebrow i{width:13px;height:13px;border-radius:50%;background:var(--a);display:block}
.tag{font-family:SG;font-weight:500;font-size:22px;padding:8px 20px;border-radius:999px;color:#fff;background:var(--ad);white-space:nowrap}
.tag.ghost{background:#fff;color:var(--ad);border:2px solid var(--ab)}
h1{font-family:SG;font-weight:700;font-size:62px;line-height:1.04;letter-spacing:-1px}
h1.m{font-size:54px}h1.s{font-size:47px}
.sub{font-size:27px;color:#5b6472;margin-top:12px;line-height:1.28}
main{flex:1;display:flex;flex-direction:column;justify-content:flex-start;gap:18px;margin-top:24px;min-height:0;overflow:hidden}
main.sb{justify-content:space-between}
main.c{justify-content:center}
.g1{flex:1;min-height:0}
.cols.g1>div>.panel{flex:1}
footer{display:flex;align-items:center;justify-content:space-between;border-top:2px solid #e8ebf0;padding-top:15px;margin-top:20px;font-size:19.5px;color:#5b6472}
footer .l{display:flex;align-items:center;gap:16px}
footer img{height:29px;display:block}
footer b{color:#0f1420;font-weight:600}
.cols{display:grid;grid-template-columns:var(--c1,1fr) var(--c2,1fr);gap:18px;min-height:0}
.cols>div{display:flex;flex-direction:column;gap:16px;min-height:0}
.panel{background:var(--al);border:3px solid var(--ab);border-radius:24px;padding:20px 24px 22px;display:flex;flex-direction:column}
.panel.plain{background:#f6f7fa;border-color:#e2e6ec}
.panel.white{background:#fff;border-color:#e2e6ec}
.panel.grow{flex:1}
.panel.mid{justify-content:center}
.panel.grow>.grid,.panel.grow>.cards{flex:1;grid-auto-rows:1fr}
.panel.grow>.pts{flex:1;justify-content:space-evenly}
.panel.grow>.flow{flex:1;justify-content:center}
.panel.grow>.ck{flex:1;justify-content:space-evenly}
.panel.grow>.tl{flex:1;justify-content:space-evenly}
.panel.grow>.note{flex:1;display:flex;flex-direction:column;justify-content:center}
.cards.g1{grid-auto-rows:1fr}
.grid.g1{grid-auto-rows:1fr}
.tile{justify-content:center}
.cardx{justify-content:center}
.panel>h2{font-family:SG;font-weight:700;font-size:calc(30px*var(--k));line-height:1.15;margin-bottom:16px;display:flex;align-items:center;gap:12px}
.panel>h2 .ic{width:calc(30px*var(--k));height:calc(30px*var(--k));color:var(--ad);flex:none}
.flow{display:flex;flex-direction:column}
.box{background:#fff;border:2px solid #d6dbe3;border-radius:16px;padding:11px 15px 12px;font-size:calc(27px*var(--k));font-weight:600;line-height:1.16;display:flex;gap:12px;align-items:flex-start}
.box .ic{width:calc(31px*var(--k));height:calc(31px*var(--k));color:var(--ad);flex:none;margin-top:0}
.box small{display:block;font-weight:400;font-size:calc(21.5px*var(--k));color:#525b69;margin-top:4px;line-height:1.25}
.box.hl{border-color:var(--ab);background:var(--al)}
.row2{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.arrow{height:27px;display:flex;justify-content:center;align-items:center}
.arrow svg{width:26px;height:25px;stroke:var(--ad)}
.pts{display:flex;flex-direction:column;gap:18px}
.pts.g2{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.pt{display:grid;grid-template-columns:calc(52px*var(--k)) 1fr;gap:16px;align-items:start}
.pt .n{width:calc(52px*var(--k));height:calc(52px*var(--k));border-radius:50%;background:var(--ad);color:#fff;font-family:SG;font-weight:700;font-size:calc(26px*var(--k));display:flex;align-items:center;justify-content:center}
.pt .n .ic{width:calc(28px*var(--k));height:calc(28px*var(--k));color:#fff}
.pt b{display:block;font-size:calc(27px*var(--k));font-weight:600;line-height:1.18}
.pt span{display:block;font-size:calc(22.5px*var(--k));color:#4a5361;line-height:1.3;margin-top:4px}
.cards{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.cardx{background:var(--al);border:3px solid var(--ab);border-radius:22px;padding:20px 22px 22px;display:flex;flex-direction:column;gap:8px}
.cardx.plain{background:#f6f7fa;border-color:#e2e6ec}
.cardx .hd{display:flex;align-items:center;gap:14px}
.cardx .bub{width:calc(54px*var(--k));height:calc(54px*var(--k));border-radius:16px;background:var(--ad);display:flex;align-items:center;justify-content:center;flex:none}
.cardx .bub .ic{width:calc(30px*var(--k));height:calc(30px*var(--k));color:#fff}
.cardx .bub.n{font-family:SG;font-weight:700;font-size:calc(27px*var(--k));color:#fff}
.cardx b{font-size:calc(28.5px*var(--k));font-weight:600;line-height:1.16}
.cardx span{font-size:calc(23.5px*var(--k));color:#4a5361;line-height:1.32}
.stats{display:grid;gap:14px}
.stat{background:#fff;border:3px solid var(--ab);border-radius:20px;padding:15px 20px 16px}
.stat b{display:block;font-family:SG;font-weight:700;font-size:calc(50px*min(var(--k),1.04));line-height:1.02;color:var(--ad);letter-spacing:-.8px}
.stat span{display:block;font-size:calc(21.5px*var(--k));color:#4a5361;margin-top:7px;line-height:1.25}
.chips{display:flex;flex-wrap:wrap;gap:10px}
.chip{border:2px solid #dfe3ea;border-radius:999px;padding:8px 18px;font-size:calc(22px*var(--k));color:#3d4554;background:#fff;line-height:1.2}
.chip b{color:var(--ad);font-weight:600}
.strip{display:flex;gap:12px;align-items:stretch}
.strip>div{flex:1;background:#f6f7fa;border:2px solid #e2e6ec;border-radius:16px;padding:12px 16px;font-size:calc(21px*var(--k));color:#4a5361;line-height:1.25}
.strip>div b{display:block;font-family:SG;font-weight:700;font-size:calc(28px*var(--k));color:#0f1420;margin-bottom:3px}
.note{font-size:calc(23px*var(--k));color:#3d4554;line-height:1.38}
.note b{color:#0f1420}
.rec{display:flex;gap:14px;align-items:flex-start;background:#fff;border:2px dashed var(--ab);border-radius:16px;padding:13px 18px;font-size:calc(22.5px*var(--k));line-height:1.32;color:#3d4554}
.rec .ic{width:calc(29px*var(--k));height:calc(29px*var(--k));color:var(--ad);flex:none;margin-top:1px}
.rec b{color:#0f1420;font-weight:600}
.bars{display:flex;flex-direction:column;gap:14px}
.bar{display:grid;grid-template-columns:var(--bl,300px) 1fr;gap:16px;align-items:center}
.bar .lab{font-size:calc(23px*var(--k));font-weight:600;line-height:1.18}
.bar .lab small{display:block;font-size:calc(19px*var(--k));font-weight:400;color:#5b6472;margin-top:2px}
.bar .trk{position:relative;height:42px;background:#eef0f4;border-radius:12px}
.bar .fill{position:absolute;top:0;bottom:0;left:0;border-radius:12px;background:var(--a)}
.bar .fill.lo{background:var(--ab)}
.bar .val{position:absolute;top:50%;transform:translateY(-50%);font-family:SG;font-weight:700;font-size:calc(24px*var(--k));color:#0f1420;white-space:nowrap}
.tiers{display:flex;flex-direction:column;gap:14px}
.tier{display:grid;grid-template-columns:330px 1fr;gap:18px;align-items:center;background:#fff;border:2px solid #e2e6ec;border-radius:18px;padding:16px 20px;position:relative;overflow:hidden}
.tier::before{content:'';position:absolute;left:0;top:0;bottom:0;width:9px;background:var(--a)}
.tier .pr{font-family:SG;font-weight:700;font-size:calc(34px*var(--k));line-height:1.18;color:var(--ad);padding-left:8px}
.tier .pr small{display:block;font-family:IN;font-weight:600;font-size:calc(19px*var(--k));color:#0f1420;letter-spacing:.06em;text-transform:uppercase;margin-bottom:5px}
.tier .d{font-size:calc(21.5px*var(--k));color:#3d4554;line-height:1.3}
.cmp{display:grid;grid-template-columns:var(--kw,230px) 1fr 1fr;border:2px solid #e2e6ec;border-radius:18px;overflow:hidden;background:#fff}
.cmp>div{padding:12px 15px;font-size:calc(21.5px*var(--k));line-height:1.27;border-top:2px solid #eef0f4;color:#3d4554}
.cmp>div.k{font-weight:600;color:#0f1420;background:#f6f7fa}
.cmp>div.h{border-top:0;font-family:SG;font-weight:700;font-size:calc(25px*var(--k));color:#0f1420}
.cmp>div.h.bad{background:#fff3ee;color:#b23b1e}
.cmp>div.h.good{background:var(--al);color:var(--ad)}
.cmp>div.h.k{background:#fff}
.tl{display:flex;flex-direction:column;position:relative;padding-left:38px}
.tl::before{content:'';position:absolute;left:12px;top:12px;bottom:14px;width:4px;background:var(--ab);border-radius:2px}
.tli{position:relative;padding:0 0 14px}
.tli::before{content:'';position:absolute;left:-34px;top:8px;width:18px;height:18px;border-radius:50%;background:#fff;border:4px solid var(--ad)}
.tli .y{display:inline;font-family:SG;font-weight:700;font-size:calc(23px*var(--k));color:var(--ad);letter-spacing:.02em}
.tli b{font-size:calc(24px*var(--k));font-weight:600;line-height:1.2;margin-left:10px}
.tli span{display:block;font-size:calc(20.5px*var(--k));color:#4a5361;line-height:1.28;margin-top:3px}
.grid{display:grid;gap:14px}
.tile{background:#fff;border:2px solid #e2e6ec;border-radius:16px;padding:14px 16px 15px;display:flex;flex-direction:column;gap:5px}
.tile .t{display:flex;align-items:center;gap:11px;font-size:calc(24.5px*var(--k));font-weight:600;line-height:1.18}
.tile .t .ic{width:calc(30px*var(--k));height:calc(30px*var(--k));color:var(--ad);flex:none}
.tile span{font-size:calc(21px*var(--k));color:#4a5361;line-height:1.28}
.tile em{font-style:normal;font-family:SG;font-weight:700;color:var(--ad);font-size:calc(34px*var(--k));line-height:1.05}
.big{font-family:SG;font-weight:700;color:var(--ad)}
.ck{display:flex;flex-direction:column;gap:11px}
.ck div{display:flex;gap:12px;font-size:calc(23px*var(--k));line-height:1.28;color:#2f3744}
.ck .ic{width:calc(27px*var(--k));height:calc(27px*var(--k));color:var(--ad);flex:none;margin-top:1px}
.formula{display:flex;align-items:center;justify-content:space-between;gap:10px;background:#fff;border:3px solid var(--ab);border-radius:18px;padding:18px 18px}
.formula div{text-align:center;flex:1}
.formula b{display:block;font-family:SG;font-weight:700;font-size:calc(29px*var(--k));line-height:1.1;color:#0f1420}
.formula span{display:block;font-size:calc(19px*var(--k));color:#5b6472;margin-top:5px;line-height:1.2}
.formula i{font-style:normal;font-family:SG;font-weight:700;font-size:calc(40px*var(--k));color:var(--ad);flex:none}
.spacer{flex:1}
.tbl{display:grid;border:2px solid #e2e6ec;border-radius:18px;overflow:hidden;background:#fff}
.tbl>div{padding:12px 16px;font-size:calc(22px*var(--k));line-height:1.25;border-top:2px solid #eef0f4;color:#2f3744}
.tbl>div.h{border-top:0;background:var(--al);font-family:SG;font-weight:700;font-size:calc(23px*var(--k));color:var(--ad)}
.tbl>div.k{font-weight:600;color:#0f1420}
.tbl>div.v{font-family:SG;font-weight:700;font-size:calc(25px*var(--k));color:#0f1420}
.ant{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.ant>div{background:#fff;border:2px solid #e2e6ec;border-radius:18px;padding:12px 14px 16px;text-align:center}
.ant svg{width:100%;height:150px;display:block}
.ant b{display:block;font-size:calc(25px*var(--k));font-weight:600;margin-top:6px}
.ant span{display:block;font-size:calc(20px*var(--k));color:#4a5361;line-height:1.28;margin-top:4px}
"""

def _boxhtml(bx):
    # bx: (title, small) or (title, small, icon) or dict
    if isinstance(bx, dict):
        t, s, ic, hl = bx.get('t'), bx.get('s'), bx.get('ic'), bx.get('hl')
    else:
        t, s, ic = (list(bx) + [None, None])[:3]; hl = False
    inner = f'<div>{esc(t)}' + (f'<small>{esc(s)}</small>' if s else '') + '</div>'
    return f'<div class="box{" hl" if hl else ""}">' + (icon(ic) if ic else '') + inner + '</div>'

def render_block(b):
    kind = b[0]
    if kind == 'panel':           # ('panel', title, [blocks], opts)
        _, title, blocks, *o = b
        o = o[0] if o else {}
        cls = 'panel ' + o.get('cls', '')
        h = (f'<h2>{icon(o["ic"]) if o.get("ic") else ""}{esc(title)}</h2>' if title else '')
        st = f' style="{o["style"]}"' if o.get('style') else ''
        return f'<div class="{cls.strip()}"{st}>' + h + ''.join(render_block(x) for x in blocks) + '</div>'
    if kind == 'cols':            # ('cols', [left blocks], [right blocks], (c1, c2))
        _, l, r, *o = b
        c1, c2, *g = o[0] if o else ('1fr', '1fr')
        gc = ' g1' if g and g[0] else ''
        return (f'<div class="cols{gc}" style="--c1:{c1};--c2:{c2}"><div>' + ''.join(render_block(x) for x in l) +
                '</div><div>' + ''.join(render_block(x) for x in r) + '</div></div>')
    if kind == 'flow':            # ('flow', [row, row...]) row = box or [box, box]
        out = []
        for i, row in enumerate(b[1]):
            if i: out.append(ARROW)
            if isinstance(row, list):
                out.append('<div class=row2>' + ''.join(_boxhtml(x) for x in row) + '</div>')
            else:
                out.append(_boxhtml(row))
        return '<div class=flow>' + ''.join(out) + '</div>'
    if kind == 'pts':             # ('pts', [(title, text, icon?)], opts)
        _, items, *o = b
        o = o[0] if o else {}
        out = []
        for i, it in enumerate(items):
            t, s, ic = (list(it) + [None, None])[:3]
            n = icon(ic) if (ic and o.get('icons')) else str(i + 1)
            out.append(f'<div class=pt><div class=n>{n}</div><div><b>{esc(t)}</b>' + (f'<span>{esc(s)}</span>' if s else '') + '</div></div>')
        cls = 'pts g2' if o.get('g2') else 'pts'
        return f'<div class="{cls}">' + ''.join(out) + '</div>'
    if kind == 'stats':           # ('stats', [(n, label)])
        items = b[1]
        return (f'<div class=stats style="grid-template-columns:repeat({len(items)},1fr)">' +
                ''.join(f'<div class=stat><b>{esc(n)}</b><span>{esc(l)}</span></div>' for n, l in items) + '</div>')
    if kind == 'chips':           # ('chips', [(bold, rest)])
        return '<div class=chips>' + ''.join(f'<div class=chip><b>{esc(x)}</b> {esc(y)}</div>' for x, y in b[1]) + '</div>'
    if kind == 'strip':           # ('strip', [(bold, text)])
        return '<div class=strip>' + ''.join(f'<div><b>{esc(x)}</b>{esc(y)}</div>' for x, y in b[1]) + '</div>'
    if kind == 'note':
        return f'<div class=note>{b[1]}</div>'
    if kind == 'rec':             # ('rec', html, icon)
        ic = b[2] if len(b) > 2 else 'check'
        return f'<div class=rec>{icon(ic)}<div>{b[1]}</div></div>'
    if kind == 'bars':            # ('bars', [(label, small, lo, hi, text)], max, labelwidth)
        _, items, mx, *o = b
        lw = o[0] if o else 300
        out = []
        for lab, small, lo, hi, txt in items:
            fl = ''
            if lo is not None and lo != hi:
                fl += f'<div class="fill lo" style="width:{hi / mx * 100:.2f}%"></div>'
            fl += f'<div class=fill style="width:{(lo if lo is not None else hi) / mx * 100:.2f}%"></div>'
            fl += f'<div class=val style="left:calc({hi / mx * 100:.2f}% + 12px)">{esc(txt)}</div>'
            out.append(f'<div class=bar><div class=lab>{esc(lab)}' + (f'<small>{esc(small)}</small>' if small else '') +
                       f'</div><div class=trk>{fl}</div></div>')
        return f'<div class=bars style="--bl:{lw}px">' + ''.join(out) + '</div>'
    if kind == 'tiers':           # ('tiers', [(name, price, desc)])
        return '<div class=tiers>' + ''.join(
            f'<div class=tier><div class=pr><small>{esc(n)}</small>{esc(p)}</div><div class=d>{esc(d)}</div></div>'
            for n, p, d in b[1]) + '</div>'
    if kind == 'cmp':             # ('cmp', (k, left, right), rows, keywidth)
        _, hdr, rows, *o = b
        kw = o[0] if o else 230
        out = [f'<div class="h k">{esc(hdr[0])}</div><div class="h bad">{esc(hdr[1])}</div><div class="h good">{esc(hdr[2])}</div>']
        for k, l, r in rows:
            out.append(f'<div class=k>{esc(k)}</div><div>{esc(l)}</div><div>{esc(r)}</div>')
        return f'<div class=cmp style="--kw:{kw}px">' + ''.join(out) + '</div>'
    if kind == 'tl':              # ('tl', [(year, title, text)])
        return '<div class=tl>' + ''.join(
            f'<div class=tli><span class=y>{esc(y)}</span><b>{esc(t)}</b>' + (f'<span>{esc(s)}</span>' if s else '') + '</div>'
            for y, t, s in b[1]) + '</div>'
    if kind == 'grid':            # ('grid', cols, [(icon, title, text, big?)])
        _, n, items, *o = b
        o = o[0] if o else {}
        out = []
        for it in items:
            ic, t, s, big = (list(it) + [None, None, None, None])[:4]
            out.append('<div class=tile>' + (f'<em>{esc(big)}</em>' if big else '') +
                       f'<div class=t>{icon(ic) if ic else ""}{esc(t)}</div>' + (f'<span>{esc(s)}</span>' if s else '') + '</div>')
        gcls = ' g1' if o.get('grow') else ''
        return f'<div class="grid{gcls}" style="grid-template-columns:repeat({n},1fr)">' + ''.join(out) + '</div>'
    if kind == 'ck':              # ('ck', [text])
        return '<div class=ck>' + ''.join(f'<div>{icon("check")}<span>{esc(t)}</span></div>' for t in b[1]) + '</div>'
    if kind == 'formula':         # ('formula', [(big, small)], ops)
        _, parts, ops = b
        out = []
        for i, (x, y) in enumerate(parts):
            if i: out.append(f'<i>{esc(ops[i - 1])}</i>')
            out.append(f'<div><b>{esc(x)}</b><span>{esc(y)}</span></div>')
        return '<div class=formula>' + ''.join(out) + '</div>'
    if kind == 'cards':           # ('cards', [(icon_or_None, title, text)], opts)
        _, items, *o = b
        o = o[0] if o else {}
        out = []
        for i, it in enumerate(items):
            ic, t, s_ = (list(it) + [None, None])[:3]
            bub = f'<div class=bub>{icon(ic)}</div>' if ic else f'<div class="bub n">{i + 1}</div>'
            out.append(f'<div class="cardx {o.get("cls", "")}"><div class=hd>{bub}<b>{esc(t)}</b></div>' + (f'<span>{esc(s_)}</span>' if s_ else '') + '</div>')
        cols = o.get('cols', 2)
        gcls = ' g1' if o.get('grow') else ''
        return f'<div class="cards{gcls}" style="grid-template-columns:repeat({cols},1fr)">' + ''.join(out) + '</div>'
    if kind == 'table':           # ('table', headers, rows, template)  first column = key, others values
        _, hdr, rows, tpl = b
        out = [f'<div class=h>{esc(h)}</div>' for h in hdr]
        for r in rows:
            out += [f'<div class=k>{esc(r[0])}</div>'] + [f'<div class=v>{esc(x)}</div>' for x in r[1:]]
        return f'<div class=tbl style="grid-template-columns:{tpl}">' + ''.join(out) + '</div>'
    if kind == 'antenna':         # ('antenna', [(kind, title, text)])
        out = []
        for k, t, s_ in b[1]:
            out.append(f'<div>{antenna_svg(k)}<b>{esc(t)}</b><span>{esc(s_)}</span></div>')
        return '<div class=ant>' + ''.join(out) + '</div>'
    if kind == 'spacer':
        return '<div class=spacer></div>'
    if kind == 'raw':
        return b[1]
    raise ValueError(kind)

def html_doc(spec, k=1.0):
    a, ad, al, ab = ACC[spec.get('acc', 'blue')]
    h1cls = spec.get('h1cls', '')
    top = (f'<div class=top><div class=eyebrow><i></i>{esc(spec["eyebrow"])}</div>' +
           (f'<div class="tag{" ghost" if spec.get("tagghost") else ""}">{esc(spec["tag"])}</div>' if spec.get('tag') else '') + '</div>')
    head = top + f'<h1 class="{h1cls}">{esc(spec["h1"])}</h1>' + (f'<div class=sub>{esc(spec["sub"])}</div>' if spec.get('sub') else '')
    foot = (f'<footer><div class=l><img src="file://{FONT_DIR}/logo.png" alt=""><span>{esc(spec.get("foot", "Temporary Internet Leased Line and Event WiFi · 4K CCTV"))}</span></div>'
            f'<div><b>webpix.in</b> · +91 98184 06080</div></footer>')
    body = f'<main class="{spec.get("main", "")}">' + ''.join(render_block(x) for x in spec['body']) + '</main>'
    return (f'<!doctype html><html><head><meta charset=utf-8><style>{font_faces()}:root{{--a:{a};--ad:{ad};--al:{al};--ab:{ab};--k:{k}}}{CSS}</style></head>'
            f'<body>{head}{body}{foot}</body></html>')

CHECK_JS = """() => {
  const m = document.querySelector('main');
  let over = m.scrollHeight - m.clientHeight, who = over > 1 ? 'main' : '';
  for (const el of m.querySelectorAll('div')) {
    const d = el.scrollHeight - el.clientHeight;
    if (d > over) { over = d; who = el.className || el.tagName; }
    const w = el.scrollWidth - el.clientWidth;
    if (w > 2 && w > over) { over = w; who = 'W:' + (el.className || el.tagName); }
  }
  const h1 = document.querySelector('h1');
  const lh = parseFloat(getComputedStyle(h1).lineHeight);
  const sub = document.querySelector('.sub');
  const sl = sub ? Math.round(sub.getBoundingClientRect().height / parseFloat(getComputedStyle(sub).lineHeight)) : 0;
  return {over: Math.round(over), who, h1lines: Math.round(h1.getBoundingClientRect().height / lh), sublines: sl};
}"""

def render(specs, outdir, html_dir=None, only=None, kmin=0.80, kmax=1.40):
    """Render each spec at the largest type scale k (kmin..kmax) that does not overflow."""
    from playwright.sync_api import sync_playwright
    os.makedirs(outdir, exist_ok=True)
    report = {}
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page(viewport={'width': 1080, 'height': 1080}, device_scale_factor=1)
        for s in specs:
            if only and s['img'] not in only:
                continue
            hp = os.path.join(html_dir or outdir, s['img'] + '.html')
            def check(k):
                open(hp, 'w', encoding='utf-8').write(html_doc(s, k))
                pg.goto('file://' + hp)
                pg.evaluate('document.fonts.ready')
                return pg.evaluate(CHECK_JS)
            kfix = s.get('k')
            if kfix:
                best, r = kfix, check(kfix)
            else:
                lo, hi = kmin, kmax
                r = check(1.0)
                if r['over'] <= 3:
                    lo, best = 1.0, 1.0
                else:
                    hi, best = 1.0, kmin
                for _ in range(6):
                    mid = round((lo + hi) / 2, 3)
                    rm = check(mid)
                    if rm['over'] <= 3:
                        lo = best = mid
                    else:
                        hi = mid
                best = min(best, s.get('kcap', kmax))
                r = check(best)
            pg.wait_for_timeout(40)
            png = pg.screenshot(clip={'x': 0, 'y': 0, 'width': 1080, 'height': 1080})
            open(os.path.join(outdir, s['img'] + '-raw.png'), 'wb').write(png)
            r['k'] = best
            report[s['img']] = r
        br.close()
    return report

def export(raw_png, dest_base):
    """raw 1080 PNG -> {base}-1080.png (quantized), {base}-1080.webp, {base}-540.webp. Returns sizes."""
    im = Image.open(raw_png).convert('RGB')
    q = im.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    q.save(dest_base + '-1080.png', optimize=True)
    # WebP: pick the smaller of lossless and high-quality lossy for the 1080 version
    b1 = io.BytesIO(); im.save(b1, 'WEBP', lossless=True, method=6, quality=100)
    b2 = io.BytesIO(); im.save(b2, 'WEBP', quality=86, method=6)
    data = b1.getvalue() if len(b1.getvalue()) <= len(b2.getvalue()) * 1.15 else b2.getvalue()
    open(dest_base + '-1080.webp', 'wb').write(data)
    small = im.resize((540, 540), Image.LANCZOS)
    small.save(dest_base + '-540.webp', quality=84, method=6)
    return {k: os.path.getsize(dest_base + k) for k in ('-1080.png', '-1080.webp', '-540.webp')}
