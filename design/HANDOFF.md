# Design reference

The design and the build are the same files, so there is no separate HTML export to match. The built pages in `dist/` are the design.

- **Tokens and components:** `src/site.css` (colors, type, spacing, buttons, pills, cards, mosaic gallery, detail view, press rows, forms). One breakpoint at 760 px.
- **Behaviour:** `src/site.js` (menu, gallery filters and progressive loading, detail view, press-to-play video).
- **Timeline and scroll story:** `src/_tlx.*`, `src/_ssx.*`.
- **Homepage:** the AJ Brown hero, with the photo fading into the black toward the headline.
- **Screenshots:** `design/screenshots/`, desktop (1440, `_d`) and phone (390, `_m`).

Tokens: gold `#C9A96E` (hover `#D4BA85`), Carolina blue `#56B4E9` as a rare accent, base `#08080A` and `#F7F7F5`, Fraunces for headlines, Inter for body.
