# Go-live, 3 December 2026

- `assemble.py`: replaced the old pages in `public/` with the `out-prod` build: minified pages (minify-html, scripts
  untouched), new assets added beside the old ones (CSS via rcssmin), redirect chains collapsed, `/new` -> root
  redirects, cache rules, and `sitemap.xml` with each page's content images.
- `validate_public.py`: parser checks on the final `public/` (links, anchors, images, analytics at the top of
  `<head>`, canonicals, JSON-LD, redirects in one hop, sitemap) plus every URL from past sitemaps.
- `mindiff.py`: screenshots every page minified vs unminified at 390 and 1366 px and compares pixels.
- `browser_audit.py`: sideways scroll, script errors, broken images and lazy-loading placement at several widths.

Paths are the session workspace's (`/home/claude/...`); adjust before reuse.
