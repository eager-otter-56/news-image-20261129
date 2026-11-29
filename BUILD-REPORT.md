# BUILD REPORT — news-image-20261129 provisional v1 (FIXED)

Built 2026-11-29 ~00:15–00:45 UTC (09:15–09:45 JST) in a fresh post-opening
builder session; FIXED 2026-11-29 ~01:00–01:40 UTC by a second builder
session (this session). `main.py` fresh-authored with write/edit tools only;
no prior edition's entry code was read.

## Entry

- **Stories:** 45 (3 heroes + 12 illustrated cards + 30 list items)
- **Regions:** 10 — Europe, Middle East, East Asia, South Asia, Oceania,
  North America, Latin America, Africa, Sport, Energy
- **Illustrations:** 15, all drawn in code — 3 large hero scenes (ballot box,
  oil derrick + barrel, tennis court + racket) and 12 small card icons
  (5 new icons added in the fix: trophy, bus, baseball, crash, flag)
- **entry.png:** 186,124 bytes (≤1 MiB), 1024×1024, RGB PNG
- **sha256:** `024af0a807a418b49ce20a9390129f4a7086cfb122e330bce7e2e5bc6d215e43`
- **Determinism:** PASS — three runs byte-identical (two local runs plus the
  server-form invocation from a neutral cwd, `MAKEFUN_OUTPUT_DIR=... python3
  main.py`), same sha256 every time
- **300px legibility:** PASS — full image and a fresh 300px downscale both
  viewed; masthead date, hero headlines, and numbers band read at 300px.
  The fix's visual round caught and fixed four defects: the numbers-band
  labels "DEAD IN HONDURAS BUS CRASH" (182.8px) collided with the next tile
  (shortened to "DEAD IN HONDURAS CRASH", 156.4px); the footer sources line
  (1,028px) ran off the right edge (shortened to 946.7px); card #13's
  headline wrapped to 3 lines and lost the word "threat" (shortened to
  "Sydney: 'extremist in police' threat"); list #27 truncated at
  "revamp '…" (shortened to "Kenya: Sh8.4bn State House 'wasteful'").
  Map pins verified legible, no overlaps that hide a number (Europe cluster
  London/Bern/Vienna/Bologna and the Mosgiel/Dunedin pair are separated by
  offsets).
- **Sources:** `SOURCES.md` in this directory (per-story wires + UTC times)

## The fix (why 16 stories were replaced)

The coordinator's spot-check found two v1 stories wrong-dated by 24 days.
Both came from the Daily Telegraph NZ "Latest" list, which recycles old
stories as current. EVERY story sourced to it was re-verified against a
primary wire or reputable outlet — all 16 failed and were replaced
(details + real dates in SOURCES.md, "DROPPED in the fix"):

- Cards #7 (Saudi pipeline attack — no such attack on 29 Nov; the real
  refinery attacks were 25–26 Nov), #8 (France 600k march — 5 Nov), #9
  (Paraguay president quits — 5 Nov), #10 (AI data-centre protests — 6–7 Nov),
  #12 (boat rescue — 28 Nov), #13 (Biden memoir sales — 27 Nov), #14
  (Dai Henwood dies — 10 Nov), #15 (RNZ bailout — 9 Nov).
- List #18 (Spain ballots suspended — ruling 26 Nov), #27/#28 (Kenya Ruto
  tour / Karua bid — both 28 Nov, sourced to an Instagram "Newsroom
  Circular"), #41 (Prebbleton crash — 28 Nov), #42 (Auckland FC win —
  28 Nov), #43 (Brentford 4-0 Man Utd — 28 Nov), #44 (All Blacks bronze —
  28 Nov), #45 (RNZ deficit — 9 Nov).
- Numbers band: "600,000 MARCHERS IN FRANCE" and "21,000 BIDEN MEMOIR
  COPIES" replaced by "9 DEAD IN HONDURAS CRASH" and "206-8 INDIA AT LUNCH,
  DAY 3".
- DATE CHECK box now names all 16 dropped items with their real dates.
- Daily Telegraph NZ is no longer a source anywhere in the entry; the
  footer sources line was rebuilt from the surviving wires.

Replacements (all verified 29 Nov; full wires + UTC times in SOURCES.md):
#7 Nations Championship final (AP), #8 Swiss national ballot (Swissinfo),
#9 Honduras bus crash (Reuters, first reported 29 Nov 00:10 UTC — the crash
itself was Sat 28 Nov local, noted honestly in SOURCES.md), #10 Mets sign
Vesia (Reuters), #12 Mosgiel bike crash (RNZ), #13 Sunday Telegraph
'PUBLIC ENEMY', #14 Qatar GP (F1), #15 Mosgiel scooter death (ODT),
#18 Arsenal v Man City (fixtures), #27 Sunday Standard 'WASTEFUL',
#28 Weekly Review Ruto–Tshisekedi, #41 Arthur's Pass crash (1News),
#42 India 206-8 at lunch (Reuters 00:18:32 UTC), #43 Scotland v Argentina,
#44 Australian PGA final round (Golf Australia), #45 Victoria flood
warnings (VicEmergency — warning issued 28 Nov for Sunday flooding, noted
honestly in SOURCES.md).

## Honest note: sport runs heavy

Sport is 11 of 45 stories (heroes 1, cards 2, list 8), above the brief's
~8-per-beat guideline. Sunday 29 Nov 2026 is genuinely final-heavy:
Davis Cup final, Nations Championship final day (final + 7th-place
playoff + bronze already decided Sat), Qatar GP, Premier League
(Arsenal v Man City), 2nd Test day 3, Australian PGA final round.
No non-sport 29 Nov story of comparable weight was available to swap in,
so the count stands as reported.

## Dropped as unverifiable / wrong date (v1 build)

- "Second Houthi strike on Riyadh airport, 1 Pakistani killed, 11 injured"
  — actually 12 Oct 2026, not 29 Nov
- Pakistan school roof collapse — 15 Oct 2026
- Djibouti migrant boat, 139 dead — 8–9 Oct 2026
- Oregon Silver Rail school shooting — 15 Oct 2026
- Somalia election date — no 29 Nov development found
- Egypt military support for Saudi — Oct 26 / Nov 9–11
- Russell Brand jailed 10.5 years — sentenced 9 Nov 2026
- Trump "different shape" 60 Minutes quote — interview 9 Nov; no clean
  29 Nov first report found
- China Taiwan landing drills, India Lok Sabha freeze, US Pacific Archer
  strike — reported 26–27 Nov (in DATE CHECK, not news)

## Owner file

No `.makefun/owner.json` was created: per the kit docs it is only required
when the repository owner is not the GitHub login linked to the account.
The repo owner is the linked GitHub login (eager-otter-56), so no claim
file is needed.

## Handover

NOT published to GitHub and NOT submitted — coordinator handles publish,
bundle, kit check, and submission.
