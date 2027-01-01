# CLAUDE.md

Personal brand site for Ari Solomon: designer, speaker, and Yeshiva Rabbi. The site is **speaker-first**. Main call to action everywhere: **Invite Ari to Speak**.

This repo is the production build. Do not start from a blank design. Follow the rules below.

The original step-2 brief is `handoff/PROMPT_CLAUDE_CODE.md`. If this file and that brief differ on paths, this file wins: design lives in `design/`, verified content lives in `handoff/content/`.

## Sources of truth

- **Design:** Claude Design's export under `design/` (HTML per page, screenshots, assets, `HANDOFF.md`). Match it exactly: same layout, type, colors, spacing, components, and responsive behavior on desktop and phone. **No added sections and no restyling.** Do not add banners, spotlight strips, or new sections. Do not change the design to fit content; use the design's own patterns. If content has no place in the design, list it in the final report instead of inventing a section.
- **Content:** `handoff/content/` is the original verified package. Later content updates live in `handoff/updates/<n>/`; read `CHANGES.md` first. Content is verified. Never invent facts, names, numbers, quotes, testimonials, dates, or past talks. See `handoff/content/00_CONTENT_INDEX.md`. Timeline date labels stay exactly as given.
- **Images and video:** `handoff/images/` and `handoff/video/` hold small previews. Full-resolution media lives in `/media-staging/`, mirroring the site paths (for example `/media-staging/videos/press/ari-solomon-mlb-altcast-2022.mp4` is the file for site path `/videos/press/ari-solomon-mlb-altcast-2022.mp4`). When building, copy or move those files to the matching public paths, replacing the small previews under the same filenames.

## Galleries

Every gallery on the site shows **clean photos only**, with **no words on tiles**: no team/year eyebrow, no player name, no cause, no photo credit, no caption, and no caption gradient over the photo. This includes the Work gallery, MCMC hub and team pages, case-study galleries, Topps 2026, Braves Players' Weekend, About photo grids, and any other photo grid.

**Hover caption (Ari, Jan 1 2027).** On desktop, rolling over a tile fades in a short caption (what it is, and "See the full project" when it has a project page). Tiles at rest, and all tiles on phones, stay photo-only. The cursor is a normal pointer, not a magnifying glass.

Tapping or clicking a photo opens the design's detail view (lightbox) with the details (player, team, year, cause, caption). Show a photo credit there only when one exists. Keyboard and screen-reader accessible: focus trap, Escape to close, arrow keys to move, alt text on every image.

**Photo credits are optional (Ari, Jan 1 2027).** Show a credit in the detail view only when one exists, and never hide a photo, pair, or project because it has no credit. Do not invent a credit, and do not display "Photo: pending".

Keep the design's scalable patterns for the large collections (filters, progressive loading, team pages).

## Brand and content rules

1. Speaker-first. Present Ari as a speaker, not a freelance designer and never as a salesman.
2. Homepage: keep the MainAJ homepage as the base. Headline, exact: "Every athlete and every brand has a story. I design the pair they tell it in." Signature right after "tell it in."
3. Look: gold `#C9A96E` primary (hover `#D4BA85`); Carolina blue `#56B4E9` only as a secondary accent; base `#08080A` and `#F7F7F5`; Fraunces for headlines, Inter for body. Calm and organized.
4. Gallery tiles have no words on the pictures (see Galleries).
5. Photos: Ari must wear his kippah in any hero or background photo. No watermarked images (no watermarked Getty).
6. Words: use "Yeshiva Rabbi". No "Ari's role" labels, and no "Design: Ari Solomon" labels. Ari designs; Stadium Custom Kicks artists paint. Never say Ari painted.
7. Credit: in My Cause My Cleats, only pairs marked `designed_by_ari` are Ari's designs. Pairs marked `Stadium Custom Kicks` are company work and must never be credited to Ari.
8. Logos: official full-color logos on black, no tiles. Logo wall heading: "Teams & brands I've partnered with".
9. Footer, exact: "Cleats produced and hand-painted by Stadium Custom Kicks artists."
10. Video: team or network videos are embeds only. Exception: the MLB Network Alt-Cast interview is self-hosted (`handoff/video/`).
11. No analytics. No email address on the site. Contact and invite forms use Netlify Forms.
12. Press: items that name Ari come first (items 1 to 16 in `handoff/content/09_press.json`), then coverage of his designs.
13. Facts: never invent facts, numbers, quotes, testimonials, dates, or past talks.
14. Off the site: Skubal and the Tigers, Adames, the Godwin cause, Team Israel Olympics, the SCK "90%" figure, the Brady videos, D17, Josh Allen, the SBJ Tatis item, watermarked Getty images. Absolutely Ridiculous Gloves: a quiet mention only.
15. Private data stays out: no customer contact details, financials, private links, family details, or credentials.

## Images and video

- `handoff/images/` and `handoff/video/` hold web previews and the quote clip. Full-resolution media is in `/media-staging/`. When building, copy or move those files to the matching public paths, replacing the small previews under the same filenames.
- Follow the latest `handoff/updates/<n>/CHANGES.md` for gallery images that stay out. Leave out an entry only when its image file is missing or the update says to keep it off the site, not because a photo credit is missing.
- Package 20 adds the 23 Colts 2025 records that earlier packages held back for a pending photo credit. Include them. A missing credit is not a reason to hide a photo, pair, or project.
- Do not invent a photo credit. Some case-study images are marked `(photo credit not shown on page)`.

## Quality

- Responsive from small phones to large desktops, with no horizontal scrolling at 390 px.
- Accessible: semantic HTML, alt text, visible focus, sufficient contrast, labeled form fields, reduced-motion support.
- Fast: lazy-load images below the fold, responsive image sizes, progressive gallery loading, self-hosted fonts as in the design.
- Keep the 301 redirects from old URLs (route list in `handoff/PROMPT_CLAUDE_DESIGN.md`).

## Hosting and deploys

- Static output, deployed to Netlify (already hosts arisolomondesign.com).
- Ari's assistant runs deploys and the domain. Do not deploy, and do not change DNS or the domain.
- Never commit credentials, API keys, tokens, or `.env` files.

## Deliverable

A git-ready project whose `README.md` states the build command and the output directory, plus a short report: pages built, any content that had no place in the design, and any rule you could not meet.
