# arisolomondesign.com

Ari Solomon's personal website ([arisolomondesign.com](https://arisolomondesign.com)): a speaker-first site for a designer, speaker, and Yeshiva Rabbi. Plain HTML, CSS and a little JavaScript. No framework, no analytics, no tracking, no email address on any page.

Site rules are in **`CLAUDE.md`**. Read it before changing anything.

## Build

    python3 build.py

- **Build command:** `pip install -q -r requirements.txt || true; python3 build.py` (Python 3.8 or newer)
- Pillow (in `requirements.txt`) is used to make sharp gallery previews from the full-size photos. Without it the build still works and uses the full-size photos instead.
- **Publish folder:** `dist/`
- Netlify settings are in `netlify.toml`. Netlify only needs to be connected to this repo.

Preview locally: `cd dist && python3 -m http.server 8000`, then open http://localhost:8000.

## How content gets onto the site

The build reads content straight from the handoff folders. Nothing is copied by hand.

- `handoff/content/` is the original verified package.
- `handoff/updates/<n>/content/` are later updates. If the same filename exists in more than one place, **the highest number wins**. To update content, add a new numbered folder (or edit a file) and rebuild.
- `CARD_DISPLAY.json` in an update folder (beside `content/`) sets featured project cards (`featured_tier` 1 or 2) and the brand logos shown on cards.
- New kinds of content files need a few lines in `pages.py` to be used. Update 19's files are all wired in.

## How photos and video get onto the site

The build layers media into `dist/`, later layers replacing earlier ones:

1. `handoff/images/` and `handoff/video/` (small previews)
2. `public/` (fonts and anything site-only)
3. `media-staging/` (full-size photos and all video)

So full-size files replace the previews automatically, under the same paths. To add or replace a photo or video, put it in `media-staging/` at its site path and rebuild.

The build also makes a 900 px preview of every photo under `/thumbs/`, resized from the full-size file, for gallery tiles and cards. The full-size photo loads when a visitor opens the detail view. Logos use the handoff previews.

## Folder map

```
.
├── CLAUDE.md          Site rules
├── README.md          This file
├── REPORT.md          What was built, checks run, what is still missing
├── build.py           Page shell, shared components, content and media loading
├── pages.py           One template per page type
├── src/               site.css, site.js, timeline and scroll-story code
├── public/            Fonts and site-only files, copied as-is
├── _redirects         Netlify 301 redirects (old-site URLs from updates/19, plus shortcuts)
├── netlify.toml       Build command and publish folder
├── design/            Design reference: tokens, components, screenshots
├── handoff/           Verified content, updates, preview images
├── media-staging/     Full-size photos and video, mirroring site paths
└── dist/              Build output (not committed)
```

## Forms

`/invite` (form name `booking`) and `/contact` (form name `contact`) use Netlify Forms with a honeypot field. Netlify detects them at deploy. Submissions go to `/invite/thanks` and `/contact/thanks`.

## Rules the templates enforce

- Gallery tiles are photos only at rest. On desktop a short caption fades in on hover. Player, team, year, cause and photo credit appear in the detail view that opens on tap or click (Escape closes, arrow keys and swipe move, focus is trapped).
- A photo credit is shown when one exists. A photo or project is never hidden because it has no credit.
- My Cause My Cleats: pairs marked `Stadium Custom Kicks` are described as "A Stadium Custom Kicks pair." and never credited to Ari.
- Gallery entries marked `image_available: false`, and any image file that is missing, are left out at build time.
- YouTube videos load only after the visitor presses play.
- The footer credit and the main call to action are set once in `build.py` (`FOOT_CREDIT`, `INVITE`).

## Deploys

This project does not deploy itself and does not touch DNS or the domain. Ari's assistant connects Netlify and handles deploys. Never commit credentials.

## How updates work

Content updates go in `handoff/updates/<n>/`. Read `CHANGES.md` first. Full-size media goes in `media-staging/`, mirroring the site paths. Rebuild with `python3 build.py` after an update.
