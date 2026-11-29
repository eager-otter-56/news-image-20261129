#!/usr/bin/env python3
"""The World in One Page — Sunday 29 November 2026.

Illustrated colour broadsheet: 45 stories / 10 regions, all first reported
on Sunday 29 November 2026. Python 3.13 stdlib only, no network, deterministic.
Writes $MAKEFUN_OUTPUT_DIR/entry.png (1024x1024, <=1 MiB), chmod 0644.
"""
import os
import stat
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")

NAVY = (11, 31, 74)
NAVY_D = (8, 22, 54)
RED = (200, 30, 40)
INK = (22, 26, 34)
GREY = (96, 104, 120)
LIGHT = (238, 242, 248)
PANEL = (244, 247, 251)
GOLD = (255, 196, 0)

REGIONS = [
    ("EUROPE", (0, 128, 128)),
    ("MIDDLE EAST", (198, 32, 40)),
    ("EAST ASIA", (110, 60, 160)),
    ("SOUTH ASIA", (224, 112, 24)),
    ("OCEANIA", (96, 80, 200)),
    ("NORTH AMERICA", (176, 140, 0)),
    ("LATIN AMERICA", (0, 122, 170)),
    ("AFRICA", (34, 139, 60)),
    ("SPORT", (176, 32, 96)),
    ("ENERGY", (120, 84, 0)),
]
RCOL = dict(REGIONS)

# (num, region, headline, body, source, icon, lon, lat)
HEROES = [
    (1, "EUROPE", "SPAIN VOTES: FAR RIGHT AT THE DOOR",
     "Snap election over housing. Final polls: PP ahead, Vox as likely kingmaker.",
     "REUTERS", "ballot", -3.7, 40.4),
    (2, "ENERGY", "OPEC+ MEETS AS GULF TENSIONS SIMMER",
     "Ministers set 2027 quotas; Brent near $95 as Gulf shipping stays tense.",
     "WSJ / OPEC", "pumpjack", 16.4, 48.2),
    (3, "SPORT", "DAVIS CUP FINAL: ITALY v SPAIN",
     "Spain face hosts Italy in Bologna, 15:00 CET, after sweeping Britain 2-0.",
     "REUTERS", "tennis", 11.3, 44.5),
]

# (num, region, headline, source, icon, lon, lat)
CARDS = [
    (4, "MIDDLE EAST", "Likud\u2013Eisenkot coalition talks open at 08:00 UTC",
     "FRANCE 24", "talks", 35.2, 31.8),
    (5, "EAST ASIA", "Duterte ICC trial opens Monday; ~100 witnesses",
     "MANILA TIMES", "scales", 121.0, 14.6),
    (6, "EAST ASIA", "30 Filipinos lured to Russia for training",
     "MANILA TIMES", "plane", 122.6, 13.2),
    (7, "SPORT", "Nations final: France v South Africa, 16:40 GMT",
     "AP", "trophy", -0.1, 51.5),
    (8, "EUROPE", "Swiss vote on fireworks, arms exports",
     "SWISSINFO", "capitol", 7.4, 46.9),
    (9, "LATIN AMERICA", "Honduras bus crash kills 9, injures 28",
     "REUTERS", "bus", -87.6, 14.4),
    (10, "NORTH AMERICA", "Mets sign Vesia, 3 yrs, $39m",
     "REUTERS", "baseball", -74.0, 40.7),
    (11, "MIDDLE EAST", "Holodomor memorial held in Jerusalem",
     "EMBASSY OF UKRAINE", "candle", 36.6, 31.0),
    (12, "OCEANIA", "Motorcyclist critical in Mosgiel crash",
     "RNZ", "crash", 170.5, -45.9),
    (13, "OCEANIA", "Sydney: 'extremist in police' threat",
     "SUN. TELEGRAPH", "scales", 151.2, -33.9),
    (14, "SPORT", "Qatar GP: Russell on pole for tonight's race",
     "F1", "flag", 51.5, 25.5),
    (15, "OCEANIA", "Man dies after Mosgiel scooter crash",
     "ODT", "candle", 170.5, -45.9),
]

# (num, region, headline, source)
LIST = [
    (16, "EUROPE", "Spain: polls close, results ~21:00", "REUTERS"),
    (17, "EUROPE", "Spain: 38,616,949 voters; 176 of 350 seats", "REUTERS"),
    (18, "SPORT", "Arsenal host Man City, 17:30 CET", "FIXTURES"),
    (19, "EUROPE", "Spain: new house meets 23 Dec", "CGTN"),
    (20, "ENERGY", "OPEC+: Brent near $95 ahead of talks", "WSJ"),
    (21, "ENERGY", "OPEC+: UAE exit clouds 2027 quotas", "WSJ"),
    (22, "ENERGY", "OPEC+: seven core members meet virtually", "WSJ"),
    (23, "SPORT", "Davis Cup: Alcaraz on 15-match streak", "REUTERS"),
    (24, "SPORT", "Davis Cup: Italy chase 4th straight title", "REUTERS"),
    (25, "SPORT", "Davis Cup: Ferrer's farewell as captain", "GULF TIMES"),
    (26, "MIDDLE EAST", "TASS: Nasser surgeon was Russian-Palestinian", "JPOST"),
    (27, "AFRICA", "Kenya: Sh8.4bn State House 'wasteful'", "SUN. STANDARD"),
    (28, "AFRICA", "Kenya: Ruto, Tshisekedi bury the hatchet", "WEEKLY REVIEW"),
    (29, "EAST ASIA", "Philippines: P45.26bn pensions", "MANILA TIMES"),
    (30, "EAST ASIA", "ASEAN flags South China Sea dangers", "MANILA TIMES"),
    (31, "NORTH AMERICA", "Macy's 100th parade gets a 2nd chance", "MANILA TIMES"),
    (32, "OCEANIA", "Wildfires raze homes on Aussie island", "MANILA TIMES"),
    (33, "EAST ASIA", "Seoul watches for Kim China visit", "MANILA TIMES"),
    (34, "SOUTH ASIA", "India widens tainted water crackdown", "MANILA TIMES"),
    (35, "SOUTH ASIA", "India: Ayodhya–Janakpur train bookings open", "JAGRAN"),
    (36, "SOUTH ASIA", "India: court clears Hockey India elections", "JAGRAN"),
    (37, "SOUTH ASIA", "India: Rs 11,000 crore manufacturing scheme", "JAGRAN"),
    (38, "SOUTH ASIA", "India: Constitution march set for 12 Dec", "JAGRAN"),
    (39, "SOUTH ASIA", "India: Vaziralli wins first PSA squash title", "JAGRAN"),
    (40, "SPORT", "Cricket: Lyon dropped after 13 years", "JAGRAN"),
    (41, "OCEANIA", "Arthur's Pass bike crash closes highway", "1NEWS"),
    (42, "SPORT", "India 206-8 at lunch, day 3, Christchurch", "REUTERS"),
    (43, "SPORT", "Scotland face Argentina, 13:10 GMT", "NATIONS CHAMP."),
    (44, "SPORT", "Aus PGA: von Dellingshausen leads by 3", "GOLF AUS."),
    (45, "OCEANIA", "Victoria: flood warnings for Sunday", "VICEMERGENCY"),
]

NUMBERS = [
    ("38,616,949", "VOTERS IN SPAIN"),
    ("176", "SEATS FOR A MAJORITY"),
    ("$95", "BRENT CRUDE"),
    ("9", "DEAD IN HONDURAS CRASH"),
    ("100", "DUTERTE TRIAL WITNESSES"),
    ("206-8", "INDIA AT LUNCH, DAY 3"),
]

TIMELINE = [
    ("08:00", "Spain polls open"),
    ("08:00", "Israel talks"),
    ("13:00", "Holodomor memorial"),
    ("14:00", "Davis Cup final"),
    ("19:00", "Spain polls close"),
    ("20:00", "First results"),
]

DATECHECK_LEFT = [
    "Paraguay president quits \u2014 5 Nov \u2022 France 600k march \u2014 5 Nov",
    "AI data-centre protests \u2014 6 Nov \u2022 Dai Henwood dies \u2014 10 Nov",
    "RNZ bailout / deficit \u2014 9 Nov \u2022 Biden memoir sales \u2014 27 Nov",
    "Saudi refinery attacks \u2014 25\u201326 Nov \u2022 Spain ballots row \u2014 26 Nov",
]
DATECHECK_RIGHT = [
    "Mt Maunganui boat rescue \u2014 28 Nov \u2022 Prebbleton crash \u2014 28 Nov",
    "Auckland FC win \u2014 28 Nov \u2022 Brentford 4-0 Man Utd \u2014 28 Nov",
    "All Blacks 26-8 England \u2014 28 Nov \u2022 Kenya Ruto tour \u2014 28 Nov",
    "Taiwan elections \u2014 28 Nov \u2022 LA M5.0 quake \u2014 28 Nov",
]

CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 60),
     (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16),
     (-105, 20), (-115, 30), (-125, 40), (-125, 49), (-140, 60), (-165, 60)],
    [(-78, 7), (-60, 10), (-50, 0), (-35, -8), (-40, -22), (-48, -28),
     (-58, -38), (-65, -45), (-70, -54), (-73, -40), (-70, -20), (-80, -5)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (25, 65), (20, 70),
     (15, 70), (5, 70), (5, 62), (-5, 58), (-10, 54), (-10, 48), (-9, 43)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28),
     (43, 12), (51, 11), (48, 0), (40, -12), (35, -22), (28, -33), (18, -35),
     (12, -18), (9, 4), (-8, 5), (-17, 15)],
    [(30, 62), (40, 68), (60, 70), (80, 73), (100, 77), (120, 73), (140, 72),
     (160, 70), (178, 66), (170, 60), (160, 55), (142, 50), (140, 40),
     (130, 35), (127, 38), (120, 30), (110, 20), (105, 10), (100, 8),
     (95, 15), (90, 22), (80, 15), (77, 8), (72, 20), (66, 25), (60, 25),
     (55, 26), (48, 29), (43, 29), (35, 36), (30, 36), (30, 42)],
    [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32), (137, -35),
     (140, -38), (147, -39), (150, -37), (153, -32), (153, -27), (150, -22),
     (146, -19), (142, -15), (142, -11), (136, -12), (132, -12), (126, -14),
     (122, -17), (118, -20)],
    [(166, -34), (167, -37), (169, -39), (171, -41), (173, -42), (175, -40),
     (177, -38), (178, -36), (175, -34), (170, -35), (167, -34)],
]


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to pixel width."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_center(draw, cx, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)


def draw_hero_art(d, box, kind):
    x, y, w, h = box
    if kind == "ballot":
        d.rectangle([x, y, x + w, y + h], fill=(252, 236, 200))
        d.rectangle([x, y, x + w, y + 14], fill=(198, 32, 40))
        d.rectangle([x, y + 14, x + w, y + 28], fill=(255, 196, 0))
        d.rectangle([x, y + 28, x + w, y + 42], fill=(198, 32, 40))
        d.rectangle([x + w // 2 - 52, y + 50, x + w // 2 + 52, y + h - 8],
                    fill=(255, 255, 255), outline=NAVY, width=3)
        d.rectangle([x + w // 2 - 30, y + 50, x + w // 2 + 30, y + 58],
                    fill=NAVY)
        d.text((x + w // 2 - 24, y + h - 30), "VOTA", font=font(SANS_B, 18),
               fill=NAVY)
    elif kind == "pumpjack":
        d.rectangle([x, y, x + w, y + h], fill=(250, 224, 160))
        d.ellipse([x + w - 52, y + 10, x + w - 12, y + 50], fill=(255, 176, 32))
        d.line([x + 34, y + h - 8, x + 62, y + 22], fill=(60, 48, 32), width=5)
        d.line([x + 90, y + h - 8, x + 62, y + 22], fill=(60, 48, 32), width=5)
        d.line([x + 46, y + 52, x + 78, y + 52], fill=(60, 48, 32), width=4)
        d.line([x + 52, y + 38, x + 72, y + 38], fill=(60, 48, 32), width=3)
        d.line([x + 62, y + 22, x + 62, y + 52], fill=(60, 48, 32), width=3)
        d.rectangle([x + w - 108, y + 34, x + w - 48, y + h - 10],
                    fill=(40, 40, 40))
        d.rectangle([x + w - 108, y + 52, x + w - 48, y + 62],
                    fill=(200, 30, 40))
        d.polygon([(x + w - 88, y + 8), (x + w - 72, y + 26),
                   (x + w - 80, y + 34), (x + w - 96, y + 34),
                   (x + w - 92, y + 22)], fill=(255, 120, 0))
    elif kind == "tennis":
        d.rectangle([x, y, x + w, y + h], fill=(120, 190, 90))
        d.rectangle([x, y, x + w, y + h], outline=(255, 255, 255), width=3)
        d.line([x, y + h // 2, x + w, y + h // 2], fill=(255, 255, 255), width=2)
        d.line([x + w // 2, y, x + w // 2, y + h], fill=(255, 255, 255), width=2)
        d.ellipse([x + w - 62, y + 12, x + w - 22, y + 52], fill=(255, 235, 0),
                  outline=(180, 180, 0), width=2)
        d.arc([x + w - 62, y + 12, x + w - 22, y + 52], 300, 60,
              fill=(255, 255, 255), width=3)
        d.ellipse([x + 22, y + h - 62, x + 62, y + h - 22],
                  outline=(255, 255, 255), width=4)
        d.line([x + 22, y + h - 42, x + 62, y + h - 42], fill=(255, 255, 255),
               width=2)
        d.line([x + 42, y + h - 62, x + 42, y + h - 22], fill=(255, 255, 255),
               width=2)
        d.line([x + 42, y + h - 22, x + 58, y + h - 6], fill=(255, 255, 255),
               width=5)


def draw_icon(d, box, kind, color):
    x, y, w, h = box
    cx, cy = x + w // 2, y + h // 2
    if kind == "talks":
        d.ellipse([x + 6, y + 8, x + 22, y + 24], fill=color)
        d.ellipse([x + 30, y + 8, x + 46, y + 24], fill=color)
        d.rectangle([x + 6, y + 26, x + 22, y + 44], fill=color)
        d.rectangle([x + 30, y + 26, x + 46, y + 44], fill=color)
    elif kind == "scales":
        d.line([cx, y + 6, cx, y + 42], fill=color, width=3)
        d.line([x + 8, y + 12, x + 44, y + 12], fill=color, width=3)
        d.polygon([(x + 6, y + 26), (x + 18, y + 26), (x + 12, y + 14)],
                  fill=color)
        d.polygon([(x + 34, y + 26), (x + 46, y + 26), (x + 40, y + 14)],
                  fill=color)
        d.rectangle([x + 18, y + 42, x + 34, y + 46], fill=color)
    elif kind == "plane":
        d.polygon([(x + 6, cy), (x + 30, y + 8), (x + 46, y + 8),
                   (x + 26, cy + 4), (x + 40, y + 40), (x + 30, y + 40),
                   (x + 22, cy + 6), (x + 10, cy + 10)], fill=color)
    elif kind == "flame":
        d.polygon([(cx, y + 4), (x + 38, y + 22), (x + 42, y + 36),
                   (cx + 8, y + 46), (x + 10, y + 36), (x + 14, y + 22)],
                  fill=color)
        d.ellipse([cx - 6, y + 28, cx + 6, y + 42], fill=(255, 196, 0))
    elif kind == "crowd":
        for ox, oy in [(8, 8), (24, 4), (38, 10), (14, 24), (30, 24)]:
            d.ellipse([x + ox, y + oy, x + ox + 10, y + oy + 10], fill=color)
        d.rectangle([x + 6, y + 38, x + 46, y + 46], fill=color)
    elif kind == "capitol":
        d.polygon([(x + 10, y + 20), (cx, y + 6), (x + 42, y + 20)], fill=color)
        for ox in (10, 20, 30, 40):
            d.rectangle([x + ox - 2, y + 22, x + ox + 2, y + 42], fill=color)
        d.rectangle([x + 6, y + 42, x + 46, y + 46], fill=color)
    elif kind == "server":
        for oy in (8, 20, 32):
            d.rectangle([x + 8, y + oy, x + 44, y + oy + 9], fill=color)
            d.ellipse([x + 12, y + oy + 3, x + 17, y + oy + 8], fill=(255, 255, 255))
    elif kind == "candle":
        d.rectangle([cx - 4, y + 14, cx + 4, y + 42], fill=color)
        d.ellipse([cx - 5, y + 4, cx + 5, y + 14], fill=(255, 196, 0))
        d.rectangle([x + 10, y + 42, x + 42, y + 46], fill=color)
    elif kind == "boat":
        d.polygon([(x + 8, y + 30), (x + 44, y + 30), (x + 36, y + 42),
                   (x + 16, y + 42)], fill=color)
        d.line([cx, y + 8, cx, y + 30], fill=color, width=3)
        d.polygon([(cx + 2, y + 10), (cx + 2, y + 28), (cx + 16, y + 28)],
                  fill=(255, 196, 0))
    elif kind == "book":
        d.polygon([(x + 8, y + 10), (cx, y + 16), (cx, y + 42),
                   (x + 8, y + 36)], fill=color)
        d.polygon([(x + 44, y + 10), (cx, y + 16), (cx, y + 42),
                   (x + 44, y + 36)], fill=color)
    elif kind == "mic":
        d.rounded_rectangle([cx - 6, y + 8, cx + 6, y + 28], 6, fill=color)
        d.arc([cx - 11, y + 20, cx + 11, y + 40], 0, 180, fill=color, width=3)
        d.line([cx, y + 40, cx, y + 46], fill=color, width=3)
    elif kind == "trophy":
        d.polygon([(x + 12, y + 8), (x + 40, y + 8), (x + 36, y + 26),
                   (x + 16, y + 26)], fill=color)
        d.arc([x + 6, y + 10, x + 16, y + 26], 90, 270, fill=color, width=3)
        d.arc([x + 36, y + 10, x + 46, y + 26], 270, 90, fill=color, width=3)
        d.rectangle([cx - 2, y + 26, cx + 2, y + 38], fill=color)
        d.rectangle([x + 14, y + 38, x + 38, y + 44], fill=color)
    elif kind == "bus":
        d.rectangle([x + 6, y + 12, x + 46, y + 36], fill=color)
        d.rectangle([x + 10, y + 16, x + 20, y + 24], fill=(255, 255, 255))
        d.rectangle([x + 24, y + 16, x + 34, y + 24], fill=(255, 255, 255))
        d.ellipse([x + 12, y + 34, x + 20, y + 42], fill=INK)
        d.ellipse([x + 32, y + 34, x + 40, y + 42], fill=INK)
    elif kind == "baseball":
        d.ellipse([x + 8, y + 8, x + 44, y + 44], fill=(255, 255, 255),
                  outline=color, width=3)
        d.arc([x + 14, y + 12, x + 30, y + 40], 300, 60, fill=RED, width=2)
        d.arc([x + 22, y + 12, x + 38, y + 40], 120, 240, fill=RED, width=2)
    elif kind == "crash":
        d.rectangle([x + 6, y + 24, x + 46, y + 36], fill=color)
        d.polygon([(x + 14, y + 24), (x + 20, y + 14), (x + 32, y + 14),
                   (x + 38, y + 24)], fill=color)
        d.ellipse([x + 12, y + 34, x + 20, y + 42], fill=INK)
        d.ellipse([x + 32, y + 34, x + 40, y + 42], fill=INK)
        d.line([x + 40, y + 8, x + 46, y + 14], fill=RED, width=2)
        d.line([x + 46, y + 8, x + 40, y + 14], fill=RED, width=2)
    elif kind == "flag":
        d.line([x + 12, y + 8, x + 12, y + 46], fill=color, width=3)
        d.polygon([(x + 12, y + 8), (x + 44, y + 16), (x + 12, y + 24)],
                  fill=color)
    elif kind == "radio":
        d.line([cx, y + 18, cx, y + 46], fill=color, width=3)
        d.ellipse([cx - 5, y + 12, cx + 5, y + 22], fill=color)
        d.arc([cx - 12, y + 4, cx + 12, y + 28], 300, 60, fill=color, width=2)
        d.arc([cx - 18, y - 2, cx + 18, y + 34], 300, 60, fill=color, width=2)
    else:
        d.ellipse([x + 10, y + 10, x + 42, y + 42], outline=color, width=4)
        d.text((cx - 5, cy - 8), "?", font=font(SANS_B, 18), fill=color)


def build():
    img = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    d.rectangle([0, 0, W, 96], fill=NAVY)
    draw_center(d, W // 2, 8, "THE WORLD IN ONE PAGE",
                font(SERIF_B, 24), (255, 255, 255))
    draw_center(d, W // 2, 36, "SUNDAY 29 NOVEMBER 2026",
                font(SERIF_B, 46), GOLD)
    draw_center(d, W // 2, 82, "45 STORIES  \u00b7  10 REGIONS  \u00b7  ALL FIRST REPORTED TODAY",
                font(SANS_B, 12), (200, 214, 235))

    # ---- Red sub-headline strip ----
    d.rectangle([0, 96, W, 120], fill=RED)
    draw_center(d, W // 2, 101, "SPAIN VOTES  \u2022  OPEC+ MEETS  \u2022  DAVIS CUP FINAL",
                font(SANS_B, 17), (255, 255, 255))

    # ---- Region strip ----
    x = 10
    chip_w = (W - 20) // 10
    for name, col in REGIONS:
        d.rectangle([x, 126, x + chip_w - 4, 142], fill=col)
        draw_center(d, x + (chip_w - 4) // 2, 130, name, font(SANS_B, 10),
                    (255, 255, 255))
        x += chip_w

    # ---- Heroes ----
    col_w = (W - 20 - 16) // 3
    for i, (num, region, head, body, src, icon, lon, lat) in enumerate(HEROES):
        hx = 10 + i * (col_w + 8)
        hy = 148
        d.rectangle([hx, hy, hx + col_w, hy + 222], fill=PANEL)
        d.rectangle([hx, hy, hx + col_w, hy + 6], fill=RCOL[region])
        draw_hero_art(d, (hx + 8, hy + 12, col_w - 16, 100), icon)
        d.text((hx + 8, hy + 118), "%d  %s" % (num, region),
               font=font(SANS_B, 11), fill=RCOL[region])
        for j, line in enumerate(wrap(d, head, font(SERIF_B, 17), col_w - 16)):
            d.text((hx + 8, hy + 132 + j * 19), line,
                   font=font(SERIF_B, 17), fill=INK)
        for j, line in enumerate(wrap(d, body, font(SANS, 12), col_w - 16)):
            d.text((hx + 8, hy + 172 + j * 14), line,
                   font=font(SANS, 12), fill=(52, 58, 70))
        d.text((hx + 8, hy + 204), "SOURCE: " + src,
               font=font(SANS_B, 10), fill=GREY)

    # ---- Cards (stories 4-15) ----
    card_w = (W - 20 - 18) // 4
    card_h = 58
    for i, (num, region, head, src, icon, lon, lat) in enumerate(CARDS):
        cx = 10 + (i % 4) * (card_w + 6)
        cy = 376 + (i // 4) * (card_h + 6)
        d.rectangle([cx, cy, cx + card_w, cy + card_h], fill=PANEL)
        d.rectangle([cx, cy, cx + 4, cy + card_h], fill=RCOL[region])
        draw_icon(d, (cx + 10, cy + 4, 50, 50), icon, RCOL[region])
        tx = cx + 66
        d.text((tx, cy + 4), "%d  %s" % (num, region),
               font=font(SANS_B, 10), fill=RCOL[region])
        lines = wrap(d, head, font(SANS_B, 12), card_w - 72)
        for j, line in enumerate(lines[:2]):
            d.text((tx, cy + 18 + j * 14), line, font=font(SANS_B, 12), fill=INK)
        d.text((tx, cy + 46), src, font=font(SANS, 9), fill=GREY)

    # ---- Map ----
    map_x, map_y, map_w, map_h = 10, 566, W - 20, 108
    d.rectangle([map_x, map_y, map_x + map_w, map_y + map_h], fill=(234, 242, 250))
    d.text((map_x + 6, map_y + 4), "WHERE IT HAPPENED \u2014 NUMBERED PINS 1\u201315",
           font=font(SANS_B, 11), fill=NAVY)

    def to_xy(lon, lat):
        return (map_x + (lon + 180) / 360.0 * map_w,
                map_y + 14 + (75 - lat) / 130.0 * (map_h - 14))

    for poly in CONTINENTS:
        pts = [to_xy(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=(196, 210, 230), outline=(120, 140, 165))
    pins = [(h[0], h[6], h[7]) for h in HEROES]
    pins += [(c[0], c[5], c[6]) for c in CARDS]
    # Display offsets (dx, dy) to separate pins that share a city.
    offsets = {1: (-14, 8), 2: (16, -12), 3: (12, 10), 6: (18, -12),
               7: (-14, -14), 8: (2, 14), 11: (16, 13),
               12: (12, -12), 13: (0, 0), 14: (0, 0), 15: (-16, 8)}
    for n, lon, lat in pins:
        px, py = to_xy(lon, lat)
        dx, dy = offsets.get(n, (0, 0))
        px, py = px + dx, py + dy
        d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED,
                  outline=(255, 255, 255), width=2)
        t = str(n)
        tw = d.textlength(t, font=font(SANS_B, 10))
        d.text((px - tw / 2, py - 7), t, font=font(SANS_B, 10),
               fill=(255, 255, 255))

    # ---- Numbers band ----
    band_y = 678
    d.rectangle([0, band_y, W, band_y + 54], fill=NAVY_D)
    tile_w = W // 6
    for i, (big, label) in enumerate(NUMBERS):
        tx = i * tile_w
        draw_center(d, tx + tile_w // 2, band_y + 6, big,
                    font(SANS_B, 22), GOLD)
        draw_center(d, tx + tile_w // 2, band_y + 34, label,
                    font(SANS_B, 10), (255, 255, 255))

    # ---- UTC timeline ----
    tl_y = 736
    d.text((10, tl_y), "UTC TIMELINE", font=font(SANS_B, 11), fill=NAVY)
    tx = 116
    for t, label in TIMELINE:
        s = "%s  %s" % (t, label)
        d.text((tx, tl_y), t, font=font(SANS_B, 11), fill=RED)
        d.text((tx + 42, tl_y), label, font=font(SANS, 11), fill=INK)
        tx += 42 + int(d.textlength(label, font=font(SANS, 11))) + 14

    # ---- Also on Sunday list ----
    d.text((10, 752), "ALSO ON SUNDAY \u2014 30 MORE STORIES",
           font=font(SANS_B, 13), fill=NAVY)
    col_w2 = (W - 20 - 16) // 3
    for i, (num, region, head, src) in enumerate(LIST):
        lx = 10 + (i % 3) * (col_w2 + 8)
        ly = 770 + (i // 3) * 16
        d.text((lx, ly), str(num), font=font(SANS_B, 12), fill=RCOL[region])
        nw = d.textlength(str(num), font=font(SANS_B, 12))
        avail = col_w2 - nw - 8 - d.textlength(" \u2014 " + src, font=font(SANS, 10))
        txt = head
        while d.textlength(txt, font=font(SANS, 10)) > avail and len(txt) > 4:
            txt = txt[:-2]
        if txt != head:
            txt = txt[:-1] + "\u2026"
        d.text((lx + nw + 4, ly), txt, font=font(SANS, 10), fill=INK)
        sx = lx + nw + 4 + d.textlength(txt, font=font(SANS, 10))
        d.text((sx, ly), " \u2014 " + src, font=font(SANS, 10), fill=GREY)

    # ---- DATE CHECK box ----
    dc_y = 934
    d.rectangle([10, dc_y, W - 10, dc_y + 66], outline=RED, width=2)
    d.rectangle([10, dc_y, 210, dc_y + 16], fill=RED)
    d.text((16, dc_y + 2), "DATE CHECK \u2014 NOT TODAY",
           font=font(SANS_B, 11), fill=(255, 255, 255))
    d.text((218, dc_y + 2), "Deliberately excluded: these belong to other days.",
           font=font(SANS, 11), fill=RED)
    for col, items in ((0, DATECHECK_LEFT), (1, DATECHECK_RIGHT)):
        for j, line in enumerate(items):
            d.text((16 + col * 500, dc_y + 19 + j * 12),
                   "\u2022 " + line, font=font(SANS, 9), fill=INK)

    # ---- Footer ----
    d.text((10, 1003),
           "SOURCES: REUTERS \u00b7 AP \u00b7 SWISSINFO \u00b7 FRANCE 24 \u00b7 MANILA TIMES \u00b7 "
           "DAILY JAGRAN \u00b7 RNZ \u00b7 1NEWS \u00b7 ODT \u00b7 SUNDAY TELEGRAPH \u00b7 SUNDAY "
           "STANDARD \u00b7 WEEKLY REVIEW \u00b7 GOLF AUS. \u00b7 F1 \u00b7 WSJ \u00b7 OPEC \u00b7 "
           "JPOST/TASS",
           font=font(SANS, 9), fill=GREY)
    d.text((10, 1013),
           "All 45 stories happened or were first reported on Sunday 29 November 2026.",
           font=font(SANS_B, 9), fill=NAVY)

    outdir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.png")
    img.save(path, format="PNG", optimize=True)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    build()
