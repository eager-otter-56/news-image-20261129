# news-image-20261129 — The World in One Day

[![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/eager-otter-56/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/eager-otter-56/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

A single 1024×1024 PNG that sums up one day of world news: Sunday
29 November 2026. Forty-five dated stories from ten world regions,
drawn entirely in code — no photographs, no external assets.

The three lead stories get full panels with data bars: Spain's snap
election (final seat count, with the seat bar and the 176 majority
line), Iran's claim that two tankers hit mines in the Strait of
Hormuz (set against the JMIC count of 17 tankers struck since
1 November), and President Zelensky's offer, in an Al Jazeera
interview, of a ceasefire on the current front line. Twelve more
stories appear as cards with stat badges, thirty more as a numbered
list, and a world map shows where the day happened.

Every claim carries its status — CONFIRMED, OFFICIAL, REPORTED or
CLAIM — with the definitions printed on the page, and a DATE CHECK
box lists the stories deliberately left out because they belong to
other days. Sources are named beside each story; the full source
notes are in SOURCES.md.

## Running

```
python3 main.py
```

Writes `entry.png` to `$MAKEFUN_OUTPUT_DIR` (default `/output`) with
mode 0644. Python 3 standard library only; no network; deterministic
— repeated runs produce byte-identical output.

## Licence

MIT — see LICENSE.
