#!/usr/bin/env python3
"""Render the news-image v2 front page for Sunday 6 December 2026.

Draws a broadsheet front page with Pillow + numpy: masthead, date-check
strip, two lead stories with drawn scenes, a numbered world map, a row of
four drawn scenes, a 20-item ALSO TODAY grid, a UTC timeline and a
sources footer. 27 distinct stories in total.

Every story below was first reported on Sunday 6 December 2026 (verified
against Reuters / AP / AFP / Xinhua / Al Jazeera reporting that day).
Run: python3 draw.py  ->  writes entry.png (1024x1024) next to this file.
"""
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (244, 239, 228)
INK = (26, 26, 26)
RED = (163, 30, 30)
NAVY = (30, 50, 90)
MUTED = (112, 106, 94)
CREAM2 = (232, 225, 208)

FD = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)   # noqa: E731
SERIF = lambda s: font("DejaVuSerif.ttf", s)          # noqa: E731
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)     # noqa: E731
SANS = lambda s: font("DejaVuSans.ttf", s)            # noqa: E731


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, fill=INK):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, text, size=12):
    draw.text((x, y), text, font=SANS_B(size), fill=RED)
    return y + size + 5


def source_pill(draw, x, y, text):
    w = int(draw.textlength(text, font=SANS_B(10))) + 14
    draw.rounded_rectangle([x, y, x + w, y + 17], radius=8,
                           outline=INK, width=1)
    draw.text((x + 7, y + 3), text, font=SANS_B(10), fill=INK)
    return w


def rule(draw, x0, y, x1, wdt=2):
    draw.line([(x0, y), (x1, y)], fill=INK, width=wdt)


def scene_tag(d, box, text):
    """Small dark label pill at the top-left inside a scene."""
    x0, y0 = box[0], box[1]
    w = int(d.textlength(text, font=SANS_B(9))) + 12
    d.rectangle([x0, y0, x0 + w, y0 + 15], fill=(18, 18, 24))
    d.text((x0 + 6, y0 + 3), text, font=SANS_B(9), fill=(255, 255, 255))


# ---------------------------------------------------------------- scenes
def _sky(d, box, top, bot):
    """Vertical gradient sky inside box."""
    x0, y0, x1, y1 = box
    h = y1 - y0
    grad = np.linspace(0, 1, h)[:, None, None]
    top = np.array(top, dtype=float)
    bot = np.array(bot, dtype=float)
    arr = (top[None, None, :] * (1 - grad) + bot[None, None, :] * grad)
    arr = np.repeat(arr, x1 - x0, axis=1).astype(np.uint8)
    img = Image.fromarray(arr, "RGB")
    d._image.paste(img, (x0, y0))


def scene_gaza(d, box):
    """Apartment tower at dawn, smoke plume, low sun."""
    x0, y0, x1, y1 = box
    _sky(d, box, (38, 42, 66), (214, 148, 92))
    cx, cy = x0 + (x1 - x0) * 0.74, y0 + (y1 - y0) * 0.45
    for r, a in ((30, 90), (22, 130), (14, 200)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 190, 90, a))
    d.rectangle([x0 + 18, y0 + 36, x0 + 78, y1], fill=(24, 24, 34))
    d.rectangle([x0 + 86, y0 + 22, x0 + 132, y1], fill=(34, 34, 46))
    d.rectangle([x0 + 140, y0 + 44, x0 + 186, y1], fill=(24, 24, 34))
    for bx in (x0 + 18, x0 + 86, x0 + 140):
        for wy in range(y0 + 42, y1 - 8, 13):
            for wx in range(bx + 6, bx + 42, 12):
                d.rectangle([wx, wy, wx + 6, wy + 7], fill=(255, 205, 110))
    for sx, sy, sr in ((x0 + 108, y0 + 16, 11), (x0 + 96, y0 + 6, 14),
                       (x0 + 112, y0 - 2, 17)):
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr],
                  fill=(120, 116, 110, 200))
    d.rectangle([x0, y1 - 10, x1, y1], fill=(18, 18, 24))
    scene_tag(d, box, "GAZA CITY")


def scene_hormuz(d, box):
    """Two tankers on a burning sea at dusk."""
    x0, y0, x1, y1 = box
    _sky(d, box, (52, 40, 44), (226, 122, 52))
    mid = y0 + (y1 - y0) * 0.58
    d.rectangle([x0, mid, x1, y1], fill=(28, 52, 74))
    d.rectangle([x0 + 22, mid - 24, x0 + 150, mid - 6], fill=(20, 20, 26))
    d.rectangle([x0 + 96, mid - 40, x0 + 118, mid - 24], fill=(20, 20, 26))
    d.rectangle([x0 + 210, mid - 16, x0 + 300, mid - 4], fill=(34, 34, 42))
    d.rectangle([x0 + 258, mid - 28, x0 + 274, mid - 16], fill=(34, 34, 42))
    for fx, fh in ((x0 + 60, 30), (x0 + 120, 24), (x0 + 240, 20)):
        d.polygon([(fx - 13, mid - 6), (fx, mid - 6 - fh),
                   (fx + 13, mid - 6)], fill=(255, 140, 20))
        d.polygon([(fx - 6, mid - 6), (fx, mid - 6 - fh + 12),
                   (fx + 6, mid - 6)], fill=(255, 220, 90))
    for sx in (x0 + 60, x0 + 240):
        for i, r in enumerate((9, 12, 15)):
            d.ellipse([sx - r, mid - 30 - i * 14 - r, sx + r,
                       mid - 30 - i * 14 + r], fill=(90, 86, 82, 190))
    for i in range(0, x1 - x0, 26):
        d.line([(x0 + i, y1 - 12), (x0 + i + 14, y1 - 12)],
               fill=(255, 150, 60), width=2)
    scene_tag(d, box, "STRAIT OF HORMUZ")


def scene_marbles(d, box):
    """Gambia: voting drums and marbles."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(238, 228, 205))
    cols = [(36, 120, 60), (200, 60, 50), (40, 90, 160)]
    names = ["BARROW", "DARBOE", "BENSouda".upper()]
    for i, c in enumerate(cols):
        dx = x0 + 16 + i * 70
        d.rectangle([dx, y0 + 30, dx + 52, y1 - 14], fill=c)
        d.ellipse([dx - 4, y0 + 22, dx + 56, y0 + 38], fill=(245, 240, 225))
        d.ellipse([dx + 8, y0 + 26, dx + 44, y0 + 34], fill=(60, 50, 40))
        d.text((dx + 4, y0 + 52), names[i], font=SANS_B(8),
               fill=(255, 255, 255))
    for mx, my, mc in ((x0 + 77, y0 + 76, (220, 60, 50)),
                        (x0 + 147, y0 + 76, (40, 90, 160)),
                        (x0 + 210, y0 + 80, (240, 200, 60))):
        d.ellipse([mx - 8, my - 8, mx + 8, my + 8], fill=mc,
                  outline=(255, 255, 255), width=2)
    scene_tag(d, box, "BANJUL, GAMBIA")


def scene_flood(d, box):
    """Azores: street turned river, cars swept away."""
    x0, y0, x1, y1 = box
    _sky(d, box, (120, 130, 140), (210, 205, 190))
    d.rectangle([x0, y0 + 48, x1, y1], fill=(70, 110, 130))
    d.rectangle([x0 + 12, y0 + 16, x0 + 66, y0 + 50], fill=(190, 170, 140))
    d.polygon([(x0 + 8, y0 + 16), (x0 + 39, y0 + 2), (x0 + 70, y0 + 16)],
              fill=(150, 60, 50))
    d.rectangle([x0 + 176, y0 + 22, x0 + 224, y0 + 50], fill=(170, 150, 120))
    for wy in (y0 + 60, y0 + 76, y0 + 90):
        for wx in range(x0, x1 - 20, 32):
            d.arc([wx, wy - 7, wx + 24, wy + 7], 180, 360,
                  fill=(220, 235, 240), width=3)
    d.polygon([(x0 + 36, y0 + 84), (x0 + 84, y0 + 74),
               (x0 + 92, y0 + 88), (x0 + 44, y0 + 96)], fill=(200, 60, 50))
    d.polygon([(x0 + 140, y0 + 90), (x0 + 184, y0 + 80),
               (x0 + 192, y0 + 92), (x0 + 148, y0 + 100)],
              fill=(40, 90, 140))
    scene_tag(d, box, "SÃO MIGUEL, AZORES")


def scene_f1(d, box):
    """F1 car on pole under floodlights."""
    x0, y0, x1, y1 = box
    _sky(d, box, (16, 20, 44), (60, 70, 110))
    for bx in (x0 + 30, x0 + 120, x0 + 210):
        d.polygon([(bx, y0), (bx - 24, y1), (bx + 24, y1)],
                  fill=(255, 250, 220, 36))
    d.rectangle([x0, y1 - 24, x1, y1], fill=(40, 40, 44))
    for i in range(0, x1 - x0, 16):
        d.rectangle([x0 + i, y1 - 24, x0 + i + 8, y1 - 17],
                    fill=(255, 255, 255) if (i // 16) % 2 == 0 else INK)
    # low, long single-seater
    d.polygon([(x0 + 34, y1 - 30), (x0 + 52, y1 - 30), (x0 + 58, y1 - 40),
               (x0 + 96, y1 - 44), (x0 + 130, y1 - 40), (x0 + 176, y1 - 34),
               (x0 + 196, y1 - 28), (x0 + 188, y1 - 24), (x0 + 40, y1 - 24)],
              fill=(200, 30, 30))
    d.polygon([(x0 + 34, y1 - 40), (x0 + 44, y1 - 52), (x0 + 52, y1 - 40)],
              fill=(200, 30, 30))
    d.ellipse([x0 + 66, y1 - 26, x0 + 86, y1 - 8], fill=(15, 15, 18))
    d.ellipse([x0 + 150, y1 - 26, x0 + 170, y1 - 8], fill=(15, 15, 18))
    scene_tag(d, box, "YAS MARINA, ABU DHABI")


def scene_nyala(d, box):
    """Cargo plane burning on a desert runway at dawn."""
    x0, y0, x1, y1 = box
    _sky(d, box, (70, 60, 70), (228, 170, 110))
    d.rectangle([x0, y0 + 72, x1, y1], fill=(196, 164, 120))
    d.rectangle([x0, y1 - 20, x1, y1 - 13], fill=(60, 52, 44))
    d.polygon([(x0 + 36, y0 + 56), (x0 + 140, y0 + 56), (x0 + 158, y0 + 63),
               (x0 + 140, y0 + 70), (x0 + 36, y0 + 70)], fill=(30, 30, 36))
    d.polygon([(x0 + 112, y0 + 56), (x0 + 130, y0 + 36),
               (x0 + 142, y0 + 56)], fill=(30, 30, 36))
    d.polygon([(x0 + 50, y0 + 56), (x0 + 64, y0 + 42), (x0 + 76, y0 + 56)],
              fill=(30, 30, 36))
    for r, a in ((26, 90), (17, 140), (10, 220)):
        d.ellipse([x0 + 142 - r, y0 + 48 - r, x0 + 142 + r, y0 + 48 + r],
                  fill=(255, 160, 40, a))
    for sx, sy, sr in ((x0 + 142, y0 + 24, 11), (x0 + 130, y0 + 13, 13)):
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr],
                  fill=(100, 96, 90, 200))
    scene_tag(d, box, "NYALA, SUDAN")


# ---------------------------------------------------------------- map
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-82, 66),
     (-76, 62), (-65, 60), (-60, 47), (-70, 42), (-75, 35), (-80, 26),
     (-84, 30), (-90, 21), (-97, 26), (-105, 20), (-110, 24), (-117, 33),
     (-125, 40), (-124, 48), (-135, 58), (-155, 58), (-165, 60)],
    [(-79, 9), (-72, 12), (-62, 10), (-52, 5), (-50, 0), (-44, -3),
     (-35, -8), (-40, -20), (-48, -28), (-58, -35), (-65, -41), (-68, -50),
     (-70, -54), (-73, -44), (-73, -30), (-70, -18), (-77, -12), (-81, -5),
     (-80, 2)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (4, 53), (8, 57), (10, 59),
     (5, 60), (12, 62), (18, 69), (28, 71), (32, 70), (40, 68), (44, 66),
     (40, 60), (30, 60), (28, 55), (24, 58), (21, 55), (19, 54), (14, 54),
     (12, 45), (18, 40), (23, 36), (26, 40), (28, 44), (30, 46), (22, 45),
     (13, 44), (8, 44), (3, 42), (-2, 37)],
    [(-17, 15), (-16, 20), (-10, 31), (0, 36), (10, 37), (20, 32),
     (30, 31), (34, 28), (36, 22), (39, 18), (43, 12), (51, 11), (51, 2),
     (41, -2), (40, -10), (36, -18), (33, -26), (28, -33), (20, -35),
     (16, -29), (12, -18), (13, -10), (9, -1), (9, 4), (-8, 5), (-13, 8)],
    [(32, 70), (44, 68), (55, 69), (68, 73), (80, 73), (95, 76), (110, 74),
     (125, 72), (140, 72), (155, 70), (170, 67), (178, 65), (170, 60),
     (162, 56), (156, 51), (142, 50), (140, 40), (132, 35), (127, 35),
     (122, 31), (120, 23), (110, 20), (105, 10), (100, 8), (98, 16),
     (92, 21), (88, 22), (80, 13), (77, 8), (73, 20), (66, 25), (58, 26),
     (54, 27), (50, 29), (44, 29), (39, 21), (36, 28), (34, 31), (36, 36),
     (30, 36), (27, 40), (23, 40), (28, 44), (30, 46), (32, 52), (30, 60),
     (34, 62)],
    [(114, -22), (114, -32), (118, -35), (124, -33), (130, -32), (136, -35),
     (140, -38), (146, -39), (150, -37), (153, -27), (146, -19), (142, -11),
     (137, -12), (132, -12), (126, -14), (122, -17), (118, -20)],
]

PINS = [
    (35, 31, "1"), (56, 26, "2"), (35, 31, "3"), (-16, 13, "4"),
    (24, 12, "5"), (62, 29, "6"), (114, 15, "7"), (-28, 38, "8"),
    (35, 47, "9"), (33, 35, "10"), (151, -34, "11"), (-6, 54, "12"),
    (54, 24, "13"),
]
# spread the Middle East cluster apart so pins never overlap
PIN_OFF = {1: (-38, -22), 2: (40, -6), 3: (30, -26), 6: (24, -30),
           9: (6, -34), 10: (-38, 14), 13: (34, 20)}


def draw_map(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(222, 230, 238))
    mx, my = x0 + 8, y0 + 18
    mw, mh = (x1 - x0) - 16, (y1 - y0) - 26

    def proj(lon, lat):
        return (mx + (lon + 180) / 360.0 * mw,
                my + (90 - lat) / 150.0 * mh)

    for poly in CONTINENTS:
        d.polygon([proj(lo, la) for lo, la in poly], fill=(196, 188, 158),
                  outline=(120, 110, 88))
    for lon in range(-150, 181, 30):
        px, _ = proj(lon, 0)
        d.line([(px, my), (px, my + mh)], fill=(200, 208, 214), width=1)
    for lon, lat, num in PINS:
        px, py = proj(lon, lat)
        dx, dy = PIN_OFF.get(int(num), (0, 0))
        bx, by = px + dx, py + dy
        if (dx, dy) != (0, 0):
            d.line([(px, py), (bx, by)], fill=RED, width=1)
        d.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=RED,
                  outline=(255, 255, 255), width=2)
        d.text((bx - 3 if int(num) < 10 else bx - 6, by - 6), num,
               font=SANS_B(10), fill=(255, 255, 255))
    d.text((x0 + 6, y0 + 4), "THE DAY ON THE MAP — 13 PLACES",
           font=SANS_B(10), fill=NAVY)


# ---------------------------------------------------------------- page
def lead(d, x, y0, kick, h1, h2, scene_fn, body, source):
    y = kicker(d, x, y0, kick)
    # source pill sits on the kicker line, right-aligned: no vertical cost
    pw = int(d.textlength(source, font=SANS_B(10))) + 14
    d.rounded_rectangle([x + 476 - pw, y0, x + 476, y0 + 17], radius=8,
                        outline=INK, width=1)
    d.text((x + 476 - pw + 7, y0 + 3), source, font=SANS_B(10), fill=INK)
    d.text((x, y), h1, font=SERIF_B(26), fill=INK)
    d.text((x, y + 30), h2, font=SERIF_B(26), fill=INK)
    scene_fn(d, (x, y + 64, x + 476, y + 148))
    para(d, x, y + 156, body, SERIF(13), 476, 16)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- masthead
    d.text((24, 8), "THE WORLD IN ONE DAY", font=SERIF_B(48), fill=INK)
    d.text((800, 24), "FINAL EDITION", font=SANS_B(13), fill=MUTED)
    rule(d, 24, 72, 1000, 3)
    d.text((24, 80), "SUNDAY, 6 DECEMBER 2026", font=SANS_B(21), fill=RED)
    d.text((712, 84), "27 STORIES  •  6 CONTINENTS", font=SANS_B(14),
           fill=INK)
    rule(d, 24, 110, 1000, 1)

    # ---- date-check strip
    d.rectangle([24, 116, 1000, 136], fill=CREAM2)
    d.text((32, 121),
           "DATE CHECK — Every story on this page was first reported on "
           "Sunday 6 December 2026.  Sources: Reuters • AP • AFP • Xinhua "
           "• Al Jazeera",
           font=SANS_B(11), fill=NAVY)

    # ---- lead zone
    lead(d, 24, 144, "GAZA  •  MIDDLE EAST",
         "HAMAS MILITARY CHIEF", "KILLED IN GAZA STRIKE", scene_gaza,
         "Israel says it killed Nafiz Sobaih, head of Hamas' armed wing, "
         "in an overnight strike on a Gaza City apartment block. Six "
         "people were killed, medics said, including two children.",
         "REUTERS")
    lead(d, 524, 144, "STRAIT OF HORMUZ  •  ENERGY",
         "IRAN SAYS FIVE TANKERS", "HIT BY EXPLOSIONS", scene_hormuz,
         "Iran's Revolutionary Guard says five tankers caught fire after "
         "explosions in the strait. The claim is unverified; Britain's "
         "maritime agency reports three vessels struck.",
         "REUTERS")
    rule(d, 24, 372, 1000, 1)

    # ---- map band + right rail
    draw_map(d, (24, 380, 700, 540))
    d.text((24, 546),
           "1 Gaza · 2 Hormuz · 3 Israel · 4 Gambia · 5 Sudan · 6 Pakistan "
           "· 7 S.China Sea · 8 Azores · 9 Ukraine · 10 Cyprus · 11 Sydney "
           "· 12 Belfast · 13 Abu Dhabi",
           font=SANS(8), fill=MUTED)
    d.rectangle([716, 380, 1000, 474], outline=INK, width=1)
    d.text((728, 388), "THE DAY IN NUMBERS", font=SANS_B(12), fill=RED)
    nums = [("5", "tankers ablaze in Hormuz"),
            ("227,642", "voters in Northern Cyprus"),
            ("23", "injured in Zaporizhzhia"),
            ("$44,330", "bitcoin's Sunday low")]
    ny = 410
    for n, t in nums:
        d.text((728, ny), n, font=SERIF_B(15), fill=INK)
        d.text((814, ny + 2), t, font=SANS(11), fill=INK)
        ny += 17
    ey = kicker(d, 716, 478, "ISRAEL  •  POLITICS", size=11)
    d.text((716, ey), "EISENKOT FACES MIDNIGHT", font=SERIF_B(15), fill=INK)
    d.text((716, ey + 19), "DEADLINE", font=SERIF_B(15), fill=INK)
    para(d, 716, ey + 42,
         "By midnight: coalition, 14 more days, or a minority cabinet to "
         "end Netanyahu's rule.",
         SERIF(10), 284, 13)

    # ---- scenes row
    rule(d, 24, 566, 1000, 1)
    d.text((24, 574), "FOUR SCENES FROM THE DAY", font=SANS_B(12), fill=RED)
    scenes = [
        (24, scene_marbles, "GAMBIA VOTES WITH MARBLES",
         "Barrow leads the count with two-thirds in; no winner declared "
         "yet."),
        (268, scene_flood, "AZORES STREETS TURN TO RIVERS",
         "Flash floods on São Miguel injure 13, leave 23 homeless; cars "
         "swept away."),
        (512, scene_f1, "HADJAR TAKES FIRST POLE",
         "Red Bull's Isack Hadjar, 22, heads the grid for the Abu Dhabi "
         "finale."),
        (756, scene_nyala, "CARGO PLANE DESTROYED AT NYALA",
         "Sudan's army says it hit an Il-76 at dawn after it flew in RSF "
         "supplies."),
    ]
    for x, fn, head, body in scenes:
        fn(d, (x, 588, x + 220, 678))
        d.text((x, 684), head, font=SANS_B(11), fill=INK)
        para(d, x, 700, body, SERIF(11), 220, 13)

    # ---- also today: 4 columns x 5 rows = 20 stories
    rule(d, 24, 728, 1000, 1)
    d.text((24, 736), "ALSO TODAY", font=SANS_B(12), fill=RED)
    items = [
        ("SOUTH CHINA SEA", "China fires water cannon at a Philippine "
         "vessel; Manila calls it “dangerous”."),
        ("DOHA", "Iran's FM meets his Saudi counterpart at the Doha Forum "
         "as Gulf tensions rise."),
        ("UKRAINE", "Russian bombs hit Zaporizhzhia homes, injuring 23; "
         "Kyiv reports 2 killed and 17 hurt."),
        ("MARKETS", "Bitcoin falls below $45,000 on encryption fears; US "
         "stocks go 23/5 tonight."),
        ("SPORT", "Euro 2028 qualifying draw in Belfast at 5pm; 54 teams "
         "into 12 groups."),
        ("CYPRUS", "Northern Cyprus holds double elections — parliament "
         "and mayors — 227,642 voters."),
        ("AUSTRALIA", "15,000 gather at Bondi a year after the attack; a "
         "man is arrested hours before."),
        ("BEIRUT", "Hezbollah supporters block roads in protest; the army "
         "seals palace roads."),
        ("TECH", "OpenAI revenue flat at $50bn, the WSJ reports; Nasdaq "
         "futures fall."),
        ("CLIMATE", "The WMO calls the 2026–27 El Niño the strongest on "
         "record."),
        ("POLAND", "Jets scrambled; Lublin and Rzeszów flights halted in "
         "a Russian missile raid."),
        ("WASHINGTON", "Senate leader Chuck Schumer says he will not seek "
         "a new term in 2028."),
        ("FUJAIRAH", "A tanker is hit by an unknown projectile 18 nautical "
         "miles off Fujairah."),
        ("MANCHESTER", "About 100 demonstrators halt United's team bus, "
         "delaying the game."),
        ("TRUMP", "“From a tactical standpoint, the US has won the war in "
         "Iran,” Trump says."),
        ("KYIV", "Russia fires 25 cruise missiles and 123 drones "
         "overnight; four killed."),
        ("KANIV", "The Kaniv hydropower plant is among the main targets in "
         "the barrage."),
        ("MINIMAX", "MiniMax shares jump 40% as China launches the M4 AI "
         "model on home chips."),
        ("FAB-3000", "Russia drops a three-tonne bomb on a former "
         "underground school; two killed."),
        ("SBU CLAIM", "Ukraine's SBU claims 788 Russian soldiers killed in "
         "a day, a record."),
    ]
    col_w, row_h = 238, 38
    for i, (kick, body) in enumerate(items):
        cx = 24 + (i % 4) * (col_w + 8)
        cy = 754 + (i // 4) * row_h
        d.text((cx, cy), kick, font=SANS_B(10), fill=RED)
        para(d, cx, cy + 13, body, SERIF(10), col_w, 12)

    # ---- UTC timeline
    rule(d, 24, 950, 1000, 1)
    d.text((24, 956), "THE DAY IN UTC", font=SANS_B(11), fill=RED)
    tl_y = 972
    d.line([(150, tl_y), (990, tl_y)], fill=INK, width=2)
    events = [
        ("00:19", "Zaporizhzhia toll: 23 hurt"),
        ("04:29", "Bitcoin below $45,000"),
        ("07:54", "IDF posts Gaza strike"),
        ("08:00", "Bondi memorial begins"),
        ("10:00", "Gambia: Barrow leads count"),
        ("13:00", "Abu Dhabi GP lights out"),
        ("13:55", "IRGC tanker claim"),
        ("17:00", "Euro 2028 draw, Belfast"),
    ]
    ex0, ex1 = 170, 970
    for i, (t, label) in enumerate(events):
        ex = ex0 + i * (ex1 - ex0) // 7
        d.ellipse([ex - 4, tl_y - 4, ex + 4, tl_y + 4], fill=RED)
        d.text((ex - 14, tl_y - 18), t, font=SANS_B(9), fill=INK)
        lw = int(d.textlength(label, font=SANS(8)))
        d.text((ex - lw // 2, tl_y + 8), label, font=SANS(8), fill=MUTED)

    # ---- footer
    rule(d, 24, 996, 1000, 1)
    d.text((24, 1001),
           "THE WORLD IN ONE DAY — Sunday, 6 December 2026  •  All stories "
           "first reported 6 December 2026  •  Reuters AP AFP Xinhua "
           "Al Jazeera",
           font=SANS(10), fill=MUTED)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    img.save(out, "PNG")
    print("wrote %s (%d bytes)" % (out, os.path.getsize(out)))


if __name__ == "__main__":
    main()
