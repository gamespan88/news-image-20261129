#!/usr/bin/env python3
"""THE WORLD IN ONE DAY — Sunday 29 November 2026 (v5).
Tall saturated scenes, parliament + arc + seat bands hero.
Every figure verified against named sources (see README)."""
import math
from PIL import Image, ImageDraw, ImageFont

SS = 2
W = H = 1024
img = Image.new('RGB', (W * SS, H * SS), (247, 243, 233))
d = ImageDraw.Draw(img, 'RGBA')

FD = '/usr/share/fonts/truetype/dejavu/'
def F(name, size):
    return ImageFont.truetype(FD + name, int(size * SS))
SERIF = 'DejaVuSerif.ttf'; SERIFB = 'DejaVuSerif-Bold.ttf'
SANS = 'DejaVuSans.ttf'; SANSB = 'DejaVuSans-Bold.ttf'

INK = (26, 26, 26); NAVY = (16, 42, 74); RED = (178, 34, 40); PAPER = (247, 243, 233)
GREY = (110, 102, 88); LINE = (198, 188, 164); GOLD = (176, 132, 30)
GREEN = (22, 110, 60); AMBER = (196, 120, 20)

def S(v): return v * SS
def text(x, y, s, font, fill=INK, anchor='la'):
    d.text((S(x), S(y)), s, font=font, fill=fill, anchor=anchor)
def tw(s, font):
    return d.textlength(s, font=font) / SS
def rect(x, y, w, h, fill=None, outline=None, width=1):
    d.rectangle([S(x), S(y), S(x + w), S(y + h)], fill=fill, outline=outline, width=S(width))
def line(x0, y0, x1, y1, fill=INK, width=1):
    d.line([S(x0), S(y0), S(x1), S(y1)], fill=fill, width=S(width))
def ellipse(x, y, w, h, fill=None, outline=None, width=1):
    d.ellipse([S(x), S(y), S(x + w), S(y + h)], fill=fill, outline=outline, width=S(width))
def poly(pts, fill=None, outline=None):
    d.polygon([(S(x), S(y)) for x, y in pts], fill=fill, outline=outline)
def pieslice(cx, cy, r, a0, a1, fill):
    d.pieslice([S(cx - r), S(cy - r), S(cx + r), S(cy + r)], a0, a1, fill=fill)
def wrap(s, font, maxw):
    words, lines, cur = s.split(), [], ''
    for w_ in words:
        t = (cur + ' ' + w_).strip()
        if tw(t, font) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines
def block(x, y, s, font, maxw, lh, fill=INK, maxlines=3):
    lines = wrap(s, font, maxw)
    if len(lines) > maxlines:
        print(f'AUDIT-OVERFLOW at ({x},{y}): {len(lines)} lines > {maxlines}: {s[:60]}')
    for i, ln in enumerate(lines[:maxlines]):
        text(x, y + i * lh, ln, font, fill)
    return len(lines[:maxlines])
def chip(x, y, label, fill):
    w_ = tw(label, F(SANSB, 7.5)) + 10
    rect(x, y, w_, 13, fill=fill)
    text(x + w_ / 2, y + 2.5, label, F(SANSB, 7.5), (255, 255, 255), 'ma')
    return w_

# ---------------- header ----------------
text(14, 12, 'THE WORLD IN ONE DAY', F(SANSB, 10.5), NAVY)
text(1010, 12, '54 STORIES · 13 REGIONS · 13 DRAWN SCENES · ALL HAPPENED OR FIRST REPORTED SUN 29 NOV 2026', F(SANSB, 8.5), GREY, 'ra')
text(512, 24, 'Sunday 29 November 2026', F(SERIFB, 47), INK, 'ma')
rect(0, 80, 1024, 24, fill=RED)
text(512, 86, 'Spain swings right · Iran claims two tankers mined in Hormuz · Zelensky offers a front-line ceasefire', F(SANSB, 11.5), (255, 255, 255), 'ma')
text(14, 110, 'SUNDAY IN UTC', F(SANSB, 8), RED)
tl = [('11:00', 'Swiss polls shut'), ('15:47', 'Cygnus launch'), ('19:00', 'Spain polls shut'), ('21:21', 'Shenzhou lands'), ('about 22:00', 'Italy win Davis Cup'), ('22:00', 'Ecuador polls shut')]
tx = 96
for t_, lab in tl:
    text(tx, 110, t_, F(SANSB, 8.5), NAVY)
    text(tx + tw(t_, F(SANSB, 8.5)) + 4, 110, lab, F(SANS, 8.5), INK)
    tx += tw(t_ + ' ' + lab, F(SANS, 8.5)) + 26

# ---------------- hero: building + arc gauge + seat bands ----------------
HX, HY, HW, HH = 14, 126, 656, 192
rect(HX, HY, HW, HH, fill=(243, 238, 222), outline=NAVY, width=2)
text(HX + 10, HY + 8, 'MADRID · EUROPE · ELECTION', F(SANSB, 8.5), RED)
chip(HX + HW - 62, HY + 6, 'OFFICIAL', NAVY)
# parliament building, compact
BX0, BY0 = HX + 16, HY + 40
STONE = (216, 206, 182); STONE_D = (186, 174, 146); ROOF = (148, 138, 116)
pieslice(BX0 + 82, BY0 + 20, 27, 180, 360, ROOF)
rect(BX0 + 80, BY0 - 10, 5, 7, fill=ROOF)
rect(BX0 + 78, BY0 - 14, 9, 4, fill=(198, 40, 44))
rect(BX0 + 78, BY0 - 12.5, 9, 1.8, fill=(240, 200, 60))
poly([(BX0 + 14, BY0 + 27), (BX0 + 150, BY0 + 27), (BX0 + 82, BY0 + 11)], fill=ROOF)
rect(BX0 + 11, BY0 + 27, 142, 6, fill=STONE_D)
for i in range(5):
    cx0 = BX0 + 21 + i * 23
    rect(cx0, BY0 + 33, 8, 36, fill=STONE)
    rect(cx0 - 1, BY0 + 33, 10, 2.5, fill=STONE_D)
    rect(cx0 - 1, BY0 + 66.5, 10, 2.5, fill=STONE_D)
for i in range(4):
    rect(BX0 + 34 + i * 23, BY0 + 42, 7, 16, fill=(90, 96, 108))
rect(BX0 + 74, BY0 + 39, 16, 30, fill=(110, 96, 74))
rect(BX0 + 7, BY0 + 69, 150, 4, fill=STONE_D)
rect(BX0 + 3, BY0 + 73, 158, 4, fill=STONE)
rect(BX0 - 1, BY0 + 77, 166, 4, fill=STONE_D)
text(BX0 + 82, BY0 + 86, 'CONGRESO DE LOS DIPUTADOS', F(SANSB, 6), GREY, 'ma')
text(BX0 + 82, BY0 + 96, 'Turnout 79.5% — highest since 1982', F(SANS, 8), INK, 'ma')
# arc gauge: seat semicircle
ACX, ACY = HX + 252, HY + 116
for r in [58, 44]:
    a = 180.0
    for seats, col in [(134, (37, 84, 160)), (116, (198, 32, 44)), (52, (90, 160, 60)), (48, (150, 144, 128))]:
        sweep = seats / 350.0 * 180.0
        pieslice(ACX, ACY, r, a, a + sweep, col)
        a += sweep
ellipse(ACX - 19, ACY - 19, 38, 38, fill=(243, 238, 222))
text(ACX, ACY - 13, '186', F(SERIFB, 15), NAVY, 'ma')
text(ACX, ACY + 4, 'of 350 seats', F(SANS, 6.5), GREY, 'ma')
# right column: headline + bands + why
RX = HX + 330
block(RX, HY + 24, "Spain's right wins 186 of 350 seats; Sánchez concedes", F(SERIFB, 19), 312, 22, INK, 2)
text(RX, HY + 74, 'SEATS · 99.7% COUNTED · INTERIOR MINISTRY · RTVE · REUTERS', F(SANSB, 6.8), GREY)
SC = 312 / 350.0
rect(RX, HY + 86, 134 * SC, 16, fill=(37, 84, 160))
text(RX + 5, HY + 90, 'PP 132 + UPN 2', F(SANSB, 8), (255, 255, 255))
rect(RX + 134 * SC, HY + 86, 52 * SC, 16, fill=(90, 160, 60))
text(RX + 134 * SC + 4, HY + 90, 'VOX 52', F(SANSB, 8), (255, 255, 255))
text(RX + 186 * SC + 6, HY + 85, '186', F(SERIFB, 14), NAVY)
line(RX + 176 * SC, HY + 84, RX + 176 * SC, HY + 124, RED, 2)
text(RX + 176 * SC + 4, HY + 125, 'majority 176', F(SANS, 7), RED)
rect(RX, HY + 106, 116 * SC, 16, fill=(198, 32, 44))
text(RX + 5, HY + 110, 'PSOE 116', F(SANSB, 8), (255, 255, 255))
rect(RX + 116 * SC, HY + 106, 48 * SC, 16, fill=(150, 144, 128))
text(RX + 116 * SC + 4, HY + 110, 'OTH 48', F(SANSB, 8), (255, 255, 255))
text(RX, HY + 140, 'WHY IT MATTERS', F(SANSB, 8), RED)
block(RX, HY + 151, "Ends Sánchez's 8 years in power. Congress meets 23 Dec.", F(SANS, 9), 312, 11.5, INK, 2)
for i, (lab, val) in enumerate([('PP + VOX', '186'), ('MAJORITY', '176'), ('MARGIN', '+10')]):
    cx0 = HX + 352 + i * 100
    rect(cx0, HY + 168, 94, 20, fill=(238, 233, 216), outline=LINE, width=1)
    text(cx0 + 6, HY + 174, lab, F(SANSB, 6.5), GREY)
    text(cx0 + 88, HY + 171, val, F(SERIFB, 12), NAVY, 'ra')

# ---------------- map ----------------
MX, MY, MW, MH = 682, 126, 328, 192
rect(MX, MY, MW, MH, fill=(238, 233, 216), outline=LINE, width=1)
text(MX + 8, MY + 7, 'WHERE IT HAPPENED', F(SANSB, 9), NAVY)
text(MX + MW - 8, MY + 8, 'pins = picture numbers', F(SANS, 7.5), GREY, 'ra')
def LL(lon, lat):
    return (MX + 10 + (lon + 168) / 336.0 * (MW - 20), MY + 26 + (76 - lat) / 128.0 * 108)
LAND = (206, 196, 168)
poly([LL(-165, 68), LL(-140, 70), LL(-125, 72), LL(-110, 68), LL(-95, 80), LL(-85, 70), LL(-80, 73), LL(-78, 62), LL(-85, 55), LL(-95, 50), LL(-100, 48), LL(-118, 34), LL(-105, 22), LL(-95, 18), LL(-85, 12), LL(-80, 8), LL(-105, 38), LL(-122, 48), LL(-150, 60)], fill=LAND)
poly([LL(-80, 8), LL(-70, 11), LL(-60, 8), LL(-50, 0), LL(-44, -3), LL(-35, -8), LL(-40, -20), LL(-48, -26), LL(-58, -34), LL(-65, -41), LL(-70, -50), LL(-74, -52), LL(-73, -40), LL(-70, -20), LL(-70, -15), LL(-77, -10), LL(-80, -4)], fill=LAND)
poly([LL(-10, 36), LL(0, 35), LL(10, 37), LL(20, 32), LL(30, 31), LL(35, 28), LL(42, 15), LL(48, 12), LL(43, 12), LL(38, 20), LL(33, 12), LL(28, 15), LL(22, 15), LL(15, 12), LL(10, 6), LL(-5, 5), LL(-13, 8), LL(-17, 15), LL(-15, 25), LL(-10, 31)], fill=LAND)
poly([LL(-9, 43), LL(-2, 48), LL(0, 46), LL(3, 43), LL(8, 44), LL(10, 44), LL(13, 45), LL(18, 40), LL(22, 37), LL(26, 38), LL(30, 36), LL(36, 36), LL(42, 38), LL(48, 40), LL(55, 42), LL(60, 42), LL(70, 45), LL(80, 44), LL(90, 42), LL(100, 40), LL(110, 38), LL(122, 38), LL(128, 34), LL(130, 33), LL(122, 30), LL(122, 25), LL(115, 22), LL(108, 18), LL(106, 9), LL(103, 2), LL(100, 6), LL(98, 12), LL(92, 16), LL(90, 22), LL(86, 20), LL(80, 15), LL(77, 8), LL(72, 20), LL(66, 25), LL(58, 26), LL(52, 28), LL(48, 30), LL(44, 29), LL(36, 33), LL(30, 36), LL(26, 39), LL(20, 40), LL(15, 44), LL(8, 47), LL(2, 49), LL(-2, 50), LL(-5, 48), LL(-2, 44), LL(0, 44), LL(-9, 44)], fill=LAND)
poly([LL(-5, 50), LL(0, 53), LL(2, 57), LL(5, 58), LL(10, 59), LL(18, 56), LL(21, 55), LL(24, 58), LL(30, 60), LL(30, 65), LL(40, 64), LL(50, 66), LL(60, 69), LL(75, 72), LL(90, 75), LL(105, 77), LL(120, 73), LL(135, 72), LL(150, 70), LL(165, 68), LL(178, 66), LL(178, 64), LL(160, 62), LL(150, 60), LL(140, 55), LL(135, 48), LL(128, 45), LL(122, 42), LL(110, 42), LL(100, 44), LL(90, 46), LL(80, 46), LL(70, 47), LL(60, 44), LL(50, 42), LL(42, 40), LL(36, 37), LL(28, 41), LL(20, 45), LL(12, 46), LL(5, 50), LL(0, 50)], fill=LAND)
for (cx_, cy_), (rx, ry) in [(LL(113, 7), (18, 14)), (LL(123, -2), (20, 10)), (LL(134, -25), (30, 16)), (LL(167, -45), (14, 9))]:
    ellipse(cx_ - rx, cy_ - ry, rx * 2, ry * 2, fill=LAND)
for lab, lon, lat in [('NORTH AMERICA', -102, 57), ('SOUTH AMERICA', -61, -24), ('EUROPE', 16, 53), ('AFRICA', 20, 4), ('ASIA', 96, 50), ('OCEANIA', 141, -29)]:
    lx, ly = LL(lon, lat)
    text(lx, ly, lab, F(SANSB, 6.5), (168, 160, 138), 'ma')
PINS = [(1, -3.7, 40.4), (2, 56.3, 26.6), (3, 30.5, 50.4), (4, 106.0, 42.0), (5, 7.4, 46.9), (6, 35.2, 31.8), (7, 69.5, 29.0), (8, 28.5, 12.5), (9, 24.8, 35.3), (10, 90.4, 23.7), (11, 11.3, 44.5), (12, -78.5, -0.2), (13, -80.2, 28.6)]
for n, lon, lat in PINS:
    px, py = LL(lon, lat)
    if n == 5: px, py = LL(5.0, 49.0)
    r = 7 if n < 10 else 8
    ellipse(px - r, py - r, r * 2, r * 2, fill=RED, outline=(255, 255, 255), width=1)
    text(px, py - 5.5, str(n), F(SANSB, 8 if n < 10 else 7.5), (255, 255, 255), 'ma')
text(MX + 8, MY + MH - 26, '1 Madrid  2 Hormuz  3 Kyiv  4 Inner Mongolia  5 Bern  6 Jerusalem  7 Kohlu  8 West Kordofan  9 Crete', F(SANS, 8), INK)
text(MX + 8, MY + MH - 14, '10 Shariatpur  11 Bologna  12 Quito  13 Cape Canaveral', F(SANS, 8), INK)

# ---------------- KPI strip (slim) ----------------
KY = 324
KPIS = [('186', 'of 350 seats', 186 / 350), ('101 / 140', 'drones downed', 101 / 140), ('~1,700', 'reach Crete in 48h', 1700 / 2500), ('54.3%', 'Swiss yes arms', 0.543), ('189 days', 'in orbit', 189 / 365), ('4th', 'straight Davis Cup', 1.0)]
KW = 996 / 6
for i, (big, small, frac) in enumerate(KPIS):
    kx = 14 + i * KW
    if i: line(kx - 8, KY + 1, kx - 8, KY + 27, LINE, 1)
    text(kx, KY, big, F(SERIFB, 15), NAVY)
    rect(kx, KY + 21, KW - 20, 3, fill=(226, 218, 196))
    rect(kx, KY + 21, (KW - 20) * frac, 3, fill=RED)
    text(kx, KY + 27, small, F(SANS, 7), GREY)

# ---------------- saturated pictorial scenes ----------------
def scene_box(x, y, w, h, top, bottom):
    for i in range(int(h)):
        t = i / max(1, h - 1)
        col = tuple(int(top[c] + (bottom[c] - top[c]) * t) for c in range(3))
        line(x, y + i, x + w, y + i, col, 1)

def draw_tanker(x, y, w, h):
    scene_box(x, y, w, h, (146, 182, 208), (62, 112, 152))
    ellipse(x + w - 26, y + 4, 14, 14, fill=(246, 200, 92))
    poly([(x, y + h - 16), (x + 28, y + 8), (x + 48, y + h - 16)], fill=(110, 92, 70))
    poly([(x + 9, y + h - 16), (x + 28, y + 8), (x + 48, y + h - 16)], fill=(130, 110, 86))
    for i in range(5):
        line(x + 3, y + h - 14 + i * 3, x + w - 3, y + h - 14 + i * 3, (52, 96, 130), 1)
    hx0, hy = x + w * 0.3, y + h - 22
    poly([(hx0, hy), (hx0 + w * 0.46, hy), (hx0 + w * 0.41, hy + 9), (hx0 + 5, hy + 9)], fill=(32, 36, 44))
    rect(hx0 + 5, hy - 7, w * 0.37, 7, fill=(164, 52, 40))
    for i in range(4):
        rect(hx0 + 8 + i * (w * 0.09), hy - 13, w * 0.075, 6, fill=[(52, 96, 156), (204, 156, 44), (74, 138, 74), (168, 74, 128)][i])
    rect(hx0 + w * 0.39, hy - 15, 7, 8, fill=(236, 234, 226))
    for r in range(3):
        ellipse(hx0 + w * 0.39 + r * 5, hy - 22 - r * 4, 10 - r * 1.5, 7 - r, fill=(88, 86, 84))
    poly([(hx0 - 2, hy + 9), (hx0 + 16, hy + 9), (hx0 - 2, hy + 12)], fill=(232, 238, 242))
    for mx_ in (x + w * 0.15, x + w * 0.87):
        ellipse(mx_ - 4.5, y + h - 12, 9, 9, fill=(24, 24, 28))
        line(mx_, y + h - 7.5, mx_ - 5.5, y + h - 13, (24, 24, 28), 1)
        line(mx_, y + h - 7.5, mx_ + 5.5, y + h - 2, (24, 24, 28), 1)

def draw_kyiv(x, y, w, h):
    scene_box(x, y, w, h, (14, 20, 44), (44, 52, 84))
    poly([(x + 24, y + h), (x + 50, y + 10), (x + 62, y + h)], fill=(206, 208, 186))
    poly([(x + w - 64, y + h), (x + w - 50, y + 12), (x + w - 22, y + h)], fill=(196, 198, 176))
    xs = x + 4
    while xs < x + w - 10:
        bh = 13 + (int(xs * 7) % 19)
        rect(xs, y + h - bh, 9, bh, fill=(9, 12, 22))
        if int(xs) % 3 == 0: rect(xs + 3, y + h - bh + 4, 2.5, 3.5, fill=(252, 214, 110))
        xs += 11
    for dx_, dy_ in [(0.34, 0.3), (0.55, 0.2), (0.72, 0.36)]:
        cx_, cy_ = x + w * dx_, y + h * dy_
        rect(cx_ - 3, cy_ - 1, 6, 2, fill=(244, 244, 244))
        line(cx_ - 4.5, cy_, cx_ + 4.5, cy_, (244, 244, 244), 1)

def draw_capsule(x, y, w, h):
    scene_box(x, y, w, h, (116, 162, 204), (206, 218, 196))
    poly([(x, y + h - 15), (x + w * 0.3, y + h - 26), (x + w * 0.56, y + h - 15)], fill=(176, 182, 154))
    rect(x, y + h - 11, w, 11, fill=(158, 146, 98))
    for gx in range(int(x + 4), int(x + w - 4), 12):
        line(gx, y + h - 11, gx + 2, y + h - 16, (106, 116, 60), 1)
    cx_, cy_ = x + w * 0.5, y + h * 0.62
    poly([(cx_ - 11, cy_ + 9), (cx_ + 11, cy_ + 9), (cx_ + 5.5, cy_ - 8), (cx_ - 5.5, cy_ - 8)], fill=(208, 212, 216))
    rect(cx_ - 5.5, cy_ - 3, 11, 3.5, fill=(198, 34, 40))
    for i, col in enumerate([(198, 34, 40), (244, 244, 244), (198, 34, 40), (244, 244, 244), (198, 34, 40)]):
        pieslice(cx_, cy_ - 10, 22, 180 + i * 36, 180 + (i + 1) * 36, col)
    for sx_ in (-15, 0, 15):
        line(cx_ + sx_, cy_ - 11, cx_ + (5.5 if sx_ > 0 else -5.5 if sx_ < 0 else 0), cy_ - 8, (80, 80, 80), 1)
    ellipse(cx_ - 13, cy_ + 10, 26, 4, fill=(140, 128, 88))

def draw_ballot(x, y, w, h):
    scene_box(x, y, w, h, (242, 236, 216), (222, 208, 176))
    line(x + w * 0.14, y + 5, x + w * 0.14, y + h - 18, (110, 100, 84), 2)
    poly([(x + w * 0.14, y + 5), (x + w * 0.36, y + 10), (x + w * 0.14, y + 16)], fill=(206, 32, 38))
    bx, by = x + w * 0.42, y + h - 28
    poly([(bx, by), (bx + w * 0.34, by), (bx + w * 0.3, by + 19), (bx + 3, by + 19)], fill=(188, 36, 40))
    poly([(bx, by), (bx + w * 0.34, by), (bx + w * 0.32, by + 6), (bx + 2, by + 6)], fill=(208, 62, 64))
    rect(bx + 4, by - 2.5, w * 0.27, 4, fill=(110, 22, 26))
    rect(bx + w * 0.11, by - 18, w * 0.13, 14, fill=(252, 252, 248), outline=(168, 162, 138), width=1)
    line(bx + w * 0.135, by - 13, bx + w * 0.16, by - 7, GREEN, 2)
    line(bx + w * 0.16, by - 7, bx + w * 0.215, by - 15, GREEN, 2)
    ellipse(x + w * 0.82, y + h - 20, 13, 13, outline=(102, 96, 84), width=2)
    ellipse(x + w * 0.82 + 4, y + h - 16, 5, 5, outline=(102, 96, 84), width=1)

def draw_shield(x, y, w, h):
    scene_box(x, y, w, h, (188, 202, 216), (152, 164, 176))
    xs = x + 4
    while xs < x + w - 10:
        bh = 12 + (int(xs * 5) % 16)
        rect(xs, y + h - bh, 10, bh, fill=(130, 140, 150))
        rect(xs + 3, y + h - bh + 4, 2.5, 3.5, fill=(232, 236, 240))
        xs += 13
    rect(x, y + h - 6, w, 6, fill=(138, 146, 152))
    cx_, cy_ = x + w / 2, y + h / 2
    poly([(cx_ - 14, cy_ - 15), (cx_ + 14, cy_ - 15), (cx_ + 14, cy_ + 1), (cx_, cy_ + 16), (cx_ - 14, cy_ + 1)], fill=(44, 88, 152))
    poly([(cx_ - 10.5, cy_ - 11.5), (cx_ + 10.5, cy_ - 11.5), (cx_ + 10.5, cy_ + 0.5), (cx_, cy_ + 12), (cx_ - 10.5, cy_ + 0.5)], fill=(242, 242, 246))
    poly([(cx_, cy_ - 8), (cx_ + 2.4, cy_ - 2), (cx_ + 8.4, cy_ - 2), (cx_ + 3.6, cy_ + 2), (cx_ + 5.5, cy_ + 8), (cx_, cy_ + 4.2), (cx_ - 5.5, cy_ + 8), (cx_ - 3.6, cy_ + 2), (cx_ - 8.4, cy_ - 2), (cx_ - 2.4, cy_ - 2)], fill=GOLD)

def draw_trucks(x, y, w, h):
    scene_box(x, y, w, h, (220, 200, 168), (182, 152, 108))
    poly([(x, y + h), (x + w * 0.3, y + 7), (x + w * 0.56, y + h)], fill=(142, 120, 86))
    poly([(x + 10, y + h), (x + w * 0.3, y + 7), (x + w * 0.5, y + h)], fill=(158, 136, 100))
    poly([(x + w * 0.44, y + h), (x + w * 0.74, y + 4), (x + w, y + h)], fill=(124, 102, 72))
    rect(x, y + h - 9, w, 9, fill=(166, 134, 90))
    line(x, y + h - 4.5, x + w, y + h - 4.5, (144, 112, 74), 1)
    for tx0 in (x + w * 0.13, x + w * 0.55):
        rect(tx0, y + h - 25, 28, 14, fill=(88, 80, 70))
        rect(tx0 + 2, y + h - 22, 11, 6, fill=(156, 168, 176))
        poly([(tx0 + 28, y + h - 25), (tx0 + 38, y + h - 17), (tx0 + 38, y + h - 11), (tx0 + 28, y + h - 11)], fill=(80, 72, 62))
        ellipse(tx0 + 4, y + h - 12, 8, 8, fill=(34, 32, 30)); ellipse(tx0 + 26, y + h - 12, 8, 8, fill=(34, 32, 30))

def draw_market(x, y, w, h):
    scene_box(x, y, w, h, (242, 206, 146), (212, 168, 110))
    ellipse(x + w - 26, y + 4, 15, 15, fill=(246, 192, 84))
    rect(x, y + h - 10, w, 10, fill=(186, 144, 92))
    for sx_ in (x + w * 0.05, x + w * 0.41):
        for i in range(5):
            poly([(sx_ + i * 8.5, y + h - 34), (sx_ + i * 8.5 + 4.5, y + h - 42), (sx_ + i * 8.5 + 11, y + h - 42), (sx_ + i * 8.5 + 6.5, y + h - 34)], fill=(190, 36, 40) if i % 2 == 0 else (242, 240, 232))
        rect(sx_ + 2, y + h - 34, 3.5, 24, fill=(104, 78, 52)); rect(sx_ + 36, y + h - 34, 3.5, 24, fill=(104, 78, 52))
        rect(sx_ + 3, y + h - 19, 34, 9, fill=(146, 102, 56))
        for c_ in range(3):
            ellipse(sx_ + 6 + c_ * 11, y + h - 23, 8, 6, fill=(230, 158, 54))
    tx0 = x + w * 0.8
    rect(tx0, y + h - 28, 25, 14, fill=(84, 78, 70))
    poly([(tx0 + 25, y + h - 28), (tx0 + 34, y + h - 20), (tx0 + 34, y + h - 14), (tx0 + 25, y + h - 14)], fill=(84, 78, 70))
    ellipse(tx0 + 4, y + h - 14, 8, 8, fill=(34, 32, 30)); ellipse(tx0 + 24, y + h - 14, 8, 8, fill=(34, 32, 30))
    for r in range(3):
        ellipse(x + w * 0.63 + r * 5, y + 5 + r * 4, 12 - r * 2, 8 - r, fill=(118, 104, 86))

def draw_boat(x, y, w, h):
    scene_box(x, y, w, h, (152, 186, 212), (84, 132, 166))
    ellipse(x + w - 26, y + 4, 14, 14, fill=(246, 200, 92))
    poly([(x, y + h - 15), (x + 22, y + 12), (x + 38, y + h - 15)], fill=(142, 130, 108))
    for i in range(5):
        line(x + 3, y + h - 13 + i * 3, x + w - 3, y + h - 13 + i * 3, (56, 100, 132), 1)
    bx, by = x + w * 0.24, y + h - 20
    poly([(bx, by), (bx + w * 0.46, by), (bx + w * 0.38, by + 8), (bx + 5, by + 8)], fill=(190, 78, 32))
    rect(bx + 6, by - 6.5, w * 0.32, 6.5, fill=(242, 240, 232))
    for px_ in range(5):
        ellipse(bx + 9 + px_ * 9.5, by - 11.5, 4.5, 4.5, fill=(52, 46, 40))
    bx2, by2 = x + w * 0.79, y + h - 14
    poly([(bx2, by2), (bx2 + 17, by2), (bx2 + 14, by2 + 5), (bx2 + 3, by2 + 5)], fill=(230, 162, 56))
    ellipse(bx2 + 6, by2 - 4.5, 4, 4, fill=(52, 46, 40))

def draw_bridge(x, y, w, h):
    scene_box(x, y, w, h, (186, 208, 192), (128, 162, 148))
    rect(x, y + h - 11, w, 11, fill=(88, 128, 116))
    line(x + 4, y + h - 16, x + w - 4, y + h - 16, (128, 158, 146), 1)
    line(x, y + h - 25, x + w, y + h - 25, (102, 88, 66), 3)
    for px_ in (0.18, 0.5, 0.82):
        line(x + w * px_, y + h - 25, x + w * px_, y + h - 11, (102, 88, 66), 2)
    line(x + 4, y + 12, x + w * 0.5, y + h - 27, (102, 88, 66), 1)
    line(x + w - 4, y + 12, x + w * 0.5, y + h - 27, (102, 88, 66), 1)
    for cx_ in (0.3, 0.62):
        ellipse(x + w * cx_, y + h - 38, 7, 7, fill=(62, 56, 48))
        rect(x + w * cx_ + 1.2, y + h - 31, 4.5, 5, fill=(62, 56, 48))

def draw_tennis(x, y, w, h):
    scene_box(x, y, w, h, (44, 96, 156), (30, 74, 128))
    poly([(x + 10, y + h - 7), (x + 27, y + 9), (x + w - 27, y + 9), (x + w - 10, y + h - 7)], outline=(242, 242, 242))
    line(x + w / 2, y + 9, x + w / 2, y + h - 7, (242, 242, 242), 1)
    line(x + 18, y + h * 0.55, x + w - 18, y + h * 0.55, (242, 242, 242), 1)
    rect(x + w / 2 - 1.2, y + 10, 2.4, h - 17, fill=(24, 24, 28))
    ellipse(x + w * 0.3, y + h * 0.3, 7, 7, fill=(208, 228, 92))
    tx0, ty0 = x + w * 0.68, y + h * 0.16
    poly([(tx0, ty0), (tx0 + 16, ty0), (tx0 + 13, ty0 + 12), (tx0 + 3, ty0 + 12)], fill=GOLD)
    poly([(tx0 + 2, ty0 + 1.5), (tx0 + 14, ty0 + 1.5), (tx0 + 12, ty0 + 10), (tx0 + 4, ty0 + 10)], fill=(216, 176, 62))
    rect(tx0 + 6.5, ty0 + 12, 3, 5, fill=GOLD); rect(tx0 + 2.5, ty0 + 17, 11, 2.5, fill=GOLD)
    line(tx0, ty0 + 2, tx0 - 5, ty0 + 6, GOLD, 2); line(tx0 + 16, ty0 + 2, tx0 + 21, ty0 + 6, GOLD, 2)

def draw_ballot_ec(x, y, w, h):
    scene_box(x, y, w, h, (242, 236, 216), (222, 208, 176))
    bx, by = x + w * 0.3, y + h - 30
    rect(bx, by, w * 0.4, 20, fill=(242, 206, 52))
    rect(bx, by + 6.5, w * 0.4, 4, fill=(30, 76, 152)); rect(bx, by + 13.5, w * 0.4, 4, fill=(190, 32, 38))
    rect(bx + 2, by, w * 0.1, 20, fill=(252, 222, 92))
    rect(bx + 3, by - 4, w * 0.34, 5, fill=(112, 92, 54))
    rect(bx + w * 0.12, by - 19, w * 0.15, 14, fill=(252, 252, 248), outline=(168, 162, 138), width=1)
    line(bx + w * 0.145, by - 14, bx + w * 0.17, by - 8, GREEN, 2)
    line(bx + w * 0.17, by - 8, bx + w * 0.235, by - 16, GREEN, 2)
    ellipse(x + w * 0.09, y + 9, 16, 11, fill=(30, 76, 152))
    ellipse(x + w * 0.83, y + 7, 14, 10, fill=(190, 32, 38))

def draw_rocket(x, y, w, h):
    scene_box(x, y, w, h, (16, 28, 60), (54, 72, 110))
    for sx_, sy_ in [(0.1, 0.18), (0.28, 0.08), (0.55, 0.14), (0.8, 0.06), (0.92, 0.24), (0.68, 0.28), (0.16, 0.36)]:
        ellipse(x + w * sx_, y + h * sy_, 2.2, 2.2, fill=(242, 242, 232))
    rect(x + w * 0.18, y + h - 13, 6, 13, fill=(60, 64, 74))
    line(x + w * 0.18 + 3, y + h - 13, x + w * 0.44, y + h - 20, (60, 64, 74), 2)
    cx_ = x + w * 0.52
    poly([(cx_ - 6, y + h - 16), (cx_ + 6, y + h - 16), (cx_ + 4, y + 12), (cx_, y + 5), (cx_ - 4, y + 12)], fill=(240, 240, 242))
    rect(cx_ - 4, y + 19, 8, 4, fill=(58, 100, 162))
    poly([(cx_ - 6, y + h - 16), (cx_ - 11, y + h - 6), (cx_ - 5, y + h - 8)], fill=(190, 52, 34))
    poly([(cx_ + 6, y + h - 16), (cx_ + 11, y + h - 6), (cx_ + 5, y + h - 8)], fill=(190, 52, 34))
    poly([(cx_ - 4, y + h - 6), (cx_ + 4, y + h - 6), (cx_, y + h - 0.5)], fill=(252, 182, 56))
    ellipse(cx_ - 13, y + h - 5.5, 26, 4.5, fill=(208, 208, 212))
    ellipse(cx_ - 8, y + h - 8, 16, 4, fill=(230, 230, 234))

# ---------------- tiles (tall scenes) ----------------
TILES = [
    (2, 'CLAIM', '2 TANKERS', draw_tanker, 'MIDDLE EAST · Strait of Hormuz', 'Iran says 2 tankers hit mines in Hormuz', 'Not verified: the US says the main lanes are clear', 'Sun 29 Nov · Tasnim · Al Jazeera · CENTCOM'),
    (3, 'CONFIRMED', '', draw_kyiv, 'EASTERN EUROPE · Kyiv', 'Zelensky offers a front-line ceasefire', '"A very big compromise," he says', 'Sun 29 Nov · Al Jazeera · Kyiv Post'),
    (4, 'OFFICIAL', 'LANDED 21:21 UTC', draw_capsule, 'SPACE · Inner Mongolia', 'Shenzhou-23 lands in Inner Mongolia', "Pakistan's first astronaut aboard; 189 days up for two crew", '21:21 UTC landing · Xinhua · CMSA'),
    (5, 'OFFICIAL', '54.3% YES', draw_ballot, 'EUROPE · Bern', 'Swiss ease arms-export limits', 'Fireworks curbs pass too; the pension VAT rise fails', '11:00 UTC polls close · FSO · swissinfo'),
    (6, 'OFFICIAL', 'PILOT APPROVED', draw_shield, 'MIDDLE EAST · Jerusalem', 'Israel backs Gaza force pilot', 'Its task: disarm Hamas. Ben-Gvir votes no', 'Sun 29 Nov · Reuters · France 24'),
    (7, 'CONFIRMED', '11 DEAD', draw_trucks, 'SOUTH ASIA · Kohlu, Pakistan', 'Gunmen kill 11 coal miners in Pakistan', '11 dead, taken from two trucks, police say', 'Sun 29 Nov · Reuters · Dawn'),
    (8, 'REPORTED', '14 KILLED', draw_market, 'AFRICA · West Kordofan', 'Drone strikes kill 14 civilians in Sudan', '8 dead in a car, 6 in a restaurant; the army denies it', 'Sun 29 Nov · AFP · Sudan Tribune'),
    (9, 'OFFICIAL', '~1,700 IN 48 HOURS', draw_boat, 'EUROPE · Crete, Greece', 'About 1,700 reach Crete in 48 hours', '190 rescued on Sunday; some 2,500 now on the island', 'Sun 29 Nov · Reuters · Kathimerini'),
    (10, 'CONFIRMED', '2 KILLED', draw_bridge, 'SOUTH ASIA · Shariatpur', 'Lockdown clashes kill 2 in Bangladesh', "2 dead as the banned Awami League's 48-hour lockdown begins", 'Sun 29 Nov · Dhaka Tribune · TBS'),
    (11, 'OFFICIAL', 'ITALY 2–1 SPAIN', draw_tennis, 'EUROPE · Bologna', 'Italy beat Spain: 4th Davis Cup in a row', '2–1 final win; their fourth title in a row', 'about 22:00 UTC title win · ITF · Tennis Majors'),
    (12, 'CONFIRMED', 'MUÑOZ LEADS', draw_ballot_ec, 'LATIN AMERICA · Quito', 'Ecuador votes; Quito mayor Muñoz leads', 'Muñoz 39.7% at 72% counted; turnout tops 80%', '22:00 UTC polls close · CNE · Primicias'),
    (13, 'OFFICIAL', 'LAUNCHED 15:47 UTC', draw_rocket, 'NORTH AMERICA · Cape Canaveral', 'Cygnus XL cargo ship sent to ISS', 'About 11,000 lb of cargo; due at the ISS 1 Dec', '15:47 UTC launch · NASA · SpaceX'),
]
STATUS_FILL = {'OFFICIAL': NAVY, 'CONFIRMED': GREEN, 'REPORTED': AMBER, 'CLAIM': RED}
TW2, TH2, TY0 = 159, 160, 362
for idx, (num, status, stat, fn, kick, head, body, src) in enumerate(TILES):
    row = 0 if idx < 6 else 1
    col = idx if idx < 6 else idx - 6
    x = 14 + col * (TW2 + 8.4)
    y = TY0 + row * (TH2 + 8)
    rect(x, y, TW2, TH2, fill=(255, 253, 247), outline=LINE, width=1)
    ellipse(x + 5, y + 5, 13, 13, fill=RED)
    text(x + 11.5, y + 6.5, str(num), F(SANSB, 8), (255, 255, 255), 'ma')
    text(x + TW2 - 5, y + 7, src.split('·')[0].strip(), F(SANS, 6.5), GREY, 'ra')
    fn(x + 5, y + 21, TW2 - 10, 64)
    chip(x + 5, y + 21, status, STATUS_FILL[status])
    if stat:
        sw_ = tw(stat, F(SANSB, 7.5)) + 10
        rect(x + TW2 - 5 - sw_, y + 21, sw_, 13, fill=(255, 253, 247))
        text(x + TW2 - 5 - sw_ / 2, y + 23.5, stat, F(SANSB, 7.5), NAVY, 'ma')
    text(x + 5, y + 89, kick, F(SANSB, 6.8), RED)
    block(x + 5, y + 99, head, F(SERIFB, 12.5), TW2 - 10, 14, INK, 2)
    block(x + 5, y + 129, body, F(SANS, 8.3), TW2 - 10, 10.5, INK, 2)
    text(x + 5, y + TH2 - 11, src, F(SANS, 6.5), GREY)

# ---------------- briefs (4 columns, height-balanced) ----------------
BY = 698
line(14, BY - 6, 1010, BY - 6, NAVY, 2)
text(14, BY, 'ALSO ON SUNDAY 29 NOVEMBER', F(SANSB, 10.5), NAVY)
text(240, BY + 1, '41 more stories, each with its source', F(SANS, 9.5), GREY)
text(1010, BY + 1, 'SCOREBOARD  Arsenal 2–2 Man City · Everton 1–1 Liverpool · Deportivo 1–5 Barcelona · Como 3–0 Juventus', F(SANSB, 8.5), NAVY, 'ra')
BRIEFS = [
    ('Athens', "minister calls Crete's weekend the year's hardest (Reuters)"),
    ('Ukraine', 'Russian strikes hit at least 3 (AP)'),
    ('Moscow', 'says it downed 1,017 drones CLAIM (MoD)'),
    ('Russia', 'drones hit a rubber factory (Kyiv Independent)'),
    ('Albania', 'second day of street clashes (Euronews)'),
    ('Moldova', 'Stoianoglo wins Gagauzia runoff 58.71% (AP)'),
    ('Vatican', 'Pope Leo XIV opens Advent (Vatican News)'),
    ('Israel', 'Netanyahu–Eisenkot talks fail (Reuters)'),
    ('Riyadh', 'says it downed 3 missiles CLAIM (Coalition)'),
    ('Pakistan', 'to send troops to Saudi Arabia (Reuters)'),
    ('Gulf', 'US destroys an Iran mine-laying vessel (CENTCOM)'),
    ('Iran', 'says US drone hit a fishing boat CLAIM (Xinhua)'),
    ('Jordan', 'church attack toll rises to 10 (Petra)'),
    ('Hormuz', 'about 217 ships wait east of the strait (JMIC)'),
    ('Hormuz', '17 tankers struck since 1 Nov (JMIC)'),
    ('DR Congo', 'Ebola deaths pass 6,000; 12,254 cases (AFP)'),
    ('Karachi', 'building collapse toll rises to 16 (Dawn)'),
    ('India', 'highway crash kills 13 pilgrims (Police)'),
    ('Bondi', 'hero Ahmed Al-Ahmed gets the Cross of Valour (Australia)'),
    ('Seoul', 'Kim–Xi summit not confirmed (Korea Times)'),
    ('China', 'Long March-6C orbits 4 satellites (Xinhua)'),
    ('New Zealand', 'Luxon holds coalition talks (Reuters)'),
    ('Libya', 'recalls its ambassador to Ukraine (AA)'),
    ('Algeria', 'FLN leads local election results (ANIE)'),
    ('Kazakhstan', 'council elections, 58.6% turnout (CEC)'),
    ('Bern', 'fireworks curbs pass with 59.8% yes (FSO)'),
    ('US', '5,280 flights delayed, 123 cancelled (FlightAware)'),
    ('Dongfeng', 'Zhang & Lai home after 189 days in orbit (CMSA)'),
    ('OPEC+', 'puts off 2027 quotas until June (OPEC)'),
    ('Haiti', 'El Salvador ultimatum to gangs (Europa Press)'),
    ('Brazil', 'storm floods Juiz de Fora (Agência Brasil)'),
    ('London', 'benefits portals still offline after attack (The Times)'),
    ('Tennis', 'Italy beat Spain 2–1; decider 6-2 7-5 (ITF)'),
    ('Rugby', "Attissogbe's last-play try beats South Africa 40–34 (AP)"),
    ('MotoGP', 'Fernandez wins Valencia; Márquez 2nd in final race (MotoGP)'),
    ('Chess', 'Sindarov leads Gukesh 3–2 in Geneva (FIDE)'),
    ('Formula 1', 'Antonelli wins Qatar; Russell 2nd, 31.476s back (F1)'),
    ('Cricket', 'NZ lead India by 243 runs (Cricinfo)'),
    ('Cricket', 'England beat Australia by 7 runs at the SCG (BBC)'),
    ('Football', 'Simba 2–2 Orlando Pirates in CAF opener (SuperSport)'),
    ('Skiing', "Shiffrin's 100th slalom podium (AP)"),
]
COLW4 = 241
BF = F(SANS, 7.8); BFB = F(SANSB, 7.8)
def brief_h4(b):
    return 19.5 if len(wrap(f'{b[0]}: ' + b[1], BF, COLW4 - 15)) > 1 else 10.5
hs = [brief_h4(b) for b in BRIEFS]
best = None
for s1 in range(1, len(BRIEFS) - 2):
    for s2 in range(s1 + 1, len(BRIEFS) - 1):
        for s3 in range(s2 + 1, len(BRIEFS)):
            m = max(sum(hs[:s1]), sum(hs[s1:s2]), sum(hs[s2:s3]), sum(hs[s3:]))
            if best is None or m < best[0]: best = (m, s1, s2, s3)
_, S1, S2, S3 = best
spans = [(0, S1), (S1, S2), (S2, S3), (S3, len(BRIEFS))]
for ci, (a, b) in enumerate(spans):
    cx = 14 + ci * (COLW4 + 10)
    cy = BY + 18
    for k in range(a, b):
        place, txt = BRIEFS[k]
        num = 14 + k
        text(cx, cy, str(num), BFB, RED)
        head = f'{place}: '
        lines = wrap(head + txt, BF, COLW4 - 15)
        for li, ln in enumerate(lines[:2]):
            if li == 0:
                text(cx + 15, cy, place + ':', BFB, INK)
                rest = ln[len(head):] if ln.startswith(head) else ln
                text(cx + 15 + tw(head, BFB), cy, rest, BF, INK)
            else:
                text(cx + 15, cy + 9.5, ln, BF, INK)
        cy += 19.5 if len(lines) > 1 else 10.5
    print(f'briefs column {ci + 1}: items {a + 14}–{b + 13}, bottom {cy:.0f}')

# ---------------- counted tickers + date check + legend ----------------
text(14, 890, 'ALSO COUNTED', F(SANSB, 8), RED)
text(96, 890, '12,254 Ebola cases in DR Congo (AFP) · 683rd Long March flight (Xinhua) · 3M+ US air travellers expected Sunday (TSA via USA Today) · Ecuador turnout tops 80% (CNE)', F(SANS, 8.5), INK)
text(14, 924, 'COUNTED ON SUNDAY', F(SANSB, 8), RED)
text(118, 924, '217 ships wait east of Hormuz (JMIC) · 5,280 US flights delayed, 123 cancelled (FlightAware) · 6,025 Ebola deaths in DR Congo (AFP) · 2,500 migrants now on Crete (Reuters)', F(SANS, 8.5), INK)
DY = 940
rect(14, DY, 996, 24, fill=(250, 246, 234), outline=LINE, width=1)
text(22, DY + 7, 'DATE CHECK', F(SANSB, 8.5), RED)
block(96, DY + 7, "Not Sunday's news: Sat 28: Taiwan votes · Victoria votes · Kunar blast · Myanmar air strikes · La Guaira quake · Libertadores final · Falklands ruling. Mon 30: Duterte trial; Iran claims a 3rd tanker.", F(SANS, 8.5), 906, 11, INK, 1)
LY = 976
chip(14, LY, 'OFFICIAL', NAVY)
text(70, LY + 2, "an authority's word", F(SANS, 8), INK)
chip(160, LY, 'CONFIRMED', GREEN)
text(226, LY + 2, '2+ outlets', F(SANS, 8), INK)
chip(282, LY, 'REPORTED', AMBER)
text(342, LY + 2, 'witnesses or one outlet', F(SANS, 8), INK)
chip(452, LY, 'CLAIM', RED)
text(490, LY + 2, 'one side, unverified', F(SANS, 8), INK)
text(1010, LY + 2, 'Times are UTC · sources incl. Reuters · AP · AFP · Xinhua · FSO · CENTCOM · JMIC · all scenes are drawn', F(SANS, 8), GREY, 'ra')

img = img.resize((W, H), Image.LANCZOS)
img.save('/home/hatch/workspace/makefun/news29/bot/entry.png')
print('saved entry.png', img.size)
