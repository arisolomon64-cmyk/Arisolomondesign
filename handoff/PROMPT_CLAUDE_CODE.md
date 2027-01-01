# PROMPT FOR CLAUDE CODE (step 2 of 2): build the production site

Give Claude Code this package plus Claude Design's new export from step 1.

---

Build the production website for arisolomondesign.com from **Claude Design's export** (HTML per page, screenshots, assets, HANDOFF.md) plus the verified content in `content/` of this package.

## Match the design exactly

- Reproduce Claude Design's export exactly: same layout, type, colors, spacing, components and responsive behavior, on desktop and phone.
- **No added sections and no restyling.** Do not add banners, spotlight strips or new sections that are not in the design. Do not change the design to fit content; use the design's own patterns.
- If something in the content has no place in the design, list it in your final report instead of inventing a new section.

## Content

- Content comes ONLY from `content/`. It is verified. Never invent facts, numbers, quotes, testimonials, dates or past talks. See `content/00_CONTENT_INDEX.md`.
- Timeline date labels stay exactly as given.

## Galleries

- **ANY gallery on the site** (Work gallery, MCMC hub and team pages, case-study galleries, Topps 2026, Braves Players' Weekend, About photo grids, and any other photo grid) shows clean photos only, with no words on tiles: no team/year eyebrow, no player name, no cause, no photo credit over the photo.
- Tapping or clicking a photo opens the detail view (lightbox) from the design, showing the details (player, team, year, cause, caption) and the photo credit. Keyboard and screen-reader accessible: focus trap, Escape to close, arrow keys to move, alt text on every image.
- Keep the design's scalable patterns for the large collections: 984-photo gallery, 429 MCMC photos across 8 teams and 5 years, 55 projects, 51 press items, 136 partner logos, 11 videos. Use its filters, progressive loading and team pages.

## Quality

- Responsive from small phones to large desktops, with no horizontal scrolling at 390 px.
- Accessible: semantic HTML, alt text, visible focus, sufficient contrast, labeled form fields, reduced-motion support.
- Fast: lazy-load images below the fold, responsive image sizes, progressive gallery loading, self-hosted fonts as in the design.
- Forms (Invite Ari to Speak, Contact) use **Netlify Forms**. No email address anywhere on the page.
- Keep the 301 redirects from old URLs (see the route list in `PROMPT_CLAUDE_DESIGN.md`).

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

- `images/` holds web previews. **Full-resolution images use the same filenames as `images/` and get swapped in at deploy.** Keep the filenames and paths so that swap works.
- `video/` holds the 10.6-second Alt-Cast quote clip and posters. The full Alt-Cast segment is added at deploy.
- Seven gallery entries are marked `image_available: false` in `content/13_gallery_manifest.json`; leave them out rather than showing broken images.

## Hosting and deploys

- Static output, deployed to Netlify, which already hosts arisolomondesign.com.
- **Ari's assistant runs deploys and the domain.** Do not deploy, and do not change DNS or the domain.

## Deliverable

A git-ready project with a `README.md` that states the build command and the output directory, plus a short report: pages built, any content that had no place in the design, and any rule you could not meet.
