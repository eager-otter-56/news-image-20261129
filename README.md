# news-image-20261129 — The World in One Day

[![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/eager-otter-56/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/eager-otter-56/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

A single-image broadsheet of Sunday 29 November 2026's world news:
45 dated stories from 10 world regions, built for the make.fun
news-image-20261129 competition. This v5 build is the "carrier-split"
rebuild.

## The design in one paragraph

Every fact rides the carrier that survives a 1024→300px downscale.
Facts that must be read are big numbers and bold headlines (numbers
band at 64px cap height, hero headlines in serif bold at 40px).
Breadth is carried by the printed story count and continuous
numbering (heroes 1–3, cards 4–15, ALSO 16–45), not by per-story
detail. Evidence is carried by solid colour status chips
(CONFIRMED / OFFICIAL / REPORTED / CLAIM) whose presence reads as
shape even where letters soften. Relationships are colour bars: the
Spain seat bar, the Hormuz claim-vs-JMIC bars, the drone bars.
Nothing on the page is set below 10px cap height; cards carry no
body copy at all.

## Layout

Navy masthead with the day named in serif bold · red strap of the
three leads · six-stat numbers band · region counts + UTC timeline ·
three hero panels (Spain election, Hormuz tankers, Zelensky
ceasefire) with colour-proportion data bars · twelve story cards
beside a world map ("WHERE IT HAPPENED") · ALSO ON SUNDAY, 30 more
stories in three tidy columns · DATE CHECK box listing what was
deliberately left out as other days' news, with the status-chip
definitions.

## Build

`main.py` is a single self-contained Python 3 file, standard library
only (no PIL, no network). It embeds Liberation Sans / Serif glyphs
baked at the exact sizes used and blitted 1:1, and renders
`entry.png` (1024×1024) into `$MAKEFUN_OUTPUT_DIR`, mode 0644,
deterministically — two runs are byte-identical.

Run it the way the grader does:

```
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

Sources for every story: `SOURCES.md`. Build details, type sizes
and verification numbers: `BUILD-REPORT.md`.
