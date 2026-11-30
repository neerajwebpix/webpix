# Working on webpix.in

- `public/` is the live site root for https://www.webpix.in. A push to `main` deploys it to production through Cloudflare Workers Builds (`npx wrangler deploy`, config in `wrangler.jsonc`). Push to `main` only when the owner has asked for the change to go live; otherwise use a branch.
- Static site, no build step. Links are root-relative clean URLs (`/services/page-name`, no `.html`). File and URL names are lowercase-hyphenated.
- Before every push: parse all changed HTML with a real parser (BeautifulSoup + lxml), check that every internal link and image resolves to a file in `public/`, and run `npx wrangler deploy --dry-run`.
- New or changed pages: unique title, meta description and canonical; add or update the `<loc>`/`<lastmod>` entry in `public/sitemap.xml`; cross-link from related pages with a lead-in sentence.
- When `public/assets/css/style.css` changes, bump the `?v=` query on its `<link>` in every page so browsers fetch the new file.
- Images are real files (WebP with JPG/PNG fallback in `<picture>`), with width/height, lazy-loaded below the fold. Never base64.
- GA4, Microsoft Clarity and Ahrefs Web Analytics snippets sit at the top of `<head>` on every page except `webpix-emailer01.html`.
- Facts, figures, client names and case-study details come only from the site owner. Never invent them.
- The core service is called "Temporary Internet Leased Line and Event WiFi".
- The repository is public: never commit tokens, passwords or private documents.
