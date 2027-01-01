# Changes for Claude — update 21

Ari wants every brand collaboration card in Portfolio > Brands to show the company logo, and wants featured projects shown as larger cards.

1. **Company logos on project cards.** Show the official full-color brand logo on each brand project card, using card() in build.py and the project-card loop in pages.py. Put the logo in the text area below the photo, keeping the photo itself clean. CARD_DISPLAY.json in this folder maps project routes to brand_logos (content image paths and alt text). Some projects have two logos. Cards without a logo should render normally.
2. **Featured card sizes.** Show the following cards larger than regular cards on desktop and tablets, and as a single column on phones. They are already ordered first.
   - Largest, featured_tier 1: /work/texas-childrens-houston-open-2026, /work/vanguard-custom-sneakers, /work/vikings-color-my-cleats-2026.
   - Featured, featured_tier 2: /work/febreze-custom-cleats, /work/ravens-scouting-my-cause-my-cleats-2025, /work/morgan-wallen-baltimore-2026, /work/core-hydration-giveaway, /work/snapple-marvel-avengers, /work/lsu-baseball-blue-boot-foundation, /work/kpmg-employee-conference, /work/pottstown-scout-cs99tv, /work/mets-omg-concept, /work/yahoo-custom-new-balance-550s-for-creators, /work/degrom-seaver-2020.
   - Keep the grid clean when filters hide some cards.

3. **Optional creative designs filter.** Nine gallery-only photos (cartoon Jordan 1 cleats, Joker cleats and outline Jordan 1 cleats) have group set to custom-creative-designs and tags such as cartoon in 13_gallery_manifest.json. The current gallery has no custom/creative designs category, so these photos are in Cleats (and in All photos), with a visible detail label. To give them their own filter, add a filter to CATS in pages.py and pass the group field into the gallery data in pages.py and src/site.js.

Logo-wall links already work through the link field in 11_partners.json and need no code change. No code was changed in this update.
4. **Original 828style watermarks.** Some project photos carry the original "828style" watermark. Ari asked to keep these watermarks, so include these edited photos as provided and do not crop or remove them. Watermarked Getty images remain excluded.
