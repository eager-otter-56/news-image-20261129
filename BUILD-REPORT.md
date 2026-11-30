# BUILD REPORT — news-image-20261129 full-day final v2

## What was built

`main.py` — a single-file, Python 3.13 **standard-library-only**
generator (`os`, `struct`, `zlib` only at top level; `math` imported
inside one drawing helper — all stdlib). It hand-encodes a PNG
(zlib + struct, filter 0) and renders **all** text with its own vector
stroke font defined in code on a 10×14 grid (A–Z, 0–9, punctuation).
No PIL, no numpy, no system font files, no network access, no
external assets. Deterministic: no timestamps, no randomness, dict
iteration in insertion order only.

Output: 1024×1024 `entry.png`, written to `$MAKEFUN_OUTPUT_DIR`
(default `out`), chmod 0644, ~64 KB, runtime ~1.2 s.

Layout (1024×1024): navy masthead with "SUNDAY 29 NOVEMBER 2026"
and a "45 STORIES / 10 REGIONS" box; red sub-headline strip; 10-region
colour strip (each region its own colour, consistent in strip, card
kickers, list numbers and map pins); 3 hero stories with large scene
illustrations; 12 illustrated small cards; a full-width numbered-pin
world map; a numbers band (8 figures); "ALSO ON SUNDAY — 30 MORE
STORIES" numbered list (items 16–45); a UTC timeline; a red-bordered
DATE CHECK box (12 other-day items); a sources footer. White panels on
a cream ground throughout, so every block has a real edge.

Content: **45 stories, 10 regions, 15 illustrations** (3 hero scenes +
12 card icons), 8 numbers, 8 UTC timeline entries, 12 DATE CHECK items.

## Verification performed in this session

- Every story and number in items 1–38 re-verified against a primary
  wire (Reuters, AP, AFP, Swissinfo, Anadolu, Manila Times,
  ESPNcricinfo, ISNA, RNZ, 1News, Kyodo, Nikkei, Al Jazeera, Embassy
  of Ukraine, Tasmania Fire Service) with a UTC time, using
  browser.search/browser.open on 2026-11-30. Items 39–45 are carried
  from the v1 verified base and are labelled V1-BASE in SOURCES.md —
  they were **not** individually re-searched in this session.
- Daily Telegraph NZ was never used as a date source.
- Corrections made against the brief's news base: Gaza Sunday deaths
  corrected to 2 killed (the "5 killed incl. 3 in a Rafah drone strike"
  was Friday 28 Nov); Hormuz corrected to THREE tankers, not two;
  Spain voter total (38,616,949) and Brent $95.44 dropped as
  unverified; ISF troop-country list dropped as unverified.
- Dropped entirely: Zelenskyy ceasefire claim (unverified), Trump/Iran
  power-plant threat claims (weak source), Nathan Lyon squad story
  (announced Sat 28 Nov), Ronda Vox-ban referendum (not verified).
- Moved to the DATE CHECK box: Peru helicopter crash, Albanese Mexico
  arrival, Macy's parade, S&P France outlook, OpenAI v Apple
  countersuit (all 27/28 Nov), plus the other 28/30 Nov items listed
  in SOURCES.md.

## Rendering verification (and two bugs found and fixed)

- Ran twice from `work-final/` and once from a neutral cwd
  (`/tmp`, server-form invocation): byte-identical sha256 every time.
  Final: **64,562 bytes, sha256
  3eed1e14b930a6c52920d24ac7ab4ec0293ed08912d27150b08b9555ca9394d8**,
  1024×1024, valid PNG signature and IHDR.
- Viewed the full image and a 300px downscale (stdlib-only nearest
  neighbour) and fixed what I saw:
  1. **Uppercase-only font bug:** the stroke font covers A–Z only, but
     story text was mixed case — lowercase letters rendered as
     invisible gaps ("PP wins 134" showed as "PP 134;"). Fixed by
     uppercasing all text inside `draw_text`, plus mapping curly
     quotes / en–em dashes to ASCII.
  2. **Zero leading:** glyph height (14×scale) nearly equalled line
     height, so consecutive lines touched and read as overlapping.
     Fixed by reworking card geometry (headline 0.8 / lh 13, body
     0.65 / lh 11, fixed body start y+40) and date-check spacing
     (0.58 / 9.5 px rows). Card bodies were shortened to ≤44 chars so
     they wrap to exactly two lines.
  3. Timeline entries ran off the right edge — shortened to
     "HH:MM EVENT" form; now fits with margin.
  4. Region labels were truncated ("NORTH AMERI") — truncation
     removed; all ten full names fit.
  5. Date-check rows overflowed the box bottom — spacing and font
     reduced; all 12 items now sit inside the red border.
  6. Hero bodies trimmed to five lines at render width; card bodies
     to two lines; list scale reduced to 0.72 for row clearance.
- 300px gate: masthead date, the three hero headlines, and the
  numbers band all read at 300 px wide. Card and list text is small
  at that size, as designed — the headline figures carry the page.
- Imports checked by grep: only `os`, `stat`, `struct`, `sys`, `zlib`
  at top level (plus `math` inside `Canvas.ring`). `stat` and `sys`
  are imported but unused — harmless; left in place rather than
  churn the file after final verification.

## Sport count note

Sport items are 7 of 45: Davis Cup, Nations Championship, Qatar GP,
Arsenal–City, India–NZ Test, Australian PGA, Scotland–Argentina.
Sunday 29 November was final-heavy (Davis Cup final, Nations
Championship final, Qatar GP title decider), so sport finals
dominated the day's verified news; the count is a property of the
day, not padding. No single country or beat exceeds 8 items except
sport as a whole.

## Known limitations

- The world map is a stylised equirectangular outline with rough
  continent polygons; European/Middle-East pins cluster (stories
  1, 2, 3, 6, 9, 11 are all in that area) and some pin numbers sit
  close together, though all remain individually readable.
- Items 39–45 were not re-verified in this session (V1-BASE; see
  SOURCES.md).
- The OPEC+ hero illustration is abstract (three barrels + a "JUN 27"
  tag); the barrels read as dark pillars at small size.
