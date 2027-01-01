# Package 20 content update for Claude

Content only. Apply on top of package 18 and package 19. Media is not in this zip.

Photo credits are optional (Ari, Jan 1 2027). Show credit in the detail view only when present; never hide an item for lack of credit.

This supersedes earlier instructions in packages 18 and 19 that excluded items because a photo credit was pending or missing. Where no photo credit is known, `photo_credit` is `null`. Do not invent a credit and do not display "Photo: pending". Gallery tiles still carry no words; known existing credits remain.

Other exclusions still stand: unverified facts, the off-site list, watermarked Getty and other legal exclusions, and private data. Josh Allen is not credited to Ari. Stadium Custom Kicks company pairs are not credited as Ari's design.

## Files

- `content/07_mcmc_additions.json` — append 23 confirmed Indianapolis Colts 2025 records to package 18 `content/07_mcmc.json` (`pairs`). All 23 are confirmed Ari designs. No photo credit is recorded for them, so each `photo_credit` is `null`. No cause or organization is recorded, so those fields stay empty. Includes 10 players who need a new player page, plus updated totals.
- `content/13_gallery_manifest_changes.json` — append the same 23 photos to the gallery and replace three previously missing favorite entries (orders 9, 16 and 20).
- `content/13_missing_gallery_images.json` — replaces the package 19 file. Status of each of the seven previously missing gallery images.
- `content/12_text_changes.json` — updated Home page counts and two statements about photo credits.

## Counts

- My Cause My Cleats: 419 → 442 photos; 306 → 329 confirmed pairs.
- Indianapolis Colts: 105 → 128 photos; 102 → 125 confirmed pairs.
- Gallery: 984 → 1007 entries. Three existing favorite entries now have images.
- No other MCMC records or portfolio images were found to be held only for a missing or pending photo credit. All portfolio photos already in the portfolio had credits. The three Pete Alonso photos once held for photographer credit (a3-p120, a3-p121, a3-p122) are already in the package 18 gallery.

## Seven previously missing gallery images

| Image | Result | Reason |
|---|---|---|
| Mike Evans gold 2021 | stays out | No file of the 2021 gold Mike Evans cleat was found. The existing Mike Evans photo shows his 2023 My Cause My Cleats pair. |
| Ronald Acuña Jr. Topps 2026 | included using existing image | The original filename does not exist. This favorite now uses the existing finished photo of the same Topps 2026 subject, already supplied in package 19 media. |
| Kyle Schwarber Schwarburger 2024 | stays out | No file of the Schwarburger 2024 cleats was found. The existing Schwarber photo shows his 2022 NLCS pair. |
| CJ Abrams cherry blossom 2024 | stays out | No file of the CJ Abrams cherry blossom 2024 cleats was found. The existing Abrams photo shows his 2024 All-Star alien pair. |
| a2-p019 | included using existing identical image | a2-p019 is byte-identical to a2-p018, which is already published and was supplied in package 19 media. This favorite now uses that file, with the inaccurate old caption corrected. The same photo also remains in the cleats category. |
| a1-p015 | stays out | The photo shows a child and is marked do not publish. Private content, not a photo-credit hold. |
| a2-p030 | included as new image | This particular angle shows only a purple cleat with white flowers and a gold sole. No baby photograph is visible in this frame, unlike the other angles of the same pair. The inaccurate old caption is corrected. No photographer is recorded for this photo. |

## Code that needs to allow missing credits

Remove any filter that hides an MCMC record or portfolio photo when its photo credit is empty. In the earlier working site these are `src/lib/mcmc.ts`, `src/data/gallery.ts` and `scripts/content-safety.mjs`. Alt text is still required.

## Media

24 new files, full resolution with metadata removed, are in `/workspace/ARI_SOLOMON_PERSONAL_BRAND/20_MEDIA_STAGING/`, mirroring site paths; `filelist.txt` lists them. They will land in the repo at `/media-staging/`, alongside the package 19 media. Image paths in this JSON start with `images/`; remove that first `images/` to get the site path. The Acuña and a2-p019 favorites reuse files already supplied with package 19.
