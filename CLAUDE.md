# Working on webpix.in

- `public/` is the live site root for https://www.webpix.in. A push to `main` deploys it to production through Cloudflare Workers Builds (`npx wrangler deploy`, config in `wrangler.jsonc`). Push to `main` only when the owner has asked for the change to go live; otherwise use a branch.
- Static site. The one build step is the site search index: before every deploy (and every `--dry-run`), wrangler runs Pagefind (`build` in `wrangler.jsonc`, settings in `pagefind.yml`), which writes `public/pagefind/` (git-ignored, never edit or commit it). Links are root-relative clean URLs (`/services/page-name`, no `.html`). File and URL names are lowercase-hyphenated.
- Since 3 Dec 2026 the pages in `public/` are the redesigned site (generated once by the tools on branch `redesign-build-tools`). They are now the source of truth: edit them directly, keeping the shared header, footer and markup consistent across pages.
- Before every push: parse all changed HTML with a real parser (BeautifulSoup + lxml), check that every internal link and image resolves to a file in `public/`, and run `npx wrangler deploy --dry-run`.
- New or changed pages: unique title, meta description and canonical; add or update the `<loc>`/`<lastmod>` entry in `public/sitemap.xml`; cross-link from related pages with a lead-in sentence; give `<main>` the `data-pagefind-body` attribute so the page is searchable. Noindex pages (`/404`, `/search`) stay out of the sitemap and the search index.
- Every page loads `/assets/css/site.css` and `/assets/js/site.js` with a `?v=` query. When either file changes, bump that query in every page so browsers fetch the new file. (`/assets/css/style.css` belongs to the old design and is no longer used by any page.)
- Files under `/assets/img/` are cached as immutable for a year: a changed image needs a new file name.
- Every text link in `<main>` and the footer gets a mouse-click icon before its text, and clickable cards get a click badge, from the "Click cue" rules at the end of `site.css`. A new kind of clickable card must be added to the badge list there; a new dark section must set `--clk` to the light icon. Buttons and the top menu have no icon.
- A table wider than a phone screen goes inside `<div class="table-wrap">` (the homepage log uses `.log-wrap`): site.js then adds the "Swipe left to see more" hint, the edge shade and a one-time peek when the table overflows. Don't build a sideways-scrolling table any other way.
- Images are real files (WebP with JPG/PNG fallback in `<picture>`), with width/height, lazy-loaded below the fold. Never base64.
- GA4, Microsoft Clarity and Ahrefs Web Analytics snippets sit at the top of `<head>` on every page except `webpix-emailer01.html`.
- Facts, figures, client names and case-study details come only from the site owner. Never invent them.
- The core service is called "Temporary Internet Leased Line and Event WiFi".
- Site search: the footer of every page starts with the "Didn't find what you were looking for? Search this website" box (`.foot-search`); `/404` and `/search` have their own box in `<main>` instead. The form sends `?q=` to `/search`, whose inline script queries the Pagefind index and links results by clean URL.
- Keep the repository private, and never commit tokens, passwords or private documents.
