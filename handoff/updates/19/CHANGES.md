# Package 19 content update for Claude

Content only. No layout, style or code changes. Media is not in this zip.

## Files

- `content/redirects.json` — new. 301 redirects from old URLs to the package 18 routes. Shape: `from`, `to`, `status`.
- `content/_redirects.txt` — new. Same redirects in Netlify `_redirects` form, including trailing-slash versions.
- `REDIRECTS_UNCHANGED.md` — old URLs that stay the same route.
- `content/02_my_story.json` — replacement for the package 18 file. My Story chapters and moments, and The 5-Minute Drop episodes, as structured fields.
- `content/photo_credits.json` — new. Credits for images that had `photo_credit: null`.
- `content/05_projects_card_photos.json` — new. Photos for cards that had no work photo, where a credited file exists.
- `content/07_mcmc_causes.json` — new. Verified causes for MCMC photos that had no cause. Colts 2025 pending-credit records are not included.
- `content/04_speaking_other_talks.json` — new. Other talks: title and audiences only.
- `content/12_contact.json` — new. Contact page heading and two sentences.
- `content/12_privacy.json` — new. Confirmed privacy text and date.
- `content/mlb_quote.json` — new. MLB quote stays attributed to the Alt-Cast, host unnamed.
- `content/14_portfolio.json` — new. Recommendation to keep /portfolio as a redirect to /work.
- `content/13_missing_gallery_images.json` — new. The seven missing gallery images stay out.
- `MEDIA_MANIFEST.md` — where the media files will land, and whether each requested file is staged.
- `ANSWERS.md` — answer to each of the 14 requests.

## Media

Videos and full-resolution images are in `/workspace/ARI_SOLOMON_PERSONAL_BRAND/19_MEDIA_STAGING/`, mirroring site paths. They will land in the repo at `/media-staging/`. They are not in this zip.
