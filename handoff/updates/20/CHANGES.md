# Update 20 (fixed): full replacement files with the original filenames

Content only. This replaces the first update 20, whose files used new names (07_mcmc_additions.json, 13_gallery_manifest_changes.json, 12_text_changes.json). The build reads content by the original filenames, and the newest update folder that has a file wins, so those new-name files were never read.

Photo credits are optional (Ari, Jan 1 2027). Show a credit in the detail view only when one exists; never hide an item because it has no credit. Where no credit is known, photo_credit is null.

## Files in content/ (each is a complete replacement, same shape as the file it replaces)

- `07_mcmc.json`: replaces handoff/content/07_mcmc.json. Adds the 23 confirmed Indianapolis Colts 2025 records (photo_credit null), placed after the other Colts 2025 records. Counts updated: 442 photos, 329 confirmed pairs, 416 designed by Ari, 26 Stadium Custom Kicks. Indianapolis Colts: 128 photos, 125 confirmed pairs. Ten of these players get a new player page automatically: Ameer Abdullah, Austin Ajiake, Buddy Johnson, DJ Giddens, Daniel Jones, Durell Nchami, Jimmy Morrissey, Mekhi Blackmon, Riley Leonard, Ulysses Bentley IV.
- `13_gallery_manifest.json`: replaces handoff/content/13_gallery_manifest.json. Adds the same 23 Colts 2025 photos (orders 985 to 1007) and restores three favorites: order 9 Ronald Acuña Jr. Topps 2026 (existing finished photo), order 16 a2-p019 (uses the identical a2-p018 file, caption corrected), order 20 a2-p030 (new image, photo_credit null). 1007 entries, of which 1003 have an image. Still without an image: orders 8 (Mike Evans gold 2021), 11 (Kyle Schwarber Schwarburger 2024), 12 (CJ Abrams cherry blossom 2024), no files found; and 18 (a1-p015), which shows a child and stays out.
- `12_other_pages.json`: replaces handoff/content/12_other_pages.json. Home blocks 21 and 22 now say "329 confirmed pairs across 8 NFL teams." and "442 verified photos from the Colts, Vikings, Cowboys, Bills, Eagles, Commanders, Buccaneers, and Dolphins — browsable by team, player, year, and cause." Nothing else changed. (Claude's current Home page does not render these two blocks.)
- `13_missing_gallery_images.json`: same as the first update 20. Status notes only; the build does not read this file.

## Delete from the repo (obsolete new-name files)

- handoff/updates/20/content/07_mcmc_additions.json
- handoff/updates/20/content/13_gallery_manifest_changes.json
- handoff/updates/20/content/12_text_changes.json

## Media

No new media. All images used here are already in media-staging/images/.

## Local check (Jan 1 2027)

python3 build.py with these files in place: 326 pages reported (328 index.html files; was 316 / 318, the 10 new Colts player pages). MCMC data 419 -> 442. Gallery data 977 -> 1003 photos shown. a2-p030 present. 0 missing media references.
