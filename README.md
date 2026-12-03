# webpix.in

Source of [www.webpix.in](https://www.webpix.in), the website of Webpix Consultancy Services Pvt Ltd.

## How it goes live

- `public/` is the website exactly as it is served. Every file in it is published as-is.
- The site runs on a Cloudflare Worker with static assets. `wrangler.jsonc` tells Cloudflare to serve `public/`, use `404.html` for missing pages, and handle clean URLs (no `.html`).
- The Worker is connected to this repository with **Cloudflare Workers Builds**. Every push to `main` deploys the site automatically, usually within a minute or two.
- `public/_headers` sets browser caching and `public/_redirects` holds the 301 redirects from old URLs.
- The design (live since 3 December 2026) is shared by every page: `assets/css/site.css`, `assets/js/site.js`, the fonts in `assets/fonts/` and the logos in `assets/brand/`.

## Making a change

1. Edit or add files under `public/` (pages, images, `sitemap.xml`).
2. Commit and push to `main`.
3. Check the build in Cloudflare: Workers & Pages → the Worker → **Deployments**.

Pushing to any other branch does not change the live site.

## If something goes wrong

- A failed build changes nothing: the previous version stays live.
- To undo a bad change, revert the commit and push, or roll back to an earlier version in Cloudflare under **Deployments**.

## Do not commit

This repository is public. Never add API tokens, passwords or private documents.
