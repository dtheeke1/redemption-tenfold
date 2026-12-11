# Redemption TenFold Tattoo — website

A client website David built and maintains for Redemption TenFold Tattoo (Menominee, MI). David is not a programmer; the studio owner is not technical either and edits content himself through the admin page.

## Before you start (every time)
1. **`git pull` first.** The admin editor saves straight to `main` on GitHub, so the live repo changes without anyone touching David's Mac. Working from a stale copy will overwrite the client's edits.
2. Read this file, then the relevant section of `index.html` / `content.json` before changing anything.

## How to work with David
- Explain in plain language, with the reasoning.
- Never guess when something hasn't been decided (prices, hours, policies, artist details, copy). Ask.
- Site copy should be articulate and professional. No slang or gimmicks.

Live site: https://redemptiontenfold.com (GitHub Pages, served from the `main` branch, custom domain in `CNAME`).

## How the site works
- `index.html` — the whole public page (styles + scripts inline). The text inside it is only a fallback.
- `content.json` — the real content: hero text, about, styles, hours, contact, FAQ, and each artist (name, title, bio, credentials, portfolio link, photo list). The page loads this file on every visit.
- `admin/index.html` — browser editor for `content.json` and artist photo uploads. It saves straight to `main` through the GitHub API (password + a GitHub token stored in that browser).
- `images/` — artist photos, headshots, and `studio-reel.mp4` (+ poster) for the "Fresh From the Chair" section.
- `images/hero/` — the opening-screen animation ("From Stencil to Skin"). Each piece is a pair: `NAME-stencil.jpg` (gold linework on black) + `NAME-ink.jpg` (the real photo), both 900×1200 and cropped identically. The list of pieces, artist names and style labels is the `PIECES` list in `index.html`. Stencils are generated from the photo (edge detection), not drawn by hand.

## Other pages (built for search)
- `adam-zimmerman/`, `eric-ebbole/` — artist pages; `scar-cover-up-tattoos/` — scar & cover-up page.
- They are generated from `content.json` by `python3 tools/build_pages.py` (also rewrites `sitemap.xml` and `robots.txt`). Artist pages also re-read `content.json` when they load, so admin edits show without a rebuild — but re-run the script after big content changes so Google sees the new text.
- Adding a new artist means: a new key in content.json, a new card in index.html, and an entry in `ARTISTS` in the build script.
- `images/wall/` — small (480px) copies of the opening-screen photo wall, so the first screen loads fast. The list is `WALL_DEFAULT` in index.html.

## SEO notes
- Business details for Google (address, hours, map location, areas served, artists) are in the JSON-LD block at the top of index.html. Keep them identical to Google Business Profile, Facebook, Yelp and Vagaro (same name, address, phone).
- Target searches: tattoo shop Menominee MI (already #1), Marinette WI (across the bridge), artist names, scar/cover-up tattoos.
- Don't add review stars to the structured data — Google ignores self-published ratings on a business's own site.

## Rules
- The repo is PUBLIC. Never commit keys, tokens, passwords, customer info or anything private.
- `content.json` is the live content of a real business. Don't rename or restructure its keys — the admin editor and `index.html` both depend on its shape. Adding a new optional key is fine if both sides handle it being missing.
- Nothing goes to `main` without David's approval — `main` is the live site. Work on a branch and preview first.
- Ask before anything that costs money, deletes data, or changes the live site.
- Never put made-up reviews or testimonials on the site. Real ones only (see `reviews` below).

## Optional content.json keys the page understands
- `reviews`: `[{ "text": "...", "name": "First L.", "source": "Facebook", "stars": 5 }]` — when present, real review cards show in the Reviews section; when absent, a "read our reviews" invite shows instead. Leave out `stars` for Facebook reviews (Facebook uses "recommends", not stars) — cards then show "Recommends". (Not editable in the admin yet.)
- `reviews_summary`: e.g. `"96% recommend · 17 Facebook reviews"` — shown big beside the Reviews heading. Update it from the studio's Facebook Reviews tab when the numbers change.
- Reviews were copied from the studio's public Facebook Reviews tab (Dec 2026). Shown as first name + last initial. Only use reviews about current artists.

## Preview → live ("the swap")
1. Changes are built on a branch (e.g. `redesign-preview`) and shown on a private preview link.
2. After approval: merge the branch into `main` (GitHub → Pull requests → New → base `main`, compare branch → Merge). Pages republishes in about a minute.
3. Hard-refresh redemptiontenfold.com and spot-check: galleries, lightbox, FAQ, map, booking links, mobile menu.
4. To undo: GitHub → the merge commit → Revert.

## Image notes
- Large photos (over ~1 MB) slow the page. Keep uploads around 2000px on the long side. iPhone HEIC photos should be exported as JPG first.
- The page hides any photo listed in `content.json` that fails to load, so a typo in a filename won't show a broken box.

## Open items
- **Web store.** The owner wants a "Store" tab to sell his own products, which he manages himself (products, prices, payments, sales) with little ongoing work for David. It should look like part of the site but run on its own platform. Platform not chosen yet. Ask David before picking one or spending money.
