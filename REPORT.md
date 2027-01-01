# Build report, January 1, 2027

Build command: `pip install -q -r requirements.txt || true; python3 build.py`. Publish folder: `dist/`.

The site is built straight from the design and the verified content in `handoff/`. The design and the build are the same files.

## What was built

328 pages from `handoff/content/` and `handoff/updates/` (19 and 20):

- Home (AJ Brown hero), Work (55 projects with filters, plus the 1,003-photo gallery), 39 case studies, Topps 2026, Archive (60 items)
- My Cause My Cleats: hub (442 photos), 8 team pages, 259 player pages
- My Story (11 chapters), drag timeline and scroll story (23 moments), The 5-Minute Drop (53 episodes)
- Speaking, flagship keynote, Media (51 press items, 7 podcasts, 11 videos), About, Partners (136 logos), Ventures, Torah, Process
- Invite, Contact, two thank-you pages, Privacy, 404

## How each reported problem was handled

| # | Problem | Now |
|---|---|---|
| 1, 7 | Words on gallery tiles, heavy controls | Every photo grid is photos only. Details and photo credit open in the detail view. One row of pills, two dropdowns for My Cause My Cleats, one search box. |
| 2, 19 | Phone hero text over the photo | Photo on top, clean, with no fade or overlap on phone. Headline starts below it. Same on Speaking. (Desktop keeps the side fade.) |
| 3, 17 | Tiny press logos and tiny quote video on phone | Logos in three columns at readable size. Video full width under the quote. |
| 4 | Sideways scrolling on phone | All 318 pages measured at 390 px: none wider than the screen. |
| 5 | Footer columns colliding | Two columns on phone. |
| 6 | Added My Cause My Cleats banners | Removed. It is reached from Work, the gallery filter and the footer. |
| 8, 13 | Three cramped columns on phone | Two columns. |
| 9, 10, 18, 20 | Side-by-side blocks squeezed on phone | Stacked. |
| 11, 23 | Crowded logo wall | Even grid, four across on phone, eight on desktop. |
| 12 | Desktop quote video too small | Video column is now the wider one. |
| 14 | Logos used as project pictures | Those 12 cards show a designed title plate instead. |
| 15 | Seven broken gallery images | Left out at build time. |
| 16 | Press list one word wide on phone | Logo above, headline full width. |
| 22 | Long filter stacks and credit labels on team pages | Year pills only. No credit labels on tiles. |

## Checks run

- Every page loaded in Chrome at 390 px, built from this repo with the full-size media: no sideways overflow, no broken images, no script errors.
- All 70 video files the pages point to exist in the build.
- 25 key pages also checked at 1440 px, with the same result.
- Gallery tested: loads 48 at a time, filter to My Cause My Cleats shows 429, detail view opens with player, team, year, cause and credit.
- Timeline and scroll story tested on desktop and phone.
- Searched the built site for Skubal, Tigers, Adames, Godwin, Brady, D17, Josh Allen, "90%", "Ari's role", "Design: Ari Solomon", any email address and any analytics code: none found.

Not checked: Safari and Firefox, a real iPhone, and form delivery (Netlify Forms only works once deployed).

## Content update applied (update 19)

- **Redirects:** all 268 old-site URLs now redirect, with trailing-slash versions. `/portfolio` goes to `/work`.
- **My Story and The 5-Minute Drop:** now built from Grok's structured file. 11 chapters, 18 moments, 53 episodes.
- **Photo credits:** 126 images that had no credit now show one.
- **Project cards:** Alex Cora, Edwin Díaz and Carlos Carrasco now show a photo. Nine cards still use the title plate (Jonathan India, Oneil Cruz, Jazz Chisholm Bahamas, The 5-Minute Drop, five ventures).
- **My Cause My Cleats:** 119 more photos have a verified cause. 412 of 419 detail views now show a cause or charity.
- **Contact page:** heading "Say hello" and the two supplied sentences.
- **Privacy page:** confirmed text, last updated December 16, 2026.
- Unchanged by decision: MLB quote has no host named; the seven missing gallery images stay out; the 23 Colts 2025 records stay out; the four other talks show title and audience only.

## Update 20 and phone fixes (Jan 1)

- Update 20 is picked up automatically (full replacement files): 442 My Cause My Cleats photos, 1,003 gallery photos, 10 new player pages.
- Phone home page: the MLB video could sit about 35 px past the right edge. The cause was a sideways slide-in effect that could stop part-way. It now fades upward instead, and was measured at 360, 375, 390 and 430 px wide while scrolling: 0 px past the edge.

## Gallery and home page changes (Jan 1, later)

- **Sharper gallery previews.** Tiles and cards were using the small handoff previews (some only 440 px wide), which looked soft. The build now makes 900 px previews from the full-size photos.
- **Gallery hover.** Normal pointer instead of a magnifying glass. A short caption fades in on hover on desktop, with "See the full project" where a project page exists. Phones stay photo-only.
- **"As seen on" on the home page.** Logos are larger, each one links to Media, they lift on hover, and a "See all media" link sits beside the heading.

## Update 21 (Jan 1)

- Content is picked up automatically: 86 projects, 70 case-study pages, 1,019 gallery photos, 143 partner logos. The site is now 359 pages.
- From the update's design notes: brand logos now show under the photo on project cards; 3 largest and 11 featured project cards are bigger on desktop and tablet and single-column on phones; the gallery has a "Creative Designs" filter (9 photos). Regular project cards are now four across on desktop instead of three, so the featured ones read as larger.
- `CARD_DISPLAY.json` in the newest update folder controls which cards are featured and which logos they show.

## Things to know

1. **Full-size photos and all 70 video files are in.** They come from `media-staging/` at build time. Tiles, cards and logos use the small previews; the full-size photo loads in the detail view.
2. **One paragraph restored.** Update 19 left out the first paragraph of My Story chapter 02 ("When COVID hit..."). It is restored from the original package.
3. **Episode dates are not shown** on The 5-Minute Drop. The premiere is June 18, 2020 (US time); episode 1's stored date is June 19 (Jerusalem time), which would look like a contradiction on the page.
4. **`/book`** redirects to `/invite`. The privacy text still names `/book`, which works through the redirect.
5. **Seven images have no known credit** (Muncy, Vazquez, Schwarber x2, Soto x2, one reel frame). They are shown without a credit.
6. **Nine project cards have no photo** and use a title plate (Jonathan India, Oneil Cruz, Jazz Chisholm Bahamas, The 5-Minute Drop, five ventures).
7. **Content with no place in the design:** none left out. `07b_mcmc_hub_text.json` is used only for the hub heading and intro; its cause-by-cause and charity-by-charity index lists are covered by the hub search instead of separate lists.
8. **Published size** is about 660 MB, mostly video. The largest file is the full Alt-Cast segment at 90 MB.
9. Not checked: Safari and Firefox, a real iPhone, and form delivery (Netlify Forms only works once deployed).
