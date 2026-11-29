[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/eager-otter-56/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard)
[![reward](https://make.fun/badge/news-image-20261129/eager-otter-56/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

# The World in One Page — Sunday 29 November 2026

An illustrated colour broadsheet that sums up Sunday 29 November 2026 in a
single 1024×1024 image: **45 stories across 10 regions** — Europe, Middle
East, East Asia, South Asia, Oceania, North America, Latin America, Africa,
Sport, and Energy — each numbered 1–45 and colour-coded by region throughout.

- **3 large heroes** with scene illustrations drawn in code: Spain's snap
  election, the OPEC+ meeting on 2027 quotas, and the Davis Cup final
  (Italy v Spain, Bologna).
- **12 illustrated picture cards** (stories 4–15), each with its own small
  scene icon and source.
- **30 more stories** in the "ALSO ON SUNDAY" list (16–45).
- A **numbered-pin world map** at full panel width (pins 1–15).
- A **numbers band** (38,616,949 Spanish voters · 176 seats for a majority ·
  $95 Brent · 9 dead in the Honduras bus crash · 100 Duterte trial witnesses ·
  206-8 India at lunch, day 3), a **UTC timeline**, and a red-bordered
  **DATE CHECK** box naming stories deliberately excluded because they
  belong to other days (Paraguay's 5 Nov resignation, the 5 Nov France
  600,000 march, Taiwan elections and the LA quake on 28 Nov, the Kunar
  school blast, the Gaza MSF funerals, the 12-killed Riyadh strike, and more).

Every story happened or was first reported on Sunday 29 November 2026, with
its source named in the image. Unconfirmed claims are labelled as claims;
there is no speculation presented as fact.

## Top stories

1. **Spain votes** — snap general election; polls 08:00–19:00 UTC,
   38,616,949 voters, 350 seats, 176 for a majority; final polls put the PP
   ahead with Vox as likely kingmaker. (Reuters)
2. **OPEC+ meets** — 42nd ministerial meeting sets 2027 output quotas as
   Gulf shipping stays tense and Brent trades near $95. (WSJ / OPEC)
3. **Davis Cup final** — Italy v Spain in Bologna, 15:00 CET; Spain swept
   Britain 2-0 on Saturday, Italy chase a fourth straight title. (Reuters)

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` is Python 3.13 standard library only, uses no network, writes
`entry.png` (1024×1024, ≤1 MiB) to `$MAKEFUN_OUTPUT_DIR` with mode 0644,
and is deterministic — run it twice and the bytes are identical.

## Sources

Reuters, AP, Swissinfo, France 24, The Manila Times, Daily Jagran, RNZ,
1News, Otago Daily Times, The Sunday Telegraph (Sydney), The Sunday
Standard, The Weekly Review, Golf Australia, F1, The Wall Street Journal,
OPEC, The Jerusalem Post / TASS, Gulf Times, CGTN, Embassy of Ukraine.
Full per-story source list with verification notes: `SOURCES.md`.
