# BUILD REPORT — news-image-20261129 v4 (top-mimic rebuild)

## Artifact

- entry.png: **229,799 bytes**, 1024×1024, mode 0644
- sha256: `3bb474fa1dde84980ade781005f811e9d9c7d6eb5b1fadb5b2c37377b07d87ac`
  (font-fix round-2 artifact; supersedes the font-pass artifact and
  the stroke-font build recorded in minutes-v4.md)
- Deterministic: two server-form runs from a neutral cwd
  (`cd /`, `MAKEFUN_OUTPUT_DIR=<tmp>`, `python3 -P -s main.py`)
  produced byte-identical output, matching the copy in this directory.
- Run time: ~0.5 s CPU per run (limit 60 s). Size limit 1 MiB — well under.
- Python stdlib only: imports are base64, math, os, struct, sys, zlib.
  No PIL, no network, no external files at runtime. Own PNG encoder
  (zlib + struct); text is rendered from embedded real-font atlases
  baked at exact pixel sizes (see "Fonts" below): the atlases are
  decoded with zlib/base64 and the glyphs are blitted 1:1 and
  alpha-blended in pure Python — no glyph scaling at runtime.

## Content

45 stories, 10 regions (Europe 9, Middle East 9, Oceania 7, Africa 4,
SE Asia 4, South Asia 3, East Asia 3, Ukraine/Russia 3, Latin America 2,
N America 1).

- Heroes (the day's three biggest stories, per the top entries):
  1. Spain election — seat-arc scene, seat bar PP+UPN 134 | Vox 52 |
     Others 48 | PSOE 116 with the 176 majority line marked.
  2. Hormuz tankers — tanker scene, "2 TANKERS · IRGC CLAIM" banner,
     data bars 2 (Sunday's claim) vs 17 (JMIC since 1 Nov).
  3. Zelensky ceasefire offer — night-skyline scene, "CEASEFIRE
     OFFER" banner, data bars 140 launched / 101 downed.
  Each hero: 4–5 line body, WHY IT MATTERS, full source line, status
  chip in clear space in the kicker row.
- Numbers band: 186 · 2 · 140 · 11 · 1,700 · 4th.
- Timeline "SUNDAY IN UTC — known times": 7 verified events
  (the two 10:3x events share one label to avoid a collision).
- 12 cards, each with a stat badge at the scene's foot (2–1, JUN 2027,
  40–34, +31.4s, 54.3% YES, PILOT OK'D, LEAD 243, 11 HURT, 11 DEAD,
  9 KILLED, ~100 WITNESSES, 1,700 / 48H), status chips clear of art.
- ALSO 16–45 numbered continuously, R markers on the two
  single-outlet items (17 M23, 38 Kim) with a printed legend.
- Map "WHERE IT HAPPENED": hand-drawn polygon continents, numbered
  pins 1–15, dots for list stories.
- DATE CHECK: status-legend definitions (CONFIRMED / OFFICIAL /
  REPORTED / CLAIM) plus the left-out-as-other-days list.

## Verification pass (new this session — see SOURCES.md)

- **Zelensky: VERIFIED → hero 3.** Al Jazeera interview reported
  29 Nov by Kyiv Independent (12:25 Kyiv), Kyiv Post, Ukrainska
  Pravda, Daily Sabah (14:39+03:00): ceasefire on the current line,
  "a very big compromise", no recognition of annexation, no deal that
  makes Ukraine pay alone. Drone bars verified from the Ukraine Air
  Force via Ukrinform / Ukrainska Pravda / AP: 140 launched overnight
  28–29 Nov, 101 downed or suppressed, hits at 27 locations.
- **Kohlu miners: VERIFIED → card 12** (Reuters, 29 Nov dateline).
- **JMIC bar: VERIFIED** — JMIC Advisory Update 117 (26 Nov, via
  UKMTO): 17 tankers struck since 1 Nov; Update 118 notes Sunday's
  mine claims are unconfirmed, so the hero keeps the CLAIM chip and
  the precise two-tankers-plus-third-vessel framing.
- Spain numbers kept at OUR final count (134 / 116 / 52 / bloc 186);
  the rival entry's 187 / 135 / 115 is the earlier 94% count and was
  deliberately NOT copied.

## Metrics (house definitions)

- colourful@300 (max−min>40 AND max>60, bicubic 300px downscale):
  **19.73%** — inside the 12–28% band. (Round-2 artifact.)
- dark@full (all channels <70): **11.92%** — above the 10% floor.
  (Lower than the font-pass build because the small text is now
  crisper sans with less ink spread; still in gate.)

## Self-check

Viewed the full image, the 300px downscale, and crops of the heroes,
both card rows, ALSO+map+DATE CHECK, plus native-resolution zooms of
stat badges. Defects found in the first render (hero WHY/sources
crowding, timeline label collisions, card body/sourceline touches,
a stray unsupported glyph in the Hormuz banner) were fixed in the
revision pass; the final render shows no text overlap or clipping.
Wrap line counts for every hero/card string were also checked
programmatically against the layout budgets before the final render.

## Deviations from the brief

- The Moscow "1,017 Ukrainian drones downed" claim (AP) is recorded
  in SOURCES.md but not printed on the hero: the hero's space budget
  (scene + banner + bars + WHY) had no room left without crowding.
  Attribution balance is carried by the "says Kyiv" bar label.
- Timeline prints 7 events; the 10:25 Zelensky report and the 10:37
  Hormuz claim share one combined label because their dots sit 7px
  apart.
- Two weakest V1-BASE items from the v2 set (Hockey India elections,
  PSA squash title) were dropped so the ALSO list fits one line per
  story; the count stays at the 45-story target.

## Fonts (font pass + fix round 2, 2026-11-30)

The hand-drawn vector stroke font was replaced by embedded real-font
atlases after the user rejected the stroke letterforms; round 2 then
replaced the single 96px master atlas (whose runtime bilinear
downscaling made small text soft, with grey halos) by atlases baked
at the exact sizes used, after the user still found the font "off".

- Type assignment (round 2, mirroring the top entries): **Liberation
  Sans** (Regular, Bold) for everything small or functional — body
  text, kickers, chips, badges, timeline, numbers band, ALSO, map
  labels, DATE CHECK, footer, seat-bar labels, card headlines.
  **Liberation Serif Bold** only for display type: the masthead date
  line and the three hero headlines.
- Liberation fonts are licensed under the **SIL Open Font License
  1.1**, which permits embedding; glyph bitmaps were pre-rendered
  from LiberationSans-Regular.ttf, LiberationSans-Bold.ttf,
  LiberationSerif-Regular.ttf and LiberationSerif-Bold.ttf on the
  build machine (with PIL/FreeType, build-time only; hinting on).
- Atlases (MFN2): every character used by the page's strings (118
  chars, incl. · – — ' • … × and á é í ó ú à è ä ö ü ñ ç š č Á É) in
  4 styles, baked separately for each cap height the layout can
  request (a 0.25px ladder from 3.0–14.0px for the sans styles, the
  nominal sizes, and the large display sizes) = 131 size atlases,
  14,986 glyphs, plus a per-style kern table (~100–116 pairs, applied
  identically in measure and draw, as PIL's own renderer does).
  Packed into one zlib blob (388,596 bytes), base85-encoded
  (485,745 chars) inside main.py (569 KB total). At runtime main.py
  decodes it with the standard library only and blits glyphs 1:1 —
  no scaling, no font files read. The text API keeps the old
  convention ("size" = cap height in px, baseline at
  ytop + 8·size/7), so layout geometry is unchanged.
- Coverage was verified against each font's cmap (fontTools): zero
  missing characters in any style; a runtime probe over a full
  render found zero glyph fallbacks and zero unlisted size
  requests. The baked (advance, bearing) data was verified to
  reproduce PIL's own string rendering pixel-for-pixel on test
  strings (diff ≈ 0.000–0.001).
- Card kickers (round 2): the 159px card slot left of the status
  chip is only ~38–70px wide, so a one-line fit crushed kickers to
  1.7–3.5px smudges (and the old continuous-shrink fit hid the tail
  of three kickers under the chip once a size floor existed).
  Kickers that do not fit on one line at 8.2px now wrap to two lines
  at the largest baked size that fits (3.5–6.8px across the 12
  cards), reserving the chip's real width. The Kharkiv scene's
  smoke/chimneys, which poked ~13px above the scene box into the
  kicker band, were pulled back inside the scene.
