# news-image-20261129 — The World in One Page

[![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/eager-otter-56/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/eager-otter-56/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

**Sum up 29 November's world news in one image** — a 1024×1024
illustrated colour broadsheet: **45 stories across 10 regions**, all
from Sunday 29 November 2026.

## The day in one page

- **Spain swings right** — PP 134, PSOE 116, Vox 52; the PP+Vox bloc
  (186) clears the 176 majority, and Vox enters national government
  for the first time since Franco.
- **OPEC+ defers 2027 quotas** — the 42nd ministerial meeting ends
  with no new quotas; the decision is pushed to 6 June 2027.
- **Italy win a fourth straight Davis Cup** — 2-1 over Spain in
  Bologna, the first four-peat since the USA in 1968–72.

Plus 12 illustrated cards (France's last-play Nations Championship
win, Antonelli in Qatar, the Swiss referendums, Arsenal–City 2-2,
and more) and 30 further stories, a numbered-pin world map, a numbers
band, a UTC timeline, and a DATE CHECK box that names the big
28/30 November stories deliberately left out.

## How it is built

`main.py` is Python 3.13 **standard library only**. It hand-encodes
the PNG (zlib + struct) and draws every letter with its own vector
stroke font defined in the code — no PIL, no fonts, no network, no
external assets. Deterministic: run it twice and the bytes are
identical.

```bash
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png (1024x1024)
```

## Sources

Every story was verified against a primary wire (Reuters, AP, AFP,
Swissinfo, Anadolu, Manila Times, ESPNcricinfo, ISNA, RNZ, Kyodo,
Nikkei, Al Jazeera and others) with a UTC time. Per-story sources are
in [SOURCES.md](SOURCES.md); the build and verification log is in
[BUILD-REPORT.md](BUILD-REPORT.md).

## License

MIT — see [LICENSE](LICENSE).
