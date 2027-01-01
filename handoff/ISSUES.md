# ISSUES: current redesign build vs. Claude Design's original design

Reviewed Jan 1, 2027 (Asia/Jerusalem). Current build = the redesign preview after the content fill (all 984 gallery photos, MCMC, press, partners added). Ari looked at it on his phone and said it "looks like it all got screwed up again."

Screenshots:
- `screenshots/ari_phone/`: Ari's own iPhone screenshots (issues 1 to 3).
- `screenshots/current_build/`: the current build at desktop 1440 and phone 390, full page. Very tall pages are split into `_part01`, `_part02` ... from top to bottom. Phone full-page shots are slightly wider than 390 px because the pages overflow sideways (issue 4).
- `screenshots/original_design/`: Claude Design's original export screenshots (desktop-1440 and phone-390). `MainAJ` is the chosen homepage.

## Ari's phone screenshots (fix these first)

**1. Gallery tiles have words on the pictures. FIRM RULE: clean photos only, in ANY gallery.**
- Page: Work gallery, My Cause My Cleats filter, phone. Same pattern on the Work gallery (all categories), the MCMC hub and team pages, case-study galleries, Topps 2026, Braves Players' Weekend, and the About photo grids.
- Screenshot: `screenshots/ari_phone/ari-phone-3_mcmc-gallery-text-over-photos.webp`; also `current_build/work-gallery-mcmc_phone-390_full*.webp` and `current_build/work-gallery_desktop-1440_full.webp`.
- What's wrong: every tile has a team/year eyebrow, the player name and the photo credit laid over the photo, often on a dark gradient. On phone the text covers the cleats and the tiles are unreadable. Some tiles are so dark the photo barely shows.
- What it should be: this applies to ANY gallery on the site (Work gallery, MCMC hub and team pages, case-study galleries, Topps, Braves, About photo grids, etc.): clean photos only, no words on tiles. No team/year eyebrow, no player name, no cause, no photo credit, no gradient caption over any gallery tile. Tapping or clicking a photo opens a detail view (lightbox) that shows the player, team, year, cause and the photo credit. That keeps the "photo credit on every image" rule. Claude's original gallery (`original_design/phone-390/WorkGalleryMobile.webp`, `original_design/desktop-1440/WorkGallery.webp`) is a clean mosaic of photos with nothing written on them.

**2. Phone homepage hero: text sits on top of the AJ Brown photo.**
- Page: Home, phone. Screenshot: `screenshots/ari_phone/ari-phone-2_mobile-hero-text-over-photo.webp`, `current_build/home_phone-390_full.webp`.
- What's wrong: the headline, intro paragraph, buttons, "Pause motion" and the photo caption/credit are laid over the photo and cover AJ Brown and Ari. The caption collides with the content at the bottom. It feels cramped.
- What the design intended: in `original_design/phone-390/MainAJMobile.webp` the AJ Brown photo is a large, clean image at the top, and the eyebrow, headline, intro and buttons sit BELOW it on the dark background, with nothing written over the photo.

**3. Phone "As seen on" logos are tiny and dim; the MLB quote video is a tiny thumbnail.**
- Page: Home, phone. Screenshot: `screenshots/ari_phone/ari-phone-1_press-logos-and-mlb-quote.webp`.
- What's wrong: the press logos are shrunk into two sparse rows, small and dim, and can't be read. In the MLB Network quote section the quote fills the width and the video is squeezed into a tiny thumbnail on the right; the caption "Press play to hear it (10 seconds, with sound). Video: MLB Network Alt-Cast" wraps awkwardly beside it.
- What the design intended: `original_design/phone-390/MainAJMobile.webp` shows readable press logos in a balanced grid, and the quote followed by the video player at full content width below it.

## Site-wide

**4. Phone pages scroll sideways.** At a 390 px viewport the page is wider than the screen on every phone page checked: home 422, speaking 403, media 498, and most others 443 px. Nothing should overflow horizontally.

**5. Phone footer columns collide.** The footer link columns are squeezed together: "SPEAKING" runs into the next label and "FOLLOW" is cut off (`current_build/home_phone-390_full.webp`, bottom; same on partners, invite and other pages). The footer needs a stacked or two-column phone layout.

**6. Sections added that are not in Claude's design.** The content fill added an MCMC spotlight strip on the homepage ("306 confirmed pairs across 8 NFL teams" with two buttons; `current_build/home_desktop-1440_full.webp`, `home_phone-390_full.webp`) and a large MCMC spotlight panel with team counts and buttons on the Work projects view (`current_build/work-projects_desktop-1440_full.webp`, `work-projects_phone-390_full.webp`). Neither exists in the original design. MCMC should be reachable through the design's own navigation and Work/gallery patterns, not through new banners.

**7. Gallery controls and density drifted.** The gallery now has two rows of category pills, team and year dropdowns, a search box, a Reset button and a "Showing 36 of 429..." line above the grid, and the tiles carry text (issue 1). Keep filters, but in the design's calm pill style, and keep the mosaic clean. The gallery must still hold all 984 photos (429 MCMC) with progressive loading.

## Home

**8. Notable players on phone: three cramped columns.** Cards are small, and the meta line wraps ("NBA · TRAIL BLAZERS · 2022" broken over lines). Use a phone layout that keeps cards large enough to read (the original phone design uses larger cards).

**9. Speaking band on phone: two narrow columns.** The flagship keynote and the formats list sit side by side in narrow columns; "Live design session" and other lines wrap heavily. Stack them on phone.

**10. Story band on phone is cramped.** A small photo on the left with the heading and paragraph squeezed to the right; the credit wraps. Stack photo and text on phone.

**11. Partner logo wall on phone is crowded and uneven.** Logos vary wildly in size, rows are tight, and some logos nearly touch or overlap (`current_build/home_phone-390_full.webp`, `current_build/partners_phone-390_full.webp`). The wall should be calm and evenly spaced, official full-color logos on black, no tiles.

**12. Desktop MLB quote section.** On desktop the quote and the video sit side by side and look acceptable, but the video should be large enough to watch comfortably, and the quote should not look faded. Keep the design's balance.

## Work

**13. Work projects on phone: three narrow columns.** Project cards are squeezed into three columns, so titles, descriptions and credits wrap into thin strips (`current_build/work-projects_phone-390_full.webp`). The original phone Work page uses two columns (`original_design/phone-390/WorkMobile.webp`).

**14. Some project cards show a logo instead of a photo.** Alex Cora, Edwin Díaz, Carlos Carrasco, Oneil Cruz and Jazz Chisholm (Bahamas) show team or brand logos, Jonathan India shows a Sports Illustrated logo, and The 5-Minute Drop shows the Instagram logo. Project cards should show the work. Where no verified photo exists, use a designed text card in the design's card style rather than an unrelated logo.

**15. Seven gallery images are broken.** These favorites point at files that do not exist: Mike Evans (`/redesign/cleats/mike-evans-gold-2021.webp`), Ronald Acuña Jr. (`/redesign/cleats/ronald-acuna-jr-topps-2026.webp`), Kyle Schwarber (`/redesign/cleats/kyle-schwarber-schwarburger-2024.webp`), CJ Abrams (`/redesign/cleats/cj-abrams-cherry-blossom-2024.webp`), and three portfolio shots (`a2-p019`, `a1-p015`, `a2-p030`). They are flagged `image_available: false` in `content/13_gallery_manifest.json`.

## Media

**16. Press list on phone: headline column one word wide.** Each row puts the outlet logo on the left and the headline in a narrow right column, so headlines wrap one or two words per line and rows become very tall (`current_build/media_phone-390_full_part01.webp`). The original phone Media page stacks the logo above the headline across the full width (`original_design/phone-390/MediaMobile.webp`).

**17. "As seen on" logos on the Media page, phone** are tiny and dim, same as issue 3.

## Speaking, About, My Story, case studies

**18. Speaking page phone: the facts strip overlaps.** The "Audiences / Length / Delivery / Based in" strip is laid out in columns that collide on phone; text overlaps ("universities" runs into the next column) (`current_build/speaking_phone-390_full.webp`). The keynote and takeaways block is also two narrow columns.

**19. Speaking page phone hero: text over the background photo** with low contrast in places, similar to issue 2. Keep text readable and the photo visible.

**20. Invite page phone: two cramped columns.** The intro text and the form sit side by side, so the intro is a narrow strip and the form fields are narrow (`current_build/invite_phone-390_full.webp`). Stack them on phone. The original invite design (`original_design/phone-390/InviteMobile.webp`) is the reference.

**21. About, My Story and case-study pages** keep most of the design, but inherit the sideways overflow (issue 4), the footer collision (issue 5) and, where they show photo grids, text on tiles (issue 1). About photo grids must be clean photos with details and credit in the tap view.

## MCMC hub and team pages

**22. MCMC hub and team pages on phone** are very long, with stacked filter dropdowns (team, year, cause, charity, player) taking a full screen before any cleat, and cards that repeat "CREDIT / Made by Stadium Custom Kicks" labels (`current_build/mcmc-hub_phone-390_full_part02.webp`, `current_build/mcmc-team-colts_phone-390_full_part02.webp`). Filters should be compact, photos clean (issue 1), and no "role"/"credit" labels for who designed a pair beyond the plain credit rules in the brief. The hub hero lays text over a photo; keep it readable.

## Partners

**23. Partners page phone logo wall**: same crowding as issue 11, plus the footer collision (issue 5) and sideways overflow (issue 4).
