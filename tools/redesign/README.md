# Redesign build tools (design D)

Generator for the overhauled webpix.in. It reads the live pages in `public/`, re-renders them in the new
template and writes either the noindex preview (`public/new/`) or the go-live build.

    python3 build.py preview   # -> public/new/  (noindex, nofollow; no analytics, canonical, schema or sitemap)
    python3 build.py prod      # -> out-prod/    (canonical, analytics first in <head>, JSON-LD)
    python3 validate_new.py preview|prod
    python3 ig_retheme.py      # re-render the page infographics into static/img/diagrams/

- `seo_map.py`: title, meta description and H1 for every page, and the three URLs merged into
  `/services/urgent-temporary-internet-for-event-india` (301s at go-live).
- `urgent.py`: the consolidated urgent page, built from the four live pages.
- `convert.py`: every other page; `home.py`: the homepage; `lib.py`: head, nav, footer, links.
- `vendor/`: shared content and the infographic engine these scripts import. The scripts were written
  for the session workspace and use its absolute paths (`/home/claude/work/...`); adjust them before
  running anywhere else.

Nothing in this branch is deployed: Workers Builds deploys `public/` from `main` only.
