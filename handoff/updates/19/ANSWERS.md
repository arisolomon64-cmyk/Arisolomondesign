# Answers to the content requests

## 1. Old-site redirects

Done. `content/redirects.json` has 268 redirects, each with `from`, `to` and `status: 301`. `content/_redirects.txt` is the Netlify form, with trailing-slash versions too.

Sources checked: the live production sitemap at https://arisolomondesign.netlify.app/sitemap.xml (282 URLs), the phase-2 preview routes, the redesign preview routes, and `DATA/redirects.json` (35 old Wix redirects).

Mapping rules:
- Old Wix pages keep their existing targets, except `/5-minute-drop`, which now goes to `/my-story/five-minute-drop` instead of `/about#the-5-minute-drop`.
- `/portfolio` goes to `/work`. The gallery is the Gallery view of `/work`.
- MCMC team pages that are not one of the 8 new team pages go to `/work/my-cause-my-cleats`. Those are Arizona Cardinals, Atlanta Falcons, Baltimore Ravens, Denver Broncos, Houston Texans, Los Angeles Chargers, San Francisco 49ers, plus `/teams`.
- MCMC cause and organization pages go to `/work/my-cause-my-cleats`, where cause and charity are filters.
- All 249 old MCMC player pages stay. They exist in package 18.
- Internal `/drafts/...` pages go to `/`.
- Routes that do not change are listed in `REDIRECTS_UNCHANGED.md` and are not redirects.

## 2, 3 and 9. Media

See `MEDIA_MANIFEST.md`. Media is staged in `19_MEDIA_STAGING/` and will land in the repo at `/media-staging/`, mirroring the site paths. It is not in this zip.

The seven missing gallery images stay out. Details are in `content/13_missing_gallery_images.json`.
- Mike Evans gold 2021: no file of that pair.
- Ronald Acuña Jr. Topps 2026: the missing filename does not exist. A credited finished Topps 2026 photo already on the site can be reused if a substitute of the same subject is wanted: `/images/topps-2026/ronald-acuna-jr-finished-a3p021-1200.jpg`, Photo: Stadium Custom Kicks.
- Kyle Schwarber Schwarburger 2024: no file.
- CJ Abrams cherry blossom 2024: no file.
- `a2-p019`: byte-identical duplicate of published `a2-p018`.
- `a1-p015`: do not publish, a child is in the photo.
- `a2-p030`: album record mentions a baby photograph, and it was not in the published portfolio.

## 4. My Story and The 5-Minute Drop

Done. `content/02_my_story.json` replaces the package 18 file.

Each moment has `when`, `badge`, `title`, `text`, `photos` (`image`, `alt`, `caption`, `photo_credit`) and `links` (`url`, `label`). Chapters keep their paragraphs, facts, photos and links. There are 11 chapters and 18 moments.

Each episode has `number`, `guest`, `date` and `url`. There are 53 episode rows.

## 5. Premiere date and episodes 32, 40, 49, 52

June 18, 2020 is verified.

- Instagram post CBjZ487F6aN, June 18, 2020, 01:36 Jerusalem time: "Tune in to the first 5 minute drop tommrow night at 6PM EST with @kaskisuo".
- Instagram post CBlKa6JlQ2f, June 18, 2020, 17:59 Jerusalem time: "first 5 minute drop tonight with @kaskisuo ... live on Instagram at 6PM EST".
- Episode 1 post CBl8KW7lcsd is dated 2020-06-19 01:14 Jerusalem time, which is 2020-06-18 22:14 UTC. That is the Jerusalem date of the post after the live, not a different premiere day.
- Recap CBl9_gLFNng, same night: "First 5 Minute Drop was 🔥".

So the page date, June 18, 2020, is right. Episode 1's `2020-06-19` is the Jerusalem publication date. The episode date is left as recorded.

Episodes 32, 40, 49 and 52: guest and url stay null. The episode inventory says no post numbered 32, 40, 49 or 52 was found in the saved captions.

## 6. MLB quote

The host is not verified. The quote stays attributed to "MLB Network Alt-Cast · August 17, 2022". No name is added. See `content/mlb_quote.json`.

## 7. Photo credits

`content/photo_credits.json` fills the null credits that the registers support.

Convention on the current site for photos Ari supplied: **Photo supplied by Ari Solomon**. That is used for website-photos album images that are not already credited to Stadium Custom Kicks in the portfolio register. Where the same photo is credited in the portfolio register, that credit is used, usually Photo: Stadium Custom Kicks.

Logos are not photographs. Their null credit should stay empty. No photo credit should be shown on a logo.

Still unknown, leave blank:
- `images/images/projects/muncy.jpg` — screenshot crop, photo credit unknown.
- `images/images/projects/vazquez.jpg` — screenshot crop, photo credit unknown.
- `images/images/players/schwarber-1200.webp` and `images/redesign/cleats/kyle-schwarber-nlcs-2022.webp` — no confirmed photo credit.
- `images/images/players/soto-1200.webp` and `images/images/players/soto-640.webp` — no confirmed photo credit.
- `images/images/reel/reel04.webp` — no confirmed photo credit.

Recommendation: leave these blank. Do not use "Courtesy of Ari Solomon". That phrase is not the established convention.

## 8. Cards without photos

Supplied, from existing credited archive files:
- Alex Cora: `images/images/archive/alex-cora-alcs.webp`, Photo: Stadium Custom Kicks.
- Edwin Díaz: `images/images/archive/diaz-cleats.webp`, Photo: Stadium Custom Kicks.
- Carlos Carrasco: `images/images/archive/carrasco-v074-poster.webp`, Video: Stadium Custom Kicks.

None for Jonathan India, Oneil Cruz, Jazz Chisholm Bahamas (watermarked Getty stays off the site), The 5-Minute Drop, or the five ventures. The venture cards already use the official logos. Product images in the venture workspaces were not previously approved and credited for this personal site, so they are not supplied.

## 10. My Cause My Cleats

The 23 Colts 2025 records stay out. Each is publication YELLOW and `photo_credit` is still "pending".

Causes: 119 of the 141 photos with no cause now have a cause verified in the approved MCMC roster. 22 still have no verified cause and stay empty. See `content/07_mcmc_causes.json`.

## 11. Other talks

`DATA/talks.json` has the title and audiences only for Start Over Louder, Kippah in the Clubhouse, Designing for the Person Who Wears It and Cold DMs to the Big Leagues. No approved length or takeaways. The speaking strategy file is marked draft, so its descriptions are not used. Description, length and takeaways are left null.

## 12. Contact page

Heading: Say hello

If you would like me to speak at your school, community, team or event, the invite form is the best way to reach me.

For press, a collaboration, or a general question, use the form on this page.

Invite link: `/invite`. No email address.

## 13. Privacy page

Confirmed from the phase-2 site. Last updated: December 16, 2026. The text is unchanged and still right. `/book` remains a valid invite route. Full text is in `content/12_privacy.json`.

## 14. /portfolio

Keep it as a 301 redirect to `/work`. Do not make it a separate page. The gallery is the Gallery view of `/work`.
