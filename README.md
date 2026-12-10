# Redemption TenFold Tattoo — website (read me)

Live site: https://redemptiontenfold.com (GitHub Pages, served from the `main` branch, custom domain in `CNAME`).

## How the site works
- `index.html` — the whole public page (styles + scripts inline). The text inside it is only a fallback.
- `content.json` — the real content: hero text, about, styles, hours, contact, FAQ, and each artist (name, title, bio, credentials, portfolio link, photo list). The page loads this file on every visit.
- `admin/index.html` — browser editor for `content.json` and artist photo uploads. It saves straight to `main` through the GitHub API (password + a GitHub token stored in that browser).
- `images/` — artist photos, headshots, and `studio-reel.mp4` (+ poster) for the "Fresh From the Chair" section.
- `images/hero/` — the opening-screen animation ("From Stencil to Skin"). Each piece is a pair: `NAME-stencil.jpg` (gold linework on black) + `NAME-ink.jpg` (the real photo), both 900×1200 and cropped identically. The list of pieces, artist names and style labels is the `PIECES` list in `index.html`. Stencils are generated from the photo (edge detection), not drawn by hand.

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
