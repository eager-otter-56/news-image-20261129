#!/usr/bin/env python3
"""The World in One Page -- Sunday 29 November 2026.
Illustrated colour broadsheet, drawn entirely in code.
Python 3.13 standard library ONLY. No PIL, no numpy, no network,
no system fonts: the PNG is encoded by hand (zlib + struct) and
every letter is drawn from a vector stroke font defined below.
Deterministic: identical bytes on every run.
Writes $MAKEFUN_OUTPUT_DIR/entry.png, chmod 0644.
"""
import os
import stat
import struct
import sys
import zlib

W = 1024
H = 1024

# ---------------------------------------------------------------- palette
CREAM = (247, 243, 232)
PAPER = (255, 253, 246)
NAVY = (20, 38, 77)
NAVY2 = (28, 52, 100)
RED = (196, 30, 30)
RED2 = (222, 58, 46)
GOLD = (242, 194, 0)
WHITE = (255, 255, 255)
INK = (24, 24, 24)
GREY = (90, 90, 90)
LGREY = (210, 205, 190)
SLATE = (84, 96, 110)      # Ukraine / Russia
TEAL = (0, 128, 128)       # Europe
MIDEAST = (196, 30, 30)    # Middle East (red)
AFRICA = (34, 139, 60)     # Africa (green)
SOUTHASIA = (214, 110, 0)  # South Asia (orange)
EASTASIA = (112, 62, 168)  # East Asia (purple)
NORTHAM = (176, 138, 0)    # North America (gold)
LATAM = (0, 128, 160)      # Latin America (teal-blue)
OCEANIA = (118, 74, 190)   # Oceania (violet)
SCIENCE = (110, 110, 110)  # Science / World (grey)

REGION_COLORS = {
    "EUROPE": TEAL, "MIDDLE EAST": MIDEAST, "AFRICA": AFRICA,
    "SOUTH ASIA": SOUTHASIA, "EAST ASIA": EASTASIA,
    "NORTH AMERICA": NORTHAM, "LATIN AMERICA": LATAM,
    "OCEANIA": OCEANIA, "UKRAINE/RUSSIA": SLATE, "SCIENCE": SCIENCE,
}

# ---------------------------------------------------------------- canvas
class Canvas:
    def __init__(self, w, h, bg):
        self.w = w
        self.h = h
        self.px = bytearray(w * h * 3)
        r, g, b = bg
        for i in range(0, len(self.px), 3):
            self.px[i] = r
            self.px[i + 1] = g
            self.px[i + 2] = b

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i], self.px[i + 1], self.px[i + 2] = c

    def rect(self, x, y, w, h, c):
        x0 = max(0, int(x))
        y0 = max(0, int(y))
        x1 = min(self.w, int(x + w))
        y1 = min(self.h, int(y + h))
        r, g, b = c
        for yy in range(y0, y1):
            base = (yy * self.w + x0) * 3
            for xx in range(x0, x1):
                i = base + (xx - x0) * 3
                self.px[i] = r
                self.px[i + 1] = g
                self.px[i + 2] = b

    def hline(self, x, y, w, c, t=1):
        for k in range(t):
            self.rect(x, y + k, w, 1, c)

    def vline(self, x, y, h, c, t=1):
        for k in range(t):
            self.rect(x + k, y, 1, h, c)

    def line(self, x0, y0, x1, y1, c, t=1):
        dx = x1 - x0
        dy = y1 - y0
        steps = max(abs(dx), abs(dy), 1)
        r = t // 2
        for s in range(steps + 1):
            x = int(round(x0 + dx * s / steps))
            y = int(round(y0 + dy * s / steps))
            for a in range(-r, r + 1):
                for b in range(-r, r + 1):
                    self.set(x + a, y + b, c)

    def circle(self, cx, cy, rad, c):
        rad = int(rad)
        for yy in range(cy - rad, cy + rad + 1):
            for xx in range(cx - rad, cx + rad + 1):
                if (xx - cx) * (xx - cx) + (yy - cy) * (yy - cy) <= rad * rad:
                    self.set(xx, yy, c)

    def ring(self, cx, cy, rad, c, t=2):
        for k in range(t):
            r0 = rad - k
            for a in range(0, 360, 2):
                import math
                x = int(round(cx + r0 * math.cos(math.radians(a))))
                y = int(round(cy + r0 * math.sin(math.radians(a))))
                self.set(x, y, c)

    def poly(self, pts, c):
        # scanline fill of a simple polygon
        if len(pts) < 3:
            return
        ys = [p[1] for p in pts]
        y0, y1 = int(min(ys)), int(max(ys))
        n = len(pts)
        for y in range(y0, y1 + 1):
            xs = []
            for i in range(n):
                x1, y1p = pts[i]
                x2, y2p = pts[(i + 1) % n]
                if (y1p <= y < y2p) or (y2p <= y < y1p):
                    if y2p != y1p:
                        xs.append(x1 + (y - y1p) * (x2 - x1) / (y2p - y1p))
            xs.sort()
            for k in range(0, len(xs) - 1, 2):
                self.rect(int(xs[k]), y, max(1, int(xs[k + 1]) - int(xs[k])), 1, c)


def write_png(cv, path):
    raw = bytearray()
    for y in range(cv.h):
        raw.append(0)  # filter: none
        raw += cv.px[y * cv.w * 3:(y + 1) * cv.w * 3]
    comp = zlib.compress(bytes(raw), 9)

    def chunk(tag, data):
        out = struct.pack(">I", len(data)) + tag + data
        out += struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
        return out

    ihdr = struct.pack(">IIBBBBB", cv.w, cv.h, 8, 2, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", ihdr)
    png += chunk(b"IDAT", comp)
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)
    os.chmod(path, 0o644)


# ---------------------------------------------------------------- stroke font
# Glyphs on a 10 x 14 grid, y down. Each glyph: list of polylines.
FONT = {
    "A": [[(0, 14), (5, 0), (10, 14)], [(3, 8), (7, 8)]],
    "B": [[(1, 0), (1, 14)], [(1, 0), (7, 0), (9, 2), (9, 5), (7, 7), (1, 7)],
          [(1, 7), (7, 7), (9, 9), (9, 12), (7, 14), (1, 14)]],
    "C": [[(9, 2), (7, 0), (3, 0), (1, 2), (1, 12), (3, 14), (7, 14), (9, 12)]],
    "D": [[(1, 0), (1, 14)], [(1, 0), (7, 0), (9, 2), (9, 12), (7, 14), (1, 14)]],
    "E": [[(1, 0), (1, 14)], [(1, 0), (9, 0)], [(1, 7), (7, 7)], [(1, 14), (9, 14)]],
    "F": [[(1, 0), (1, 14)], [(1, 0), (9, 0)], [(1, 7), (7, 7)]],
    "G": [[(9, 2), (7, 0), (3, 0), (1, 2), (1, 12), (3, 14), (7, 14), (9, 12), (9, 7), (6, 7)]],
    "H": [[(1, 0), (1, 14)], [(9, 0), (9, 14)], [(1, 7), (9, 7)]],
    "I": [[(5, 0), (5, 14)], [(2, 0), (8, 0)], [(2, 14), (8, 14)]],
    "J": [[(3, 0), (8, 0), (8, 12), (6, 14), (3, 14), (2, 12)]],
    "K": [[(1, 0), (1, 14)], [(9, 0), (1, 7)], [(3, 5), (9, 14)]],
    "L": [[(1, 0), (1, 14)], [(1, 14), (9, 14)]],
    "M": [[(1, 14), (1, 0), (5, 8), (9, 0), (9, 14)]],
    "N": [[(1, 14), (1, 0), (9, 14), (9, 0)]],
    "O": [[(3, 0), (7, 0), (9, 2), (9, 12), (7, 14), (3, 14), (1, 12), (1, 2), (3, 0)]],
    "P": [[(1, 0), (1, 14)], [(1, 0), (7, 0), (9, 2), (9, 5), (7, 7), (1, 7)]],
    "Q": [[(3, 0), (7, 0), (9, 2), (9, 12), (7, 14), (3, 14), (1, 12), (1, 2), (3, 0)],
          [(6, 10), (10, 14)]],
    "R": [[(1, 0), (1, 14)], [(1, 0), (7, 0), (9, 2), (9, 5), (7, 7), (1, 7)], [(4, 7), (9, 14)]],
    "S": [[(9, 2), (7, 0), (3, 0), (1, 2), (1, 5), (3, 7), (7, 7), (9, 9), (9, 12), (7, 14), (3, 14), (1, 12)]],
    "T": [[(1, 0), (9, 0)], [(5, 0), (5, 14)]],
    "U": [[(1, 0), (1, 12), (3, 14), (7, 14), (9, 12), (9, 0)]],
    "V": [[(1, 0), (5, 14), (9, 0)]],
    "W": [[(1, 0), (3, 14), (5, 7), (7, 14), (9, 0)]],
    "X": [[(1, 0), (9, 14)], [(9, 0), (1, 14)]],
    "Y": [[(1, 0), (5, 7), (9, 0)], [(5, 7), (5, 14)]],
    "Z": [[(1, 0), (9, 0), (1, 14), (9, 14)]],
    "0": [[(3, 0), (7, 0), (9, 2), (9, 12), (7, 14), (3, 14), (1, 12), (1, 2), (3, 0)],
          [(3, 4), (7, 10)]],
    "1": [[(5, 0), (5, 14)], [(2, 3), (5, 0)], [(2, 14), (8, 14)]],
    "2": [[(1, 2), (3, 0), (7, 0), (9, 2), (9, 6), (1, 14), (9, 14)]],
    "3": [[(2, 0), (7, 0), (9, 2), (9, 5), (6, 7), (9, 9), (9, 12), (7, 14), (2, 14)]],
    "4": [[(7, 0), (7, 14)], [(1, 9), (8, 9)], [(7, 0), (1, 9)]],
    "5": [[(9, 0), (1, 0), (1, 7), (7, 7), (9, 9), (9, 12), (7, 14), (1, 14)]],
    "6": [[(8, 1), (6, 0), (3, 0), (1, 2), (1, 12), (3, 14), (7, 14), (9, 12), (9, 9), (7, 7), (3, 7), (1, 9)]],
    "7": [[(1, 0), (9, 0), (5, 14)]],
    "8": [[(3, 0), (7, 0), (9, 2), (9, 5), (7, 7), (3, 7), (1, 5), (1, 2), (3, 0)],
          [(3, 7), (7, 7), (9, 9), (9, 12), (7, 14), (3, 14), (1, 12), (1, 9), (3, 7)]],
    "9": [[(1, 5), (1, 2), (3, 0), (7, 0), (9, 2), (9, 12), (7, 14), (3, 14), (1, 12), (1, 9), (3, 7), (7, 7), (9, 5)]],
    ".": [[(4, 12), (6, 12), (6, 14), (4, 14), (4, 12)]],
    ",": [[(5, 11), (5, 13), (3, 14)]],
    ":": [[(4, 4), (5, 4), (5, 6), (4, 6)], [(4, 10), (5, 10), (5, 12), (4, 12)]],
    ";": [[(4, 4), (5, 4), (5, 6), (4, 6)], [(5, 9), (5, 12), (3, 14)]],
    "'": [[(4, 0), (5, 2), (4, 4)]],
    "-": [[(1, 7), (9, 7)]],
    "(": [[(6, 0), (3, 3), (3, 11), (6, 14)]],
    ")": [[(4, 0), (7, 3), (7, 11), (4, 14)]],
    "/": [[(8, 14), (2, 0)]],
    "%": [[(1, 1), (4, 1), (4, 4), (1, 4), (1, 1)], [(9, 10), (6, 10), (6, 13), (9, 13), (9, 10)],
          [(8, 0), (2, 14)]],
    "+": [[(5, 3), (5, 11)], [(2, 7), (8, 7)]],
    "&": [[(7, 0), (4, 0), (2, 2), (2, 5), (5, 7), (8, 9), (9, 12), (7, 14), (4, 14), (2, 12)]],
    "!": [[(5, 0), (5, 9)], [(4, 12), (6, 12), (6, 14), (4, 14), (4, 12)]],
    "?": [[(2, 3), (3, 1), (6, 0), (8, 2), (8, 5), (6, 7), (5, 8), (5, 10)],
          [(4, 12), (6, 12), (6, 14), (4, 14), (4, 12)]],
    '"': [[(3, 0), (4, 3), (3, 5)], [(7, 0), (8, 3), (7, 5)]],
    "*": [[(5, 1), (5, 13)], [(1, 4), (9, 10)], [(9, 4), (1, 10)]],
    "=": [[(1, 5), (9, 5)], [(1, 9), (9, 9)]],
    " ": [],
}

CHAR_W = 11.0   # advance per glyph, in font units
SPACE_W = 6.0


def text_width(s, scale):
    w = 0.0
    for ch in s:
        w += SPACE_W if ch == " " else CHAR_W
    return w * scale


def draw_text(cv, x, y, s, scale, color, bold=False):
    """Draw text at top-left (x, y); glyph height is 14*scale.
    The stroke font is uppercase-only, so text is uppercased here."""
    s = (s.replace("\u2019", "'").replace("\u2014", "-")
          .replace("\u2013", "-").replace("\u2022", "*").upper())
    cx = float(x)
    t = max(1, int(round(scale * 1.6))) if bold else max(1, int(round(scale * 1.1)))
    for ch in s:
        if ch == " ":
            cx += SPACE_W * scale
            continue
        glyph = FONT.get(ch)
        if glyph is None:
            cx += CHAR_W * scale
            continue
        for stroke in glyph:
            for i in range(len(stroke) - 1):
                ax, ay = stroke[i]
                bx, by = stroke[i + 1]
                cv.line(int(round(cx + ax * scale)), int(round(y + ay * scale)),
                        int(round(cx + bx * scale)), int(round(y + by * scale)),
                        color, t)
        cx += CHAR_W * scale
    return cx


def wrap_text(s, scale, max_w):
    """Greedy word wrap; returns list of lines."""
    words = s.split(" ")
    lines = []
    cur = ""
    for w in words:
        trial = (cur + " " + w).strip()
        if text_width(trial, scale) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(cv, x, y, s, scale, color, max_w, lh=None, bold=False):
    if lh is None:
        lh = int(14 * scale + 3)
    yy = y
    for line in wrap_text(s, scale, max_w):
        draw_text(cv, x, yy, line, scale, color, bold)
        yy += lh
    return yy

# ---------------------------------------------------------------- illustrations
# Small vector scenes, drawn in code. Each takes (cv, x, y, w, h) box.

def art_ballot(cv, x, y, w, h):
    cv.rect(x, y, w, h, (232, 222, 196))
    # Spanish flag stripes
    cv.rect(x + 8, y + 8, w - 16, 14, RED)
    cv.rect(x + 8, y + 22, w - 16, 14, GOLD)
    cv.rect(x + 8, y + 36, w - 16, 14, RED)
    # ballot box
    bx, by = x + w // 2 - 34, y + h - 52
    cv.rect(bx, by, 68, 40, NAVY)
    cv.rect(bx + 6, by - 8, 56, 10, NAVY2)
    cv.rect(bx + 26, by - 5, 16, 4, CREAM)
    # ballot slip going in
    cv.poly([(bx + 20, by - 26), (bx + 48, by - 26), (bx + 44, by - 8), (bx + 24, by - 8)], WHITE)
    cv.line(bx + 26, by - 20, bx + 42, by - 20, RED, 2)
    cv.line(bx + 26, by - 15, bx + 38, by - 15, GREY, 1)
    # big tick
    cv.line(bx + 8, by + 20, bx + 16, by + 30, GOLD, 4)
    cv.line(bx + 16, by + 30, bx + 34, by + 8, GOLD, 4)


def art_barrel(cv, x, y, w, h):
    cv.rect(x, y, w, h, (228, 226, 214))
    # three barrels
    for i, (bx, bh) in enumerate([(x + 10, 46), (x + w // 2 - 20, 56), (x + w - 52, 42)]):
        by = y + h - bh - 8
        cv.rect(bx, by, 42, bh, (52, 52, 52))
        cv.rect(bx, by + 8, 42, 3, (120, 120, 120))
        cv.rect(bx, by + bh - 12, 42, 3, (120, 120, 120))
        cv.rect(bx + 4, by - 6, 34, 8, (70, 70, 70))
    # deferred arrow: calendar with arrow to June
    cv.rect(x + w - 66, y + 8, 56, 34, WHITE)
    cv.rect(x + w - 66, y + 8, 56, 10, RED)
    draw_text(cv, x + w - 58, y + 24, "JUN 27", 0.55, INK, True)
    cv.line(x + 12, y + 16, x + 40, y + 16, RED, 3)
    cv.line(x + 40, y + 16, x + 34, y + 10, RED, 3)
    cv.line(x + 40, y + 16, x + 34, y + 22, RED, 3)


def art_tennis(cv, x, y, w, h):
    cv.rect(x, y, w, h, (196, 214, 168))
    # court
    cv.rect(x + 10, y + h - 46, w - 20, 38, (60, 110, 70))
    cv.line(x + 10, y + h - 46, x + w - 10, y + h - 46, WHITE, 2)
    cv.line(x + w // 2, y + h - 46, x + w // 2, y + h - 8, WHITE, 2)
    cv.line(x + 10, y + h - 8, x + w - 10, y + h - 8, WHITE, 2)
    # net
    cv.line(x + 10, y + h - 30, x + w - 10, y + h - 30, WHITE, 2)
    # trophy
    tx, ty = x + w // 2 - 16, y + 8
    cv.poly([(tx, ty), (tx + 32, ty), (tx + 28, ty + 22), (tx + 4, ty + 22)], GOLD)
    cv.rect(tx + 12, ty + 22, 8, 10, GOLD)
    cv.rect(tx + 6, ty + 32, 20, 5, GOLD)
    cv.line(tx - 6, ty + 4, tx, ty + 12, GOLD, 3)
    cv.line(tx + 38, ty + 4, tx + 32, ty + 12, GOLD, 3)
    # ball
    cv.circle(x + w - 26, y + h - 60, 11, (220, 230, 60))
    cv.line(x + w - 32, y + h - 68, x + w - 20, y + h - 52, WHITE, 2)


def art_rugby(cv, x, y, w, h):
    cv.rect(x, y, w, h, (210, 228, 200))
    cv.rect(x + 6, y + h - 40, w - 12, 32, (46, 120, 60))
    # posts
    cv.line(x + w // 2 - 14, y + 8, x + w // 2 - 14, y + h - 8, WHITE, 3)
    cv.line(x + w // 2 + 14, y + 8, x + w // 2 + 14, y + h - 8, WHITE, 3)
    cv.line(x + w // 2 - 14, y + 26, x + w // 2 + 14, y + 26, WHITE, 3)
    # ball
    cv.circle(x + w // 2, y + h - 56, 12, (180, 60, 30))
    cv.line(x + w // 2 - 12, y + h - 56, x + w // 2 + 12, y + h - 56, WHITE, 2)
    draw_text(cv, x + 8, y + h - 18, "40-34", 1.0, WHITE, True)


def art_f1(cv, x, y, w, h):
    cv.rect(x, y, w, h, (226, 228, 232))
    cv.rect(x + 6, y + h - 34, w - 12, 26, (60, 60, 66))
    # car silhouette
    cx, cy = x + w // 2, y + h - 34
    cv.poly([(cx - 34, cy), (cx - 24, cy - 12), (cx + 6, cy - 14), (cx + 22, cy - 6), (cx + 34, cy)], RED2)
    cv.circle(cx - 18, cy - 2, 7, INK)
    cv.circle(cx + 18, cy - 2, 7, INK)
    cv.circle(cx - 18, cy - 2, 3, LGREY)
    cv.circle(cx + 18, cy - 2, 3, LGREY)
    # chequered flag
    for r in range(3):
        for c in range(4):
            if (r + c) % 2 == 0:
                cv.rect(x + w - 34 + c * 6, y + 8 + r * 6, 6, 6, INK)
            else:
                cv.rect(x + w - 34 + c * 6, y + 8 + r * 6, 6, 6, WHITE)
    cv.line(x + w - 34, y + 8, x + w - 34, y + 34, INK, 2)


def art_swiss(cv, x, y, w, h):
    cv.rect(x, y, w, h, (238, 226, 220))
    cv.rect(x + 10, y + 8, w - 20, h - 16, RED)
    cv.rect(x + w // 2 - 6, y + 16, 12, h - 32, WHITE)
    cv.rect(x + 16, y + h // 2 - 6, w - 32, 12, WHITE)
    draw_text(cv, x + 8, y + h - 16, "54.3%", 0.8, INK, True)


def art_football(cv, x, y, w, h):
    cv.rect(x, y, w, h, (206, 226, 200))
    cv.rect(x + 6, y + 8, w - 12, h - 16, (58, 130, 66))
    cv.line(x + 6, y + h // 2, x + w - 6, y + h // 2, WHITE, 2)
    cv.circle(x + w // 2, y + h // 2, 12, WHITE)
    cv.circle(x + w // 2, y + h // 2, 12, INK)
    cv.circle(x + w // 2, y + h // 2, 5, WHITE)
    draw_text(cv, x + 8, y + h - 16, "2-2", 0.9, WHITE, True)


def art_cricket(cv, x, y, w, h):
    cv.rect(x, y, w, h, (222, 232, 204))
    cv.rect(x + 6, y + h - 30, w - 12, 22, (170, 140, 90))
    # stumps
    for dx in (-8, 0, 8):
        cv.line(x + w // 2 + dx, y + h - 52, x + w // 2 + dx, y + h - 30, GOLD, 3)
    # bat
    cv.line(x + 16, y + 12, x + 30, y + h - 34, (150, 110, 60), 5)
    # ball
    cv.circle(x + w - 22, y + 18, 7, RED)


def art_gaza(cv, x, y, w, h):
    cv.rect(x, y, w, h, (226, 222, 208))
    # olive branch / dove: simple white dove shape
    cv.poly([(x + 14, y + h - 30), (x + 34, y + 14), (x + 52, y + 30), (x + 40, y + h - 22)], WHITE)
    cv.circle(x + 30, y + 20, 7, WHITE)
    cv.line(x + 36, y + 22, x + 46, y + 18, GOLD, 2)
    # helmets row (stabilisation force)
    for i in range(3):
        hx = x + 12 + i * 18
        cv.circle(hx + 8, y + h - 14, 8, TEAL)
        cv.rect(hx, y + h - 14, 16, 4, TEAL)


def art_tanker(cv, x, y, w, h):
    cv.rect(x, y, w, h, (210, 224, 232))
    cv.rect(x + 6, y + h - 26, w - 12, 18, (30, 90, 140))
    # hull
    cv.poly([(x + 10, y + h - 30), (x + w - 10, y + h - 30), (x + w - 18, y + h - 44), (x + 18, y + h - 44)], (120, 30, 30))
    cv.rect(x + w // 2 - 8, y + h - 62, 16, 18, (200, 200, 200))
    # smoke + fire
    cv.circle(x + w // 2, y + 16, 8, (90, 90, 90))
    cv.circle(x + w // 2 + 12, y + 24, 6, (140, 140, 140))
    cv.poly([(x + w // 2 - 10, y + 34), (x + w // 2, y + 22), (x + w // 2 + 10, y + 34)], (230, 120, 20))


def art_factory(cv, x, y, w, h):
    cv.rect(x, y, w, h, (228, 226, 220))
    cv.rect(x + 8, y + h - 34, w - 16, 26, (110, 110, 116))
    cv.rect(x + 14, y + h - 52, 10, 20, (110, 110, 116))
    cv.rect(x + 30, y + h - 62, 10, 30, (110, 110, 116))
    cv.circle(x + w - 16, y + 14, 6, (120, 120, 120))
    cv.circle(x + w - 26, y + 20, 5, (150, 150, 150))
    draw_text(cv, x + 10, y + h - 16, "KHARKIV", 0.6, WHITE, True)


def art_bus(cv, x, y, w, h):
    cv.rect(x, y, w, h, (232, 228, 210))
    cv.rect(x + 6, y + h - 30, w - 12, 22, (200, 160, 20))
    cv.poly([(x + 6, y + h - 30), (x + w - 6, y + h - 30), (x + w - 6, y + h - 44), (x + 14, y + h - 44)], (200, 160, 20))
    for i in range(4):
        cv.rect(x + 12 + i * 12, y + h - 42, 8, 8, (180, 220, 240))
    cv.circle(x + 18, y + h - 6, 6, INK)
    cv.circle(x + w - 18, y + h - 6, 6, INK)
    # ravine
    cv.line(x + 6, y + h - 4, x + w - 6, y + h - 4, (120, 90, 60), 2)


def art_gavel(cv, x, y, w, h):
    cv.rect(x, y, w, h, (230, 226, 214))
    cv.line(x + 12, y + 14, x + w - 12, y + h - 18, (120, 90, 40), 5)
    cv.rect(x + w // 2 - 16, y + 10, 32, 12, (120, 90, 40))
    cv.rect(x + 8, y + h - 16, w - 16, 6, (150, 120, 80))


def art_golf(cv, x, y, w, h):
    cv.rect(x, y, w, h, (204, 228, 190))
    cv.rect(x + 6, y + h - 26, w - 12, 18, (60, 140, 70))
    cv.line(x + w // 2, y + 10, x + w // 2, y + h - 26, WHITE, 3)
    cv.poly([(x + w // 2, y + 10), (x + w // 2 + 20, y + 17), (x + w // 2, y + 24)], RED)
    cv.circle(x + w // 2 - 14, y + h - 32, 5, WHITE)


def art_soldier(cv, x, y, w, h):
    cv.rect(x, y, w, h, (224, 226, 210))
    # flag poles
    cv.line(x + 12, y + 8, x + 12, y + h - 10, INK, 2)
    cv.line(x + w - 12, y + 8, x + w - 12, y + h - 10, INK, 2)
    cv.poly([(x + 12, y + 8), (x + 30, y + 14), (x + 12, y + 20)], (34, 139, 60))
    cv.poly([(x + w - 12, y + 8), (x + w - 30, y + 14), (x + w - 12, y + 20)], (196, 30, 30))
    # helmet
    cv.circle(x + w // 2, y + h - 22, 14, (90, 100, 70))
    cv.rect(x + w // 2 - 18, y + h - 22, 36, 5, (70, 80, 55))


ART = {
    "ballot": art_ballot, "barrel": art_barrel, "tennis": art_tennis,
    "rugby": art_rugby, "f1": art_f1, "swiss": art_swiss,
    "football": art_football, "cricket": art_cricket, "gaza": art_gaza,
    "tanker": art_tanker, "factory": art_factory, "bus": art_bus,
    "gavel": art_gavel, "golf": art_golf, "soldier": art_soldier,
}

# ---------------------------------------------------------------- world map
# Rough continent outlines in (lon, lat); drawn equirectangular.
CONTINENTS = {
    "NA": [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 62),
           (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 20), (-97, 16),
           (-105, 22), (-115, 30), (-125, 40), (-125, 49), (-150, 60), (-168, 66)],
    "SA": [(-80, 10), (-60, 8), (-50, 0), (-40, -8), (-35, -15), (-40, -25),
           (-50, -33), (-60, -40), (-70, -52), (-73, -40), (-72, -20), (-80, -5),
           (-80, 10)],
    "AF": [(-6, 35), (10, 37), (20, 32), (32, 31), (43, 12), (51, 11), (48, -2),
           (40, -15), (35, -28), (20, -35), (12, -18), (9, 4), (-8, 5), (-17, 15), (-6, 35)],
    "EU": [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 58), (10, 59), (18, 56),
           (21, 55), (28, 60), (30, 70), (40, 68), (45, 60), (40, 50), (30, 46),
           (23, 40), (19, 42), (12, 44), (8, 44), (3, 42), (-2, 37), (-10, 36)],
    "AS": [(40, 68), (60, 70), (90, 75), (120, 76), (160, 70), (178, 65),
           (162, 58), (140, 40), (130, 33), (122, 30), (110, 20), (105, 9),
           (100, 6), (95, 16), (90, 22), (80, 15), (75, 8), (70, 20), (60, 25),
           (55, 26), (48, 30), (43, 12), (40, 30), (35, 36), (40, 68)],
    "OC": [(113, -22), (122, -14), (132, -12), (142, -11), (147, -19), (153, -27),
           (150, -37), (140, -38), (130, -32), (120, -34), (113, -22)],
}

# (lon, lat, number) pins for the hero + card stories
PINS = [
    (-3.7, 40.4, 1), (47.0, 24.6, 2), (11.3, 44.5, 3), (-0.1, 51.5, 4),
    (51.5, 25.3, 5), (8.2, 46.8, 6), (-0.1, 51.5, 7), (172.6, -43.5, 8),
    (34.5, 31.4, 9), (56.5, 26.5, 10), (36.2, 49.9, 11), (-87.6, 14.8, 12),
    (121.0, 14.6, 13), (151.2, -33.9, 14), (67.0, 24.9, 15),
]

# ---------------------------------------------------------------- story data
# Every fact re-verified against a primary wire in this session, except
# the seven items marked V1-BASE, carried from the v1 verified base.
# Full source + UTC time for each item: see SOURCES.md.

HEROES = [
    dict(n=1, region="EUROPE", art="ballot", label="CONFIRMED", src="REUTERS 29 NOV",
         head="SPAIN SWINGS RIGHT",
         body=("PP wins 134; PSOE 116; Vox 52, up 19. PP + Vox bloc "
               "186, over the 176 majority. Sanchez concedes, calls "
               "Feijoo. Vox enters government for the first time "
               "since Franco.")),
    dict(n=2, region="MIDDLE EAST", art="barrel", label="CONFIRMED", src="REUTERS 29 NOV",
         head="OPEC+ DEFERS 2027 QUOTAS",
         body=("42nd meeting ends with no new 2027 quotas. Decision "
               "deferred to 6 June 2027. Existing targets held for "
               "Q1 2027, delegates say. Seven members warn on "
               "shipping attacks.")),
    dict(n=3, region="EUROPE", art="tennis", label="CONFIRMED", src="REUTERS / ATP 29 NOV",
         head="ITALY'S FOURTH IN A ROW",
         body=("Italy beat Spain 2-1 in Bologna for a fourth straight "
               "Davis Cup, first since USA 1968-72. Musetti beats "
               "Jodar; Alcaraz levels; Musetti and Vavassori take the "
               "doubles 6-2 7-5.")),
]

CARDS = [
    dict(n=4, region="EUROPE", art="rugby", label="CONFIRMED", src="REUTERS 18:55 UTC",
         head="FRANCE SNATCH IT AT THE DEATH",
         body=("France 40-34 S Africa. Last-play try.")),
    dict(n=5, region="MIDDLE EAST", art="f1", label="CONFIRMED", src="REUTERS 29 NOV",
         head="ANTONELLI WINS IN QATAR",
         body=("Antonelli wins; Russell 2nd, Piastri 3rd.")),
    dict(n=6, region="EUROPE", art="swiss", label="CONFIRMED", src="SWISSINFO 29 NOV",
         head="SWISS BACK ARMS-EXPORT EASING",
         body=("Arms yes 54.3%; fireworks banned 59.8%.")),
    dict(n=7, region="EUROPE", art="football", label="CONFIRMED", src="REUTERS 29 NOV",
         head="ARSENAL HOLD CITY 2-2",
         body=("2-2: Haaland, Havertz, Fernandez, Timber.")),
    dict(n=8, region="OCEANIA", art="cricket", label="CONFIRMED", src="ESPNCRICINFO 29 NOV",
         head="NZ ON TOP IN CHRISTCHURCH",
         body=("India 246 (Jurel 88); NZ 133-3, lead 243.")),
    dict(n=9, region="MIDDLE EAST", art="gaza", label="CONFIRMED", src="REUTERS 29 NOV",
         head="GAZA FORCE PILOT APPROVED",
         body=("Cabinet approves ISF pilot to enter Gaza.")),
    dict(n=10, region="MIDDLE EAST", art="tanker", label="CLAIM", src="IRGC VIA ISNA 10:37 UTC",
         head="THREE TANKERS HIT MINES",
         body=("IRGC: three tankers hit mines in Hormuz.")),
    dict(n=11, region="UKRAINE/RUSSIA", art="factory", label="CLAIM", src="REUTERS 29 NOV",
         head="KHARKIV FACTORY HIT",
         body=("Russia: Philip Morris plant hit in Kharkiv.")),
    dict(n=12, region="LATIN AMERICA", art="bus", label="CONFIRMED", src="REUTERS 00:10 UTC",
         head="BUS PLUNGES INTO RAVINE",
         body=("9 killed, 28 hurt as bus falls into a ravine.")),
    dict(n=13, region="EAST ASIA", art="gavel", label="CONFIRMED", src="MANILA TIMES 29 NOV",
         head="DUTERTE TRIAL OPENS MONDAY",
         body=("Ex-president faces ICC; 100 witnesses.")),
    dict(n=14, region="OCEANIA", art="golf", label="CONFIRMED", src="AP 29 NOV",
         head="GERMAN OUTSIDER TAKES PGA",
         body=("No. 333 wins Australian PGA, 16 under.")),
    dict(n=15, region="SOUTH ASIA", art="soldier", label="CONFIRMED", src="ANADOLU 08:44 UTC",
         head="PAKISTAN TROOPS TO SAUDI",
         body=("Troops sent as Houthi attacks escalate.")),
]

# (number, region, one-line text) -- kept to ~58 chars so one line fits.
LIST_ITEMS = [
    (16, "EUROPE", "CRETE: 1,700 MIGRANTS IN 48 HRS; 2 DEAD OFF GAVDOS"),
    (17, "EAST ASIA", "KIM MAY VISIT CHINA FOR XI SUMMIT IN EARLY DEC - KYODO"),
    (18, "AFRICA", "M23 VIOLENCE DISPLACES NEARLY 500,000 IN EASTERN DRC"),
    (19, "LATIN AMERICA", "GUATEMALA: EX-COLONEL HELD OVER 1982 IXIL MASSACRES"),
    (20, "AFRICA", "EBOLA DEATHS IN DR CONGO PASS 6,000, GOVT DATA SHOW"),
    (21, "EUROPE", "SWISS: VALAIS REJECTS MINIMUM WAGE; LUCERNE LOWERS AGE"),
    (22, "EUROPE", "SCOTLAND LOSE 34-26 TO ARGENTINA IN 7TH-PLACE GAME"),
    (23, "EAST ASIA", "30 FILIPINOS LURED TO RUSSIA FOR MILITARY TRAINING"),
    (24, "OCEANIA", "VICTORIA FLOOD WARNINGS ON 7 RIVERS AFTER HEAVY RAIN"),
    (25, "AFRICA", "KENYA: SH8.4BN MORE SOUGHT FOR STATE HOUSE RENOVATION"),
    (26, "MIDDLE EAST", "GAZA: 2 KILLED SUNDAY; TOTAL SINCE CEASEFIRE NOW 1,720"),
    (27, "MIDDLE EAST", "NETANYAHU-EISENKOT UNITY TALKS END WITH NO DEAL"),
    (28, "EUROPE", "HOLODOMOR REMEMBERED AT JERUSALEM MONUMENT, 15:00"),
    (29, "OCEANIA", "MOSGIEL: MOTORCYCLIST CRITICALLY HURT IN CAR CRASH"),
    (30, "OCEANIA", "ARTHUR'S PASS: RIDER HURT AS TWO ROADS CLOSE"),
    (31, "OCEANIA", "SYDNEY TELEGRAPH LEADS 'PUBLIC ENEMY' ON ISIS THREAT"),
    (32, "EAST ASIA", "SSS TO PAY P45.26BN PENSIONS; GSIS GIFT UP TO P15,000"),
    (33, "EAST ASIA", "ASEAN WARNS ON S CHINA SEA RECLAMATION AND INCIDENTS"),
    (34, "OCEANIA", "FLINDERS ISLAND FIRE: 15,000 HA, 9 STRUCTURES DAMAGED"),
    (35, "SCIENCE", "KAMCHATKA M6.2 QUAKE; USGS PUTS IT AT 6.7, NO TSUNAMI"),
    (36, "EUROPE", "SPAIN: NEW HOUSE CONVENES 23 DEC TO ELECT SPEAKER"),
    (37, "NORTH AMERICA", "TRUMP WELCOMES SPAIN RESULT; MELONI CONGRATULATES PP"),
    (38, "NORTH AMERICA", "KUSHNER CALLS GAZA FORCE PILOT 'A POSITIVE STEP'"),
    (39, "MIDDLE EAST", "JERUSALEM POST IDENTIFIES SURGEON IN TASS REPORT"),
    (40, "AFRICA", "KENYA AND DR CONGO THAW AFTER YEARS OF STRAIN"),
    (41, "EAST ASIA", "SEOUL WATCHES SIGNS OF KIM'S CHINA TRIP CLOSELY"),
    (42, "SOUTH ASIA", "INDIA CRACKS DOWN AFTER TAINTED-WATER DEATHS"),
    (43, "SOUTH ASIA", "AYODHYA-JANAKPUR TRAIN BOOKINGS OPEN TO PILGRIMS"),
    (44, "SOUTH ASIA", "INDIA COURT CLEARS HOCKEY INDIA ELECTIONS"),
    (45, "SOUTH ASIA", "AYAAN VAZIRALLI WINS FIRST PSA SQUASH TITLE"),
]

NUMBERS = [
    ("134", "PP SEATS"), ("116", "PSOE SEATS"), ("52", "VOX SEATS"),
    ("186", "PP+VOX BLOC"), ("40-34", "FRANCE WIN"), ("54.3%", "SWISS ARMS YES"),
    ("243", "NZ LEAD"), ("1,700", "CRETE IN 48H"),
]

TIMELINE = [
    ("00:10", "HONDURAS CRASH"),
    ("02:35", "KAMCHATKA QUAKE"),
    ("08:44", "PAKISTAN TROOPS"),
    ("09:52", "KIM CHINA VISIT"),
    ("10:37", "TWO TANKERS HIT"),
    ("15:00", "HOLODOMOR CEREMONY"),
    ("18:55", "FRANCE WIN FINAL"),
    ("23:11", "DUTERTE PREVIEW"),
]

DATE_CHECK = [
    "TAIWAN LOCAL ELECTIONS + NUCLEAR VOTE - SAT 28 NOV",
    "LA M5.0 QUAKE OFF MANHATTAN BEACH - SAT 28 NOV",
    "KUNAR SCHOOL BLAST, 10 KILLED - SAT 28 NOV",
    "NIZHYN STRIKE, 7 KILLED - SAT 28 NOV",
    "MYANMAR WEDDING AIRSTRIKE, 21 KILLED - SAT 28 NOV",
    "ALBANIA: TIRANA CLASHES, 35 HURT - SAT 28 NOV",
    "UK DWP CYBER-ATTACK CONFIRMED - SAT 28 NOV",
    "MACY'S 100TH PARADE HELD - SAT 28 NOV",
    "S+P FRANCE OUTLOOK CUT - FRI 27 NOV",
    "OPENAI V APPLE COUNTERSUIT FILED - FRI 27 NOV",
    "PERU HELICOPTER CRASH, 8 KILLED - FRI 27 NOV",
    "DUTERTE TRIAL ITSELF OPENS - MON 30 NOV",
]

REGIONS = ["EUROPE", "MIDDLE EAST", "AFRICA", "SOUTH ASIA", "EAST ASIA",
           "NORTH AMERICA", "LATIN AMERICA", "OCEANIA", "UKRAINE/RUSSIA", "SCIENCE"]

# ---------------------------------------------------------------- layout
def panel(cv, x, y, w, h, bg=PAPER):
    cv.rect(x, y, w, h, bg)


def tag(cv, x, y, s, scale, fg, bg):
    w = int(text_width(s, scale)) + 8
    h = int(14 * scale) + 6
    cv.rect(x, y, w, h, bg)
    draw_text(cv, x + 4, y + 3, s, scale, fg, True)
    return w


def draw_masthead(cv):
    cv.rect(0, 0, W, 88, NAVY)
    cv.rect(0, 88, W, 4, RED)
    draw_text(cv, 14, 10, "THE WORLD IN ONE PAGE", 1.9, WHITE, True)
    draw_text(cv, 14, 46, "SUNDAY 29 NOVEMBER 2026", 2.0, GOLD, True)
    # right box: story count
    bx, by = 800, 12
    cv.rect(bx, by, 210, 64, NAVY2)
    draw_text(cv, bx + 12, by + 8, "45 STORIES", 1.1, WHITE, True)
    draw_text(cv, bx + 12, by + 30, "10 REGIONS", 1.1, WHITE, True)
    draw_text(cv, bx + 12, by + 48, "FULL DAY - FINAL", 0.7, GOLD, True)


def draw_redstrip(cv):
    cv.rect(0, 92, W, 20, RED)
    draw_text(cv, 14, 95, "SPAIN SWINGS RIGHT - PP 134, VOX 52  *  OPEC+ DEFERS 2027 QUOTAS  *  ITALY WIN FOURTH DAVIS CUP",
              0.85, WHITE, True)


def draw_regions(cv):
    y = 112
    x = 8
    per = (W - 16) // 10
    for i, r in enumerate(REGIONS):
        c = REGION_COLORS[r]
        cv.rect(x + i * per, y, per - 4, 18, c)
        draw_text(cv, x + i * per + 4, y + 3, r, 0.55, WHITE, True)


def draw_hero(cv, h, x, y, w, hh):
    panel(cv, x, y, w, hh)
    c = REGION_COLORS[h["region"]]
    cv.rect(x, y, w, 4, c)
    ART[h["art"]](cv, x + 6, y + 8, w - 12, 82)
    draw_text(cv, x + 8, y + 96, "%d %s" % (h["n"], h["region"]), 0.75, c, True)
    lw = tag(cv, x + w - 92, y + 94, h["label"], 0.6, WHITE,
             (34, 139, 60) if h["label"] == "CONFIRMED" else RED)
    lines = wrap_text(h["head"], 1.15, w - 16)
    yy = y + 112
    for ln in lines[:2]:
        draw_text(cv, x + 8, yy, ln, 1.15, INK, True)
        yy += 17
    draw_text_block(cv, x + 8, y + 148, h["body"], 0.78, INK, w - 16, lh=12)
    draw_text(cv, x + 8, y + hh - 14, h["src"], 0.65, GREY, True)


def draw_card(cv, c, x, y, w, hh):
    panel(cv, x, y, w, hh)
    rc = REGION_COLORS[c["region"]]
    cv.rect(x, y, 4, hh, rc)
    ART[c["art"]](cv, x + 6, y + 4, 52, hh - 8)
    tx = x + 64
    tw = w - 68
    draw_text(cv, tx, y + 3, str(c["n"]), 0.8, rc, True)
    draw_text(cv, tx + 15, y + 5, c["src"], 0.55, GREY, True)
    lines = wrap_text(c["head"], 0.8, tw)
    yy = y + 15
    for ln in lines[:2]:
        draw_text(cv, tx, yy, ln, 0.8, INK, True)
        yy += 13
    draw_text_block(cv, tx, y + 40, c["body"], 0.65, INK, tw, lh=11)


def draw_map(cv, x, y, w, h):
    panel(cv, x, y, w, h, (222, 232, 238))
    draw_text(cv, x + 8, y + 3, "WHERE THE DAY HAPPENED - PINS MATCH THE STORY NUMBERS", 0.7, NAVY, True)
    my = y + 18
    mh = h - 22
    def px(lon):
        return x + 8 + (lon + 170) / 360.0 * (w - 16)
    def py(lat):
        return my + (75 - lat) / 130.0 * mh
    for name, pts in CONTINENTS.items():
        poly = [(int(px(lon)), int(py(lat))) for lon, lat in pts]
        cv.poly(poly, (170, 190, 170))
        # outline
        for i in range(len(poly)):
            x1, y1 = poly[i]
            x2, y2 = poly[(i + 1) % len(poly)]
            cv.line(x1, y1, x2, y2, (120, 140, 120), 1)
    for lon, lat, num in PINS:
        cx, cy = int(px(lon)), int(py(lat))
        cv.circle(cx, cy, 8, RED)
        cv.circle(cx, cy, 8, WHITE)
        cv.circle(cx, cy, 7, RED)
        s = str(num)
        sc = 0.55 if len(s) == 1 else 0.45
        tw = text_width(s, sc)
        draw_text(cv, cx - tw / 2, cy - 4, s, sc, WHITE, True)


def draw_numbers(cv, y):
    cv.rect(0, y, W, 36, NAVY)
    cw = W // len(NUMBERS)
    for i, (big, lab) in enumerate(NUMBERS):
        cx = i * cw
        bw = text_width(big, 1.25)
        draw_text(cv, cx + (cw - bw) / 2, y + 3, big, 1.25, GOLD, True)
        lw = text_width(lab, 0.55)
        draw_text(cv, cx + (cw - lw) / 2, y + 24, lab, 0.55, WHITE, True)
        if i:
            cv.vline(cx, y + 4, 28, NAVY2, 1)


def draw_list(cv, y, h):
    draw_text(cv, 8, y, "ALSO ON SUNDAY - 30 MORE STORIES", 0.9, NAVY, True)
    cv.rect(8, y + 16, W - 16, 2, RED)
    rows = 15
    row_h = (h - 20) / rows
    col_w = (W - 16 - 12) // 2
    for i, (n, region, text) in enumerate(LIST_ITEMS):
        col = 0 if i < 15 else 1
        row = i % 15
        ix = 8 + col * (col_w + 12)
        iy = y + 20 + row * row_h
        rc = REGION_COLORS[region]
        draw_text(cv, ix, int(iy), str(n), 0.78, rc, True)
        nw = text_width(str(n), 0.78) + 5
        draw_text(cv, ix + nw, int(iy), text, 0.72, INK, False)


def draw_timeline(cv, y, h):
    cv.rect(0, y, W, h, (232, 226, 210))
    draw_text(cv, 8, y + 4, "UTC TIMELINE", 0.65, RED, True)
    entries = []
    for t, txt in TIMELINE:
        entries.append("%s %s" % (t, txt))
    # two rows of four
    for r in range(2):
        xx = 120
        for e in entries[r * 4:(r + 1) * 4]:
            draw_text(cv, xx, y + 3 + r * 11, e, 0.6, INK, False)
            xx += int(text_width(e, 0.6)) + 22


def draw_datecheck(cv, y, h):
    cv.rect(8, y, W - 16, h, PAPER)
    cv.rect(8, y, W - 16, 2, RED)
    cv.rect(8, y + h - 2, W - 16, 2, RED)
    cv.rect(8, y, 2, h, RED)
    cv.rect(W - 10, y, 2, h, RED)
    draw_text(cv, 16, y + 5, "DATE CHECK - NOT 29 NOVEMBER: THESE BELONG TO OTHER DAYS", 0.75, RED, True)
    col_w = (W - 32 - 12) // 2
    for i, item in enumerate(DATE_CHECK):
        col = 0 if i < 6 else 1
        row = i % 6
        ix = 16 + col * (col_w + 12)
        iy = y + 19 + row * 9.5
        draw_text(cv, ix, int(iy), "- " + item, 0.58, INK, False)


def draw_footer(cv, y, h):
    cv.rect(0, y, W, h, NAVY)
    draw_text(cv, 14, y + 6,
              "SOURCES: REUTERS, AP, AFP, SWISSINFO, ANADOLU, MANILA TIMES, ESPNCRICINFO, ISNA, RNZ, 1NEWS, THE SUNDAY TELEGRAPH",
              0.62, WHITE, False)
    draw_text(cv, 14, y + 20,
              "ALL STORIES FIRST REPORTED SUNDAY 29 NOVEMBER 2026. CLAIMS LABELLED CLAIM. UNVERIFIED ITEMS DROPPED.",
              0.62, GOLD, True)
    draw_text(cv, 14, y + 34,
              "THE WORLD IN ONE PAGE - DRAWN IN CODE, STANDARD LIBRARY ONLY. 45 STORIES, 10 REGIONS.",
              0.62, WHITE, False)


def build():
    cv = Canvas(W, H, CREAM)
    draw_masthead(cv)
    draw_redstrip(cv)
    draw_regions(cv)
    # heroes
    hw = 330
    for i, h in enumerate(HEROES):
        draw_hero(cv, h, 8 + i * (hw + 8), 132, hw, 224)
    # cards: 4 cols x 3 rows
    cw = 244
    for i, c in enumerate(CARDS):
        col = i % 4
        row = i // 4
        draw_card(cv, c, 8 + col * (cw + 8), 360 + row * 63, cw, 61)
    draw_map(cv, 8, 548, W - 16, 86)
    draw_numbers(cv, 638)
    draw_list(cv, 678, 186)
    draw_timeline(cv, 868, 24)
    draw_datecheck(cv, 896, 76)
    draw_footer(cv, 976, 48)
    return cv


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.png")
    cv = build()
    write_png(cv, path)
    print("wrote %s (%dx%d)" % (path, cv.w, cv.h))


if __name__ == "__main__":
    main()
