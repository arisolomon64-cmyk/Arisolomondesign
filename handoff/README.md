# arisolomondesign.com: design fix-up package (Jan 1, 2027)

Claude owns both the design and the build. Two steps:

## Step 1: Claude Design

Give Claude Design this package with `PROMPT_CLAUDE_DESIGN.md`. It fixes and finishes the design with all of our content, keeping its original design system and the MainAJ homepage as the base, and exports again in the same format as last time: plain HTML per page, screenshots at desktop 1440 and phone 390, assets, and `HANDOFF.md`.

## Step 2: Claude Code

Give Claude Code Claude Design's export from step 1 plus this package, with `PROMPT_CLAUDE_CODE.md`. It builds the production site from the export and `content/`, matching the design exactly, with no added sections or restyling. Output is a static, git-ready project for Netlify. Ari's assistant runs deploys and the domain. Full-resolution images use the same filenames as `images/` and are swapped in at deploy.

## What's in this package

- `README.md`: the two steps.
- `PROMPT_CLAUDE_DESIGN.md`: step 1 brief.
- `PROMPT_CLAUDE_CODE.md`: step 2 brief.
- `ISSUES.md`: numbered problems in the current build, with screenshot references.
- `content/`: all publication-safe content (see `content/00_CONTENT_INDEX.md`).
- `images/`: web-preview copies of every referenced image, mirroring the site's own paths (for example `images/images/mcmc/...` is the site path `/images/mcmc/...`, and `images/redesign/...` is `/redesign/...`). Gallery and content images are about 440 px on the long edge; key hero and feature images (AJ Brown hero, speaking background, Ari photos, case-study lead images, the 12 homepage players) are up to 1200 px. Partner and press logos and the new Ari Solomon logo files (`images/logo/`) are included. **The full-resolution originals stay with us and are swapped in at deploy, using the same filenames.**
- `video/`: `altcast-quote-wide.mp4` (the 10.6 s MLB Network Alt-Cast quote clip), its poster `altcast-quote-wide-poster.jpg`, and `ari-solomon-mlb-altcast-2022-full-segment-poster.jpg` (poster for the full segment). The full segment video (about 94 MB) stays with us and is added at deploy.
- `screenshots/ari_phone/`: Ari's three iPhone screenshots.
- `screenshots/current_build/`: current build, desktop 1440 and phone 390.
- `screenshots/original_design/`: Claude Design's original screenshots.

## Firm gallery rule (Ari, Jan 1, 2027)

ANY gallery on the site (Work gallery, MCMC hub and team pages, case-study galleries, Topps, Braves, About photo grids, etc.): clean photos only, no words on tiles; details and photo credit in the tap/click view.
