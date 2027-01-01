# PROMPT FOR CLAUDE DESIGN (step 1 of 2): fix and finish the design with all content

Paste everything below this line into Claude Design together with this package (unzipped, or the zip).

---

You designed the redesign of arisolomondesign.com, Ari Solomon's speaker-first personal site. Your original export is the design we want. After the site was filled with all of our content, the build drifted: sections were added, layouts broke on phones, and text was laid over photos. Ari reviewed it on his phone and wants the design fixed, not patched.

**Your job:** keep your original design system and the **MainAJ homepage** as the base, and fix and finish the design so that ALL of the content in `content/` fits beautifully on desktop (1440) AND phone (390). Do not restyle the site into something new. Do not add sections that are not in your original design; fit the larger collections into your existing patterns, scaled up.

## Firm rule from Ari: gallery tiles have no words on the pictures

This applies to ANY gallery on the site: the Work gallery, the MCMC hub and team pages, case-study galleries, Topps 2026, Braves Players' Weekend, the About photo grids, and any other photo grid. Clean photos only, no words on tiles: no team/year eyebrow, no player name, no cause, no photo credit, no caption gradient over the photo. Tapping or clicking a photo opens a detail view (lightbox) that shows the details (player, team, year, cause, caption) and the photo credit there. Please design that detail view for desktop and phone. Your original gallery mosaic (`screenshots/original_design/phone-390/WorkGalleryMobile.webp`) already shows clean photos; keep that.

## What went wrong

Read `ISSUES.md`: a numbered list of every problem, starting with Ari's three iPhone screenshots. Compare:
- `screenshots/ari_phone/`: Ari's iPhone screenshots (hero text over the AJ Brown photo; tiny dim press logos and a tiny quote video; gallery text covering the cleats).
- `screenshots/current_build/`: the current build at 1440 and 390.
- `screenshots/original_design/`: your original design. `MainAJ` is the chosen homepage.

Key fixes: phone hero returns to your original layout (photo clean, text below it); press logos readable on phone; MLB quote video full width on phone; no sideways scrolling; phone footer not colliding; remove the added MCMC spotlight strips; phone grids use readable column counts; press list stacked on phone; forms and speaking facts stacked on phone; partner logos calm and evenly spaced.

## Site structure and routes

Main navigation: Work · My Story · Speaking · Media · About, plus the "Invite Ari to Speak" button.

| Route | Page | Content |
|---|---|---|
| `/` | Home (MainAJ) | Hero with AJ Brown photo, As seen on logos, MLB Network quote + 10.6 s clip, Notable players I've designed for (12), flagship keynote + speaking formats, story band, partner logo wall, five ventures, closing invite |
| `/work` | Work, Projects view | 55 project cards with filters (All, Players, Teams, Brands, Campaigns, Creative, league) |
| `/work` (Gallery view) | Work, Gallery view | 984 photos: Ari's Favorites 24, My Cause My Cleats 429, Cleats 212, On the Field 162, Design Sessions 80, Topps 2026 50, Bats & BTS 27 |
| `/work/<slug>` | 40 project / case-study pages | Full text, images, video embeds, press links (`content/06_case_studies.json`) |
| `/work/topps-2026` | Topps × Stadium Custom Kicks 2026 | 56 players, 50 with images |
| `/work/braves-players-weekend` | Braves Players' Weekend | Case study |
| `/work/archive` | Archive | 60 archive items |
| `/work/my-cause-my-cleats` | MCMC hub | 419 confirmed photos, 306 confirmed pairs, 8 NFL teams, 2022 to 2026; filters by team, year, cause, charity, player |
| `/work/my-cause-my-cleats/<team>` | 8 team pages | Colts, Vikings, Cowboys, Bills, Eagles, Commanders, Buccaneers, Dolphins |
| `/work/my-cause-my-cleats/players/<player>` | Player pages | One per MCMC player |
| `/my-story`, `/my-story/timeline`, `/my-story/scroll`, `/my-story/five-minute-drop` | My Story | Chapters, timeline, 5-Minute Drop |
| `/speaking`, `/speaking/more-than-a-pair-of-cleats` | Speaking | Talks, formats, flagship keynote |
| `/media` | Media & press | As seen on, 51 press items, podcasts, watch, shout-outs, press kit |
| `/about` | About | Bio, at a glance, photo grids, milestones, companies |
| `/partners` | Teams & brands | 136 partner logos |
| `/ventures` | Companies & projects | 5 ventures |
| `/torah`, `/process`, `/portfolio` | Supporting pages | Torah, process, portfolio |
| `/invite` (also `/book`) | Invite Ari to Speak | Speaking inquiry form (Netlify Forms) |
| `/contact` | Contact | General inquiry form (Netlify Forms), no email address |
| `/privacy`, 404 | Utility | |

Old URLs from the previous site redirect (301) to these routes; keep those redirects.

## Large collections need scalable patterns

- **Gallery: 984 photos.** Filters by category, MCMC team and year, and search; progressive loading (load a first batch, then more on scroll or "load more"); clean tiles; detail view on tap.
- **My Cause My Cleats: 429 photos (419 confirmed pair photos + 10 Buccaneers 2022 sideline photos), 8 teams, 5 years.** Hub with compact filters, team pages, player pages.
- **Projects: 55.** Filterable card grid.
- **Press: 51.** Ordered list with outlet logos.
- **Partner logos: 136.** One mixed wall.
- **Videos: 11.** Embeds, plus the self-hosted Alt-Cast clip.

## Brand and content rules (all firm)

1. **Speaker-first.** The site presents Ari as a speaker, not a freelance designer and never as a salesman. Main call to action everywhere: **"Invite Ari to Speak"**.
2. **Homepage:** keep the MainAJ homepage as the base. Headline, exact: "Every athlete and every brand has a story. I design the pair they tell it in." Signature right after "tell it in."
3. **Look:** gold #C9A96E primary (hover #D4BA85); Carolina blue #56B4E9 only as a secondary accent; base #08080A and #F7F7F5; Fraunces for headlines, Inter for body. Calm and organized: fewer sections, one card style, easy to click around.
4. **GALLERY TILES HAVE NO WORDS ON THE PICTURES. This applies to ANY gallery on the site**: the Work gallery, the MCMC hub and team pages, case-study galleries, Topps 2026, Braves Players' Weekend, the About photo grids, and any other photo grid. Clean photos only: no team/year eyebrow, no player name, no cause, no photo credit and no caption gradient overlaid on a tile. Tapping or clicking a photo opens a detail view (lightbox) that shows the details (player, team, year, cause, caption) and the photo credit. This satisfies the rule that every image keeps its photo credit.
5. **Photos:** Ari must wear his kippah in any hero or background photo. No watermarked images (no watermarked Getty).
6. **Words:** use "Yeshiva Rabbi". No "Ari's role" labels anywhere, and no "Design: Ari Solomon" labels. Ari designs; Stadium Custom Kicks artists paint. Never say Ari painted.
7. **Credit:** in My Cause My Cleats, only pairs marked `designed_by_ari` are Ari's designs; pairs marked `Stadium Custom Kicks` are company work and must never be credited to Ari. Keep Ari's personal design work separate from SCK company-wide work.
8. **Logos:** official full-color logos on black, no tiles. Logo wall heading: "Teams & brands I've partnered with".
9. **Footer, exact:** "Cleats produced and hand-painted by Stadium Custom Kicks artists."
10. **Video:** team or network videos are embeds only. Exception: the MLB Network Alt-Cast interview is self-hosted (in `video/`).
11. **No analytics. No email address on the site.** Contact and invite forms use Netlify Forms.
12. **Press:** items that name Ari come first (items 1 to 16 in `content/09_press.json`), then coverage of his designs.
13. **Facts:** never invent facts, numbers, quotes, testimonials, dates or past talks. Use only `content/`. Timeline dates stay exactly as given.
14. **Off the site:** Skubal and the Tigers, Adames, the Godwin cause, Team Israel Olympics, the SCK "90%" figure, the Brady videos, D17, Josh Allen, the SBJ Tatis item, watermarked Getty images. Absolutely Ridiculous Gloves: a quiet mention only.
15. **Private data stays out:** no customer contact details, financials, private links, family details or credentials.

## Images and video

Images in `images/` are small web previews for design only. The full-resolution originals stay with us and will be swapped in at build time, using the same filenames. `video/altcast-quote-wide.mp4` is the 10.6-second MLB Network quote clip, with its poster; the full segment's poster is included too.

## Deliverable: export again in the same format as last time

1. Plain HTML per page (one HTML file per designed page, with CSS), covering every route above, including the gallery detail view (lightbox), an MCMC team page, a case study, Topps 2026 and Braves Players' Weekend.
2. Screenshots of every page at desktop 1440 and phone 390, full page.
3. Assets used.
4. `HANDOFF.md`: design tokens, components, the scalable patterns for the large collections (filters, progressive loading, team pages), the gallery detail view behavior, responsive rules per breakpoint, and anything the build step must know.

Step 2 (Claude Code) will build the production site from your export, matching it exactly.
