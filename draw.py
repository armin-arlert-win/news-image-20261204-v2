#!/usr/bin/env python3
"""NEWS-IMAGE-04 V2 — draws entry.png (1024x1024) direct to a pixel canvas.

Fresh build from zero. 28 stories, every one first reported Friday
4 December 2026 (see RESEARCH-V2.md for the per-story DATE CHECK),
6 continents, 3 illustrated leads, a real world map with numbered pins.
Layout: header / 3 leads / map strip / 5x5 story grid / footer.
Run: python3 draw.py  -> writes entry.png beside this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

NAVY = (13, 27, 62)
NAVY2 = (24, 48, 96)
GOLD = (212, 175, 55)
PAPER = (248, 246, 240)
INK = (20, 20, 24)
MUTE = (90, 90, 96)
RED = (178, 34, 34)
BLUE = (30, 90, 168)
GREEN = (34, 120, 70)
CARD = (255, 255, 255)
LINE = (200, 198, 190)
MAPSEA = (176, 208, 226)
MAPLAND = (118, 168, 118)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- stories
# (n, kicker, headline, lat, lon) — lat/lon place the numbered map pin.
STORIES = [
    (1, "KYIV · LEAD", "Day of Mourning: flags at half-mast for 13 killed in strikes", 50.45, 30.52),
    (2, "BEIJING · LEAD", "Kim Jong Un rides home by armoured train after China visit", 39.90, 116.40),
    (3, "CARACAS · LEAD", "Exiled leader Gonzalez returns home after two years away", 10.48, -66.87),
    (4, "MOSCOW", "Kremlin reads out fake Macron-Burnham call transcript", 55.75, 37.62),
    (5, "SAROV", "Fire at nuclear centre kills five; radiation normal", 54.93, 43.32),
    (6, "BERLIN", "Germany summons Russian envoy, pledges more missiles", 52.52, 13.40),
    (7, "ROME", "General strike halts rail, ports and schools", 41.90, 12.50),
    (8, "BELGRADE", "Vucic party to boycott presidential election", 44.79, 20.45),
    (9, "GENEVA", "Chess: Gukesh trails Sindarov 3-5 into Game 9", 46.20, 6.14),
    (10, "HONG KONG", "Abby Choi murder: ex-husband and in-laws convicted", 22.32, 114.17),
    (11, "MYANMAR", "Airstrike kills 23 civilians at wedding preparations", 21.90, 96.00),
    (12, "NEW DELHI", "Parliament passes women's reservation bills", 28.61, 77.21),
    (13, "PAPUA", "Unrest linked to independence kills at least 62", -2.53, 140.72),
    (14, "SEOUL", "Ex-president Yoon's drone sentence cut to 23 years", 37.57, 126.98),
    (15, "HORMUZ", "Iran claims tanker hit a sea mine in blockade standoff", 26.50, 56.30),
    (16, "GAZA", "500-troop international force to deploy in two months", 31.50, 34.47),
    (17, "WASHINGTON", "Trump signs permitting overhaul, touts Keystone XL", 38.90, -77.04),
    (18, "WASHINGTON", "Nvidia chief grilled in Senate over smuggled chips", 38.70, -77.20),
    (19, "MARYLAND", "Ex-NSA chief Bolton faces sentencing today", 39.00, -76.80),
    (20, "NEW YORK", "Bitcoin suffers sharpest sell-off in four years", 40.71, -74.00),
    (21, "DARFUR", "UN condemns drone strike on aid house in Nyala", 12.05, 24.88),
    (22, "NIGERIA", "Boko Haram attack kills nine travellers", 11.83, 13.15),
    (23, "SENEGAL", "More than 200 migrants missing at sea", 14.72, -17.47),
    (24, "ABU DHABI", "UAE quits US-led group mediating Sudan war", 24.45, 54.38),
    (25, "SYDNEY", "Heatwave past 40C bakes western Sydney", -33.87, 151.21),
    (26, "MELBOURNE", "Court: Woolworths ran illusory discounts", -37.81, 144.96),
    (27, "DARMSTADT", "Gaia maps Milky Way, finds exoplanets, black holes", 49.87, 8.65),
    (28, "CAPE CANAVERAL", "Falcon 9 launches radar satellites; booster lands", 28.39, -80.61),
]

LEAD_CAPTIONS = {
    1: "Kyiv mourns 13+ killed in two days of Russian strikes; the first Hanukkah candle is lit the same night.",
    2: "KCNA confirms Kim crossed home at dawn after Xi talks in Beijing and a Tianjin port tour.",
    3: "Crowds chant 'elections now' as the 2024 vote winner lands in Caracas, greeted by Maria Corina Machado.",
}

# ------------------------------------------------------------- world map
# Coarse continent outlines in (lon, lat); drawn equirectangular.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66), (-80, 73),
     (-65, 62), (-55, 52), (-60, 46), (-70, 42), (-75, 35), (-80, 32), (-81, 26),
     (-84, 30), (-90, 21), (-97, 16), (-94, 17), (-87, 13), (-83, 9), (-79, 9),
     (-83, 15), (-90, 14), (-97, 16), (-105, 20), (-110, 23), (-114, 28), (-120, 34),
     (-125, 40), (-124, 48), (-130, 55), (-145, 60), (-158, 58), (-165, 60)],
    [(-58, 64), (-52, 60), (-43, 60), (-40, 64), (-32, 68), (-22, 70), (-20, 76),
     (-30, 81), (-45, 80), (-58, 76), (-68, 70)],
    [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18), (-70, -23),
     (-70, -30), (-72, -37), (-73, -44), (-74, -50), (-70, -54), (-66, -55),
     (-68, -50), (-65, -45), (-62, -40), (-57, -35), (-52, -32), (-48, -28),
     (-41, -23), (-35, -9), (-35, -6), (-44, -3), (-50, 0), (-53, 4), (-58, 6),
     (-62, 9), (-68, 11), (-72, 12), (-77, 8)],
    [(-17, 15), (-17, 21), (-15, 27), (-10, 31), (-6, 34), (0, 36), (10, 37),
     (11, 34), (20, 32), (30, 31), (32, 31), (34, 28), (37, 22), (39, 18),
     (43, 12), (48, 11), (51, 12), (44, 5), (41, 0), (40, -5), (40, -10),
     (36, -18), (33, -26), (28, -33), (20, -35), (17, -32), (15, -27), (13, -18),
     (12, -12), (13, -6), (9, 4), (4, 6), (-8, 5), (-13, 8), (-17, 12)],
    [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (-2, 49), (0, 51), (3, 53),
     (8, 57), (10, 59), (5, 60), (5, 62), (10, 64), (13, 66), (18, 69), (25, 71),
     (30, 70), (40, 68), (50, 69), (60, 69), (70, 72), (80, 73), (90, 75),
     (100, 76), (110, 74), (120, 73), (130, 72), (140, 72), (150, 70), (160, 69),
     (170, 66), (178, 65), (178, 62), (170, 60), (162, 58), (158, 52), (150, 59),
     (142, 55), (140, 50), (135, 43), (130, 42), (127, 40), (126, 38), (122, 37),
     (120, 32), (121, 28), (118, 25), (110, 21), (108, 18), (105, 10), (103, 7),
     (100, 7), (98, 10), (97, 16), (94, 17), (92, 21), (88, 22), (86, 20),
     (80, 13), (77, 8), (75, 12), (73, 16), (70, 20), (66, 25), (62, 25),
     (58, 26), (56, 27), (52, 28), (50, 29), (48, 30), (50, 26), (54, 26),
     (56, 26), (57, 25), (59, 23), (58, 22), (55, 17), (52, 15), (48, 14),
     (44, 13), (43, 12), (39, 21), (38, 24), (35, 28), (34, 31), (36, 36),
     (30, 36), (27, 37), (23, 36), (22, 39), (19, 42), (15, 44), (12, 45),
     (8, 44), (3, 43), (0, 40), (-2, 37), (-6, 36), (-9, 37)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (-1, 51)],
    [(130, 31), (132, 33), (134, 34), (137, 35), (139, 37), (141, 39), (142, 42),
     (144, 44), (141, 45), (140, 42), (138, 38), (136, 35), (133, 34)],
    [(114, -22), (114, -30), (115, -35), (120, -34), (124, -33), (129, -32),
     (132, -32), (135, -35), (137, -35), (140, -38), (145, -38), (150, -37),
     (153, -32), (153, -27), (150, -22), (146, -19), (142, -15), (142, -11),
     (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17),
     (118, -20)],
    [(167, -45), (170, -43), (174, -41), (176, -38), (178, -37), (175, -40),
     (173, -42), (169, -46)],
    [(95, 5), (98, 8), (100, 7), (102, 2), (104, -2), (106, -6), (110, -7),
     (114, -8), (119, -9), (122, -10), (126, -9), (131, -4), (136, -2),
     (141, -3), (141, -8), (136, -7), (131, -5), (126, -6), (120, -3),
     (114, -1), (108, 0), (103, 2), (99, 4)],
]


def project(lon, lat, box):
    x0, y0, x1, y1 = box
    x = x0 + (lon + 180.0) / 360.0 * (x1 - x0)
    y = y0 + (84.0 - lat) / 140.0 * (y1 - y0)
    return x, y


# ------------------------------------------------------------ scene painters
def paint_kyiv(d, x, y, w, h):
    """Dusk over Kyiv: half-mast flag, candles, dark skyline."""
    for i in range(h):
        t = i / max(h - 1, 1)
        d.line([(x, y + i), (x + w, y + i)],
               fill=(int(24 + 30 * t), int(32 + 30 * t), int(66 + 40 * t)))
    d.ellipse([x + w - 52, y + 12, x + w - 22, y + 42], fill=(232, 220, 180))
    d.rectangle([x, y + h - 58, x + w, y + h], fill=(16, 18, 30))
    for bx, bw, bh in [(0, 46, 34), (52, 34, 48), (92, 58, 26), (156, 40, 44),
                       (202, 52, 30), (260, 44, 40)]:
        d.rectangle([x + bx, y + h - 58 - bh, x + bx + bw, y + h - 58],
                    fill=(10, 12, 24))
    px = x + 34
    d.line([(px, y + 14), (px, y + h - 58)], fill=(200, 200, 200), width=3)
    d.rectangle([px + 2, y + 22, px + 58, y + 40], fill=(0, 91, 187))
    d.rectangle([px + 2, y + 40, px + 58, y + 58], fill=(255, 213, 0))
    d.line([(px + 2, y + 22), (px + 58, y + 22)], fill=(200, 200, 200), width=1)
    for cx in range(6):
        cxp = x + 150 + cx * 26
        d.rectangle([cxp, y + h - 34, cxp + 5, y + h - 12], fill=(240, 235, 220))
        d.ellipse([cxp - 1, y + h - 42, cxp + 6, y + h - 33],
                  fill=(255, 190, 60))


def paint_train(d, x, y, w, h):
    """Dawn: red armoured train crossing a plain below mountains."""
    for i in range(h):
        t = i / max(h - 1, 1)
        d.line([(x, y + i), (x + w, y + i)],
               fill=(int(250 - 60 * t), int(180 - 20 * t), int(110 + 60 * t)))
    d.ellipse([x + w - 70, y + 10, x + w - 26, y + 54], fill=(255, 236, 170))
    d.polygon([(x, y + h - 62), (x + 70, y + h - 108), (x + 130, y + h - 62)],
              fill=(96, 90, 110))
    d.polygon([(x + 110, y + h - 62), (x + 210, y + h - 116), (x + 300, y + h - 62)],
              fill=(78, 72, 94))
    d.rectangle([x, y + h - 62, x + w, y + h], fill=(58, 64, 52))
    d.rectangle([x + 12, y + h - 96, x + w - 12, y + h - 64], fill=(158, 22, 22))
    d.rectangle([x + 12, y + h - 96, x + w - 12, y + h - 88], fill=(120, 16, 16))
    for i in range(9):
        wx = x + 26 + i * 32
        d.rectangle([wx, y + h - 86, wx + 18, y + h - 72], fill=(255, 240, 190))
    d.line([(x, y + h - 8), (x + w, y + h - 8)], fill=(40, 40, 40), width=3)
    for tx in range(0, w, 26):
        d.line([(x + tx, y + h - 14), (x + tx + 12, y + h - 2)],
               fill=(40, 40, 40), width=2)


def paint_caracas(d, x, y, w, h):
    """Caracas: green Avila mountain, tricolour flag, crowd below."""
    for i in range(h):
        t = i / max(h - 1, 1)
        d.line([(x, y + i), (x + w, y + i)],
               fill=(int(120 + 60 * t), int(180 + 30 * t), int(235 - 20 * t)))
    d.polygon([(x, y + h - 52), (x + 110, y + h - 110), (x + 220, y + h - 52)],
              fill=(44, 110, 62))
    d.polygon([(x + 180, y + h - 52), (x + 280, y + h - 96), (x + w, y + h - 52)],
              fill=(34, 92, 52))
    px = x + w - 46
    d.line([(px, y + 12), (px, y + h - 52)], fill=(220, 220, 220), width=3)
    d.rectangle([px + 2, y + 18, px + 52, y + 30], fill=(252, 209, 22))
    d.rectangle([px + 2, y + 30, px + 52, y + 42], fill=(0, 56, 147))
    d.rectangle([px + 2, y + 42, px + 52, y + 54], fill=(207, 20, 43))
    for i in range(11):
        cx = x + 8 + i * 28
        cy = y + h - 30 - (i % 3) * 8
        d.ellipse([cx, cy - 9, cx + 16, cy + 7], fill=(52, 38, 28))
        d.pieslice([cx - 6, cy + 4, cx + 22, cy + 34], 180, 360,
                   fill=(70 + (i * 13) % 90, 60 + (i * 7) % 60, 50))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(40, 40, 44))


PAINTERS = {1: paint_kyiv, 2: paint_train, 3: paint_caracas}


# ------------------------------------------------------------------ draw
def draw():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- header band
    d.rectangle([0, 0, W, 88], fill=NAVY)
    d.rectangle([0, 88, W, 92], fill=GOLD)
    d.text((16, 12), "THE WORLD IN ONE DAY", font=font(FONT_B, 34), fill=(255, 255, 255))
    d.text((16, 52), "FRIDAY  ·  4 DECEMBER 2026", font=font(FONT_B, 19), fill=GOLD)
    right = "28 DATED STORIES  ·  6 CONTINENTS"
    d.text((W - 16 - d.textlength(right, font=font(FONT_B, 18)), 16),
           right, font=font(FONT_B, 18), fill=(255, 255, 255))
    right2 = "EVERY STORY FIRST REPORTED 4 DEC 2026"
    d.text((W - 16 - d.textlength(right2, font=font(FONT_R, 14)), 46),
           right2, font=font(FONT_R, 14), fill=(190, 200, 220))

    # ---- three illustrated leads
    lead_y, lead_h = 102, 206
    lead_w = (W - 2 * 16 - 2 * 10) // 3
    for i, (n, kicker, head, _lat, _lon) in enumerate(STORIES[:3]):
        x = 16 + i * (lead_w + 10)
        d.rounded_rectangle([x, lead_y, x + lead_w, lead_y + lead_h],
                            radius=6, outline=LINE, width=1, fill=CARD)
        sx, sy, sw, sh = x + 4, lead_y + 4, lead_w - 8, 108
        PAINTERS[n](d, sx, sy, sw, sh)
        d.rounded_rectangle([x, lead_y, x + lead_w, lead_y + lead_h],
                            radius=6, outline=LINE, width=1)
        d.text((x + 8, lead_y + 118), kicker, font=font(FONT_B, 12), fill=RED)
        lines = wrap(d, head, font(FONT_B, 16), lead_w - 16)
        yy = lead_y + 136
        for ln in lines[:2]:
            d.text((x + 8, yy), ln, font=font(FONT_B, 16), fill=INK)
            yy += 19
        cap = wrap(d, LEAD_CAPTIONS[n], font(FONT_R, 11), lead_w - 16)
        yy = lead_y + 176
        for ln in cap[:1]:
            d.text((x + 8, yy), ln, font=font(FONT_R, 11), fill=MUTE)
            yy += 13

    # ---- world map strip with numbered pins
    map_y0, map_y1 = 318, 516
    d.rounded_rectangle([16, map_y0, W - 16, map_y1], radius=6,
                        outline=LINE, width=1, fill=MAPSEA)
    d.text((28, map_y0 + 6), "WHERE IT HAPPENED — 28 STORIES, 6 CONTINENTS",
           font=font(FONT_B, 13), fill=NAVY)
    box = (24, map_y0 + 26, W - 24, map_y1 - 8)
    for poly in CONTINENTS:
        pts = [project(lon, lat, box) for lon, lat in poly]
        d.polygon(pts, fill=MAPLAND, outline=(70, 110, 70))
    f_pin = font(FONT_B, 10)
    for n, _k, _h, lat, lon in STORIES:
        px, py = project(lon, lat, box)
        r = 8
        d.ellipse([px - r, py - r, px + r, py + r], fill=RED,
                  outline=(255, 255, 255), width=1)
        label = str(n)
        tw = d.textlength(label, font=f_pin)
        d.text((px - tw / 2, py - 6), label, font=f_pin, fill=(255, 255, 255))

    # ---- story grid: 25 cards, 5 x 5
    grid = STORIES[3:]
    gx0, gy0 = 16, 526
    cw = (W - 2 * 16 - 4 * 8) // 5
    ch = 80
    for idx, (n, kicker, head, _lat, _lon) in enumerate(grid):
        r, c = divmod(idx, 5)
        x = gx0 + c * (cw + 8)
        y = gy0 + r * (ch + 8)
        d.rounded_rectangle([x, y, x + cw, y + ch], radius=5,
                            outline=LINE, width=1, fill=CARD)
        d.text((x + 7, y + 5), f"{n:02d}", font=font(FONT_B, 13), fill=RED)
        d.text((x + 34, y + 6), kicker, font=font(FONT_B, 10), fill=NAVY2)
        lines = wrap(d, head, font(FONT_B, 12), cw - 14)
        yy = y + 24
        for ln in lines[:3]:
            d.text((x + 7, yy), ln, font=font(FONT_B, 12), fill=INK)
            yy += 15

    # ---- footer
    fy = 962
    d.rectangle([0, fy, W, H], fill=NAVY)
    d.text((16, fy + 8),
           "All 28 stories happened or were first reported on Friday 4 December 2026.",
           font=font(FONT_B, 13), fill=(255, 255, 255))
    d.text((16, fy + 28),
           "Sources: Reuters · AP · BBC · Al Jazeera · NK News · Yonhap · AFP · Florida Today · Just Security · ESA",
           font=font(FONT_R, 11), fill=(190, 200, 220))
    d.text((16, fy + 44),
           "make.fun  ·  news-image-20261204  ·  The World in One Day — Friday 4 December 2026",
           font=font(FONT_R, 11), fill=GOLD)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} {os.path.getsize(out)} bytes")
    return out


if __name__ == "__main__":
    draw()
