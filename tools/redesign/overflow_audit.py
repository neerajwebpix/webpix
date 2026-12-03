"""Find pages on /new that scroll sideways on phones, and the elements that stick out."""
import json, sys, glob, os
from playwright.sync_api import sync_playwright
ROOT='/home/claude/webpix/public/new'
pages=sorted('/new/'+os.path.relpath(f,ROOT)[:-5].replace('index','').rstrip('/') for f in glob.glob(ROOT+'/**/*.html',recursive=True))
pages=[p if p!='/new/' else '/new/' for p in pages]
import os as _os
EXTRA_CSS=_os.environ.get('EXTRA_CSS','')
widths=[int(w) for w in (sys.argv[1:] or ['360','390'])]
JS="""() => {
 const vw = document.documentElement.clientWidth, out = [];
 const sw = document.documentElement.scrollWidth;
 if (sw <= vw) return {sw, vw, culprits: []};
 for (const el of document.querySelectorAll('body *')) {
   const r = el.getBoundingClientRect();
   if (r.width === 0 || r.height === 0) continue;
   if (r.right > vw + 1) {
     // contained by a scrolling/clipping ancestor (e.g. a table wrapper)? then it can't widen the page
     let a = el.parentElement, contained = false;
     while (a && a !== document.documentElement) { const ox = getComputedStyle(a).overflowX; if (ox !== 'visible') { contained = true; break; } a = a.parentElement; }
     if (contained) continue;
     // keep only the outermost offender of each branch
     let p = el.parentElement, parentAlso = false;
     while (p && p !== document.body) { const pr = p.getBoundingClientRect(); if (pr.right > vw + 1) { parentAlso = true; break; } p = p.parentElement; }
     if (!parentAlso) out.push((el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') + (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\\s+/).join('.') : '')) + ' right=' + Math.round(r.right) + ' w=' + Math.round(r.width));
   }
 }
 return {sw, vw, culprits: out.slice(0, 8)};
}"""
res={}
with sync_playwright() as p:
    b=p.chromium.launch()
    for w in widths:
        ctx=b.new_context(viewport={'width':w,'height':800}, device_scale_factor=1, is_mobile=True, has_touch=True)
        pg=ctx.new_page()
        for path in pages:
            pg.goto('http://127.0.0.1:8810'+path, wait_until='load')
            if EXTRA_CSS: pg.add_style_tag(content=EXTRA_CSS)
            r=pg.evaluate(JS)
            if r['sw']>r['vw']: res.setdefault(path,{})[w]=r
        ctx.close()
    b.close()
print(f'{len(pages)} pages checked at widths {widths}; {len(res)} overflow')
from collections import Counter
cnt=Counter()
for path,d in res.items():
    for w,r in d.items():
        for c in r['culprits']: cnt[c.split(' right=')[0]]+=1
print('most common culprits:'); [print(f'  {n:3d}  {c}') for c,n in cnt.most_common(25)]
json.dump(res,open('/tmp/overflow.json','w'),indent=1)
