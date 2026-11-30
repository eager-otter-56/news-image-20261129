# BUILD REPORT — news-image-20261129 v5 "carrier-split" (LOCAL ONLY)

Built fresh in this session; no earlier version's code was read.
Nothing has been published, bundled or submitted. v4 remains the
standing submitted entry for the competition.

## Result

- `entry.png`: 252,909 bytes (limit 1 MiB), 1024×1024, mode 0644.
- sha256: `3f5b2babfafafbd20f4574ab8350917611274d70ece6eec4ce543f6a39b7e8a2`
- Determinism: two server-form runs from a neutral cwd
  (`python3 -P -s`, `MAKEFUN_OUTPUT_DIR` set) are byte-identical,
  and identical to the copy in this directory.
- Imports (stdlib only): base64, math, os, struct, sys, zlib.
  No PIL, no network.
- Content: 45 stories, 10 regions — unchanged from the verified v4
  set (see SOURCES.md). The render presents all 45: 3 heroes +
  12 cards (stories 4–15) + ALSO 16–45.

## Metrics (house definitions)

- colourful@300 (ffmpeg bicubic downscale to 300×300; share of
  pixels with max−min > 40 AND max > 60): **20.45%** (gate 12–28%).
- dark@full (share of pixels with r, g, b all < 70): **20.58%**
  (gate ≥ 10%).

## 300px inspection (performed on the ffmpeg bicubic downscale)

Legible at 300px: the masthead date, all six numbers-band numerals,
all 3 hero headlines, all 12 card headlines, and the ALSO lead words
(bold, region-coloured). Status chips read as clean solid colour
marks. Fine layers (sources, ALSO clauses, DATE CHECK items) soften
as designed — they are evidence, carried at full size and in
SOURCES.md — but the page shows ordered ruled panels, not a smeared
wall. Full-size 1× crops of every band (masthead, heroes, all three
card rows, ALSO, DATE CHECK) were inspected: no text touches,
overlaps or is clipped anywhere, and the DATE CHECK panel's red
border is fully on-canvas.

## Cap heights by text layer (px, exact baked sizes)

| Layer | Font style | Cap height |
|---|---|---|
| Masthead kicker "THE WORLD IN ONE DAY" | Sans Bold | 12 |
| Masthead date "Sunday 29 November 2026" | Serif Bold | 33 |
| Masthead right block (counts) | Sans | 12 |
| Red strap (headline ticker) | Sans Bold | 12 |
| Numbers band numerals | Sans Bold | 64 |
| Numbers band labels | Sans Bold | 11 |
| Region counts line | Sans Bold / Sans | 11 |
| UTC timeline (times / place names) | Sans Bold / Sans | 11 |
| Hero headlines | Serif Bold | 40 |
| Hero bar + seat-bar labels | Sans Bold | 11 |
| Hero bar + seat-bar numerals | Sans Bold | 20 |
| Hero body line (one per hero) | Sans | 14 |
| Hero source line | Sans | 12 |
| Status chips (heroes + cards) | Sans Bold | 11 |
| Card number disc | Sans Bold | 11 |
| Card stat badge | Sans Bold | 12 |
| Card source (badge strip) | Sans | 12 |
| Card headlines | Sans Bold | 19 |
| Map title | Sans Bold | 13 |
| Map pin labels | Sans Bold | 10 |
| ALSO title / marker legend | Sans Bold / Sans | 13 / 11 |
| ALSO item numbers + lead words | Sans Bold | 15 |
| ALSO clauses | Sans | 11 |
| ALSO R/C single-source chips | Sans Bold | 10 |
| DATE CHECK title | Sans Bold | 12 |
| DATE CHECK right line | Sans | 10 |
| DATE CHECK legend line | Sans | 11 |
| DATE CHECK items | Sans | 10 |

**Smallest cap height on the page: 10px** (map pin labels, ALSO
R/C chips, DATE CHECK items and its right-hand line). Nothing is
set below 10px, per the brief. Hero headlines 40px, card headlines
19px, ALSO leads 15px bold, numbers numerals 64px — all at or
above the brief's floors.

## Hero share of canvas height — measured, with the arithmetic

- Hero panels: 238px of 1024 = **23.2%** of canvas height.
- Whole top block (masthead + strap + numbers band + region/timeline
  + hero panels): 449px = **43.8%**.
- A literal 40% hero band (410px) is arithmetically incompatible
  with the rest of the brief on one 1024px page once the full
  content is actually fitted: masthead/strap/numbers/timeline
  ≈ 211px, cards+map 280px (12 cards in 3 rows — see the fix log
  below), ALSO ≥ 211px (30 stories × 19px pitch + title at the
  brief's own minimum sizes), DATE CHECK 74px — leaving ≈ 248px
  for heroes. The heroes were given 238px of that, span the full
  width, and with their supporting bands the top-story block
  occupies the top 44% of the page. This is reported as a known
  shortfall against the "~40%" guide figure, not hidden.

## Layout fix log (post-check repair, this session)

An independent check failed the first v5 render on layout overflow.
Defects found and fixed, content unchanged:

1. **Four cards were painted over.** The card grid ran 3 rows but
   the block was sized for 2 rows + map (206px), so cards 12–15
   (Kohlu miners, Honduras bus crash, Duterte trial, Crete) were
   drawn and then covered by the ALSO panel. Cards now sit in
   3 rows of 4 (panel 92px, row pitch 94px, block 280px) and the
   map panel grew to fill the full 280px beside them.
2. **DATE CHECK overflowed the canvas.** Its 12 items were laid
   out as 2 columns × 6 rows inside a 60px panel; rows 3–6 ran
   past the panel and off the bottom edge (Nizhyn, Myanmar,
   Albania, OpenAI v Apple, Peru, Duterte were not rendered).
   Items now run 4 columns × 3 rows in a 74px panel, in the full
   SOURCES.md wording, with the status legend above them; the
   panel's red border closes on-canvas and the page stack ends
   at y=1020 of 1024.
3. **Card 10's source touched its badge.** "ESPNCricinfo" started
   3.2px after "DAY 3" (measured with the font's own advances).
   The source is now placed with a guaranteed ≥8px gap after the
   badge (it shifts right from its right-aligned slot only when
   needed; all other cards keep ≥12px).
4. **Data drift corrected.** Card 12's badge/headline and card
   15's badge had drifted from SOURCES.md; they now read badge
   "11 KILLED" / headline "Miners shot dead" and badge "48H",
   as SOURCES.md specifies.
5. **Hero bar spacing.** A pixel-level probe found the second
   bar's label sharing one pixel row with the first bar's bottom
   edge; bar slots were re-spaced (bar starts +3 below its label,
   numerals baseline +21) so bars, numerals, labels, body and
   source lines are all clear of each other.

Where the vertical room came from (no type size was reduced, no
content dropped): inter-section gaps 3px → 2px; masthead 82 → 76px;
strap 20 → 17px; region/timeline panel 32 → 28px (tighter
baselines — both rows are all-caps/digits with no descenders);
hero panels 278 → 238px (scene strip 56 → 40px, headline pitch
54 → 48px, data zone re-spaced); ALSO panel 230 → 211px (header
and padding trim — the 19px row pitch is unchanged). DATE CHECK
grew 60 → 74px and the cards/map block 206 → 280px with the
recovered space.

## Font system

- Liberation Sans (Regular/Bold) and Liberation Serif Bold, system
  fonts from `/usr/share/fonts/truetype/liberation/`.
- Glyphs were baked at build time (PIL used ONLY in the build-time
  baker, never shipped) at the EXACT cap heights listed above,
  hinted, and are blitted 1:1 at runtime — no runtime scaling.
- The baked payload (zlib + base85) is embedded in `main.py` as
  few long lines of 2,000 characters (REPACK RULE applied from
  the start).
- Attribution: Liberation fonts © 2007–2012 Red Hat, Inc. and
  Ascender Corporation, licensed under the SIL Open Font License,
  Version 1.1 (https://scripts.sil.org/OFL). The rendered glyph
  bitmaps are embedded under that license; see LICENSE.

## Fit adjustments (facts unchanged; wording shortened to fit the
minimum type sizes — full facts in SOURCES.md)

- Card 8 badge "54.3% YES" → "54.3%"; card 14 badge "~100 WITNESSES"
  → "MON" (the ~100-witnesses figure stands in SOURCES.md);
  card 13 headline → "Honduras bus crash"; card 9 badge →
  "ISF PILOT"; card 10's lead moved into the headline, badge "DAY 3";
  card 12 badge "11 KILLED", headline "Miners shot dead";
  card 15 badge "48H".
- Hero 3 source line → "Al Jazeera interview" (full credit in
  SOURCES.md).
- ALSO clauses tightened for items 27 ("Holodomor marked") and 33
  ("15,000 ha burned"); timeline labels shortened to place names
  (times kept); numbers-band label for 1,700 offset right so the
  numeral's comma tail cannot touch it.
- DATE CHECK items shortened in two places to fit the 4-column
  grid at 10px: "Taiwan elections" (SOURCES: "Taiwan elections +
  nuclear vote") and "DWP cyber-attack" (SOURCES: "UK DWP
  cyber-attack"). All other items carry the full SOURCES wording.

## Files in this build

- `main.py` — the entry program (fresh-authored for v5).
- `entry.png` — the rendered image (byte-identical to a fresh run).
- `SOURCES.md` — the verified story set, carried as data.
- `README.md`, `LICENSE`, `BUILD-REPORT.md` (this file).
- Note: if this build were ever published, the repo README would
  need the 3 live make.fun badge lines; it has NOT been published.
