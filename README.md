# Pisina Prokat - Spartakos (Attica)

Sixth pools site: prefab pools all over Attica, 70 pages in Greek and English (35 per language).

- Generator: `python3 src/build.py` rewrites `site/` (commit `src/` and `site/`).
- Content: `src/pages_el*.py` and `src/pages_en*.py` (same keys in both languages):
  part 1 home/projects/FAQ/contact/privacy, part 2 Attica areas (hub + 10 areas), part 3 pool types, part 4 guides.
- Photos: `src/photos/` + captions in `src/photos.py` (alt, figcaption, ImageObject, image sitemap).
- Deploy: Cloudflare Workers Builds, worker `pisina-attiki` (`wrangler.jsonc`, `worker.js`). Push to `main` = deploy.
- `SITE_URL` in `wrangler.jsonc` is a guess until the real address is known; then rebuild, push, and set `REDIRECT` to "on".
- Quote form: POST /api/lead, emailed via Cloudflare Email Routing to pisina.gr@gmail.com (same as the other pool sites).

Builds: push to `main` starts Cloudflare Workers Builds through the Cloudflare GitHub app. If a push gets no "Workers Builds" check on GitHub, the app link is broken (happened 2026-12-04, reconnected 2026-12-06): GitHub → Settings → Applications → Cloudflare Workers and Pages.
