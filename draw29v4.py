#!/usr/bin/env python3
"""THE WORLD IN ONE DAY — Sunday 29 November 2026 (v4, pictorial).
Draws the one-page summary at 2x supersampling, downscales to 1024x1024.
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

# ---------------- hero: Spain, parliament + seat bands ----------------
HX, HY, HW, HH = 14, 126, 656, 192
rect(HX, HY, HW, HH, fill=(243, 238, 222), outline=NAVY, width=2)
text(HX + 10, HY + 8, 'MADRID · EUROPE · ELECTION', F(SANSB, 8.5), RED)
chip(HX + HW - 62, HY + 6, 'OFFICIAL', NAVY)
# parliament building (Congreso), left
BX0, BY0 = HX + 18, HY + 34
STONE = (216, 206, 182); STONE_D = (186, 174, 146); ROOF = (148, 138, 116)
pieslice(BX0 + 105, BY0 + 26, 34, 180, 360, ROOF)            # dome
rect(BX0 + 102, BY0 - 12, 6, 8, fill=ROOF)                    # spire
rect(BX0 + 100, BY0 - 16, 10, 4, fill=(198, 40, 44))          # flag top
rect(BX0 + 100, BY0 - 14, 10, 2, fill=(240, 200, 60))
poly([(BX0 + 20, BY0 + 34), (BX0 + 190, BY0 + 34), (BX0 + 105, BY0 + 14)], fill=ROOF)  # pediment
rect(BX0 + 16, BY0 + 34, 178, 7, fill=STONE_D)                # entablature
for i in range(6):                                           # columns
    cx0 = BX0 + 26 + i * 28
    rect(cx0, BY0 + 41, 10, 44, fill=STONE)
    rect(cx0 - 1, BY0 + 41, 12, 3, fill=STONE_D)
    rect(cx0 - 1, BY0 + 82, 12, 3, fill=STONE_D)
for i in range(5):                                           # windows between columns
    rect(BX0 + 42 + i * 28, BY0 + 52, 9, 20, fill=(90, 96, 108))
rect(BX0 + 96, BY0 + 48, 18, 37, fill=(110, 96, 74))          # door
rect(BX0 + 10, BY0 + 85, 190, 5, fill=STONE_D)                # steps
rect(BX0 + 5, BY0 + 90, 200, 5, fill=STONE)
rect(BX0, BY0 + 95, 210, 5, fill=STONE_D)
text(BX0 + 105, BY0 + 104, 'Turnout 79.5% — highest since 1982', F(SANS, 8.5), INK, 'ma')
for i, (lab, val) in enumerate([('PP + VOX', '186'), ('MAJORITY', '176'), ('MARGIN', '+10')]):
    cx0 = HX + 10 + i * 79
    rect(cx0, HY + 148, 73, 34, fill=(238, 233, 216), outline=LINE, width=1)
    text(cx0 + 36.5, HY + 152, lab, F(SANSB, 6.5), GREY, 'ma')
    text(cx0 + 36.5, HY + 161, val, F(SERIFB, 13), NAVY, 'ma')
# right column: headline + full-scale seat bands
RX = HX + 262
block(RX, HY + 24, "Spain's right wins 186 of 350 seats; Sánchez concedes", F(SERIFB, 20), 378, 23, INK, 2)
text(RX, HY + 76, 'SEATS IN CONGRESS · 99.7% COUNTED · INTERIOR MINISTRY · RTVE · REUTERS', F(SANSB, 7), GREY)
SC = 378 / 350.0  # px per seat
rect(RX, HY + 90, 134 * SC, 17, fill=(37, 84, 160))
text(RX + 5, HY + 94.5, 'PP 132 + UPN 2', F(SANSB, 8.5), (255, 255, 255))
rect(RX + 134 * SC, HY + 90, 52 * SC, 17, fill=(90, 160, 60))
text(RX + 134 * SC + 5, HY + 94.5, 'VOX 52', F(SANSB, 8.5), (255, 255, 255))
text(RX + 186 * SC + 7, HY + 90, '186', F(SERIFB, 15), NAVY)
line(RX + 176 * SC, HY + 88, RX + 176 * SC, HY + 130, RED, 2)
text(RX + 176 * SC + 4, HY + 131, 'majority 176', F(SANS, 7), RED)
rect(RX, HY + 111, 116 * SC, 17, fill=(198, 32, 44))
text(RX + 5, HY + 115.5, 'PSOE 116', F(SANSB, 8.5), (255, 255, 255))
rect(RX + 116 * SC, HY + 111, 48 * SC, 17, fill=(150, 144, 128))
text(RX + 164 * SC + 6, HY + 115.5, 'OTHERS 48', F(SANSB, 8.5), (120, 114, 100))
text(RX, HY + 140, 'WHY IT MATTERS', F(SANSB, 8), RED)
block(RX, HY + 151, "Ends Sánchez's 8 years in power. Congress meets 23 Dec.", F(SANS, 9), 378, 11.5, INK, 2)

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

# ---------------- KPI band ----------------
KY = 326
KPIS = [('186', 'of 350 seats: PP bloc + Vox', 186 / 350), ('101 / 140', 'Russian drones downed, Kyiv says', 101 / 140), ('~1,700', 'reach Crete in 48 hours', 1700 / 2500), ('54.3%', 'Swiss yes on arms exports', 0.543), ('189 days', 'in orbit for Shenzhou crew', 189 / 365), ('4th', 'straight Davis Cup for Italy', 1.0)]
KW = 996 / 6
for i, (big, small, frac) in enumerate(KPIS):
    kx = 14 + i * KW
    if i: line(kx - 8, KY + 2, kx - 8, KY + 34, LINE, 1)
    text(kx, KY, big, F(SERIFB, 17), NAVY)
    rect(kx, KY + 24, KW - 20, 3, fill=(226, 218, 196))
    rect(kx, KY + 24, (KW - 20) * frac, 3, fill=RED)
    text(kx, KY + 30, small, F(SANS, 7.5), GREY)

# ---------------- pictorial scenes (layered, shaded) ----------------
def scene_box(x, y, w, h, top, bottom):
    for i in range(int(h)):
        t = i / max(1, h - 1)
        col = tuple(int(top[c] + (bottom[c] - top[c]) * t) for c in range(3))
        line(x, y + i, x + w, y + i, col, 1)

def draw_tanker(x, y, w, h):
    scene_box(x, y, w, h, (172, 200, 218), (96, 138, 168))
    ellipse(x + w - 26, y + 3, 13, 13, fill=(244, 214, 120))
    poly([(x, y + h - 12), (x + 26, y + 6), (x + 44, y + h - 12)], fill=(122, 104, 84))
    poly([(x + 8, y + h - 12), (x + 26, y + 6), (x + 44, y + h - 12)], fill=(140, 120, 96))
    for i in range(4):
        line(x + 3, y + h - 11 + i * 3, x + w - 3, y + h - 11 + i * 3, (74, 114, 144), 1)
    hx0, hy = x + w * 0.3, y + h - 17
    poly([(hx0, hy), (hx0 + w * 0.46, hy), (hx0 + w * 0.41, hy + 8), (hx0 + 5, hy + 8)], fill=(40, 44, 52))
    rect(hx0 + 5, hy - 6, w * 0.37, 6, fill=(150, 60, 48))
    for i in range(4):
        rect(hx0 + 8 + i * (w * 0.09), hy - 11, w * 0.075, 5, fill=[(70, 110, 160), (190, 150, 50), (90, 140, 90), (160, 80, 130)][i])
    rect(hx0 + w * 0.39, hy - 13, 6, 7, fill=(230, 228, 220))
    for r in range(3):
        ellipse(hx0 + w * 0.39 + r * 5, hy - 19 - r * 3.5, 9 - r * 1.5, 6.5 - r, fill=(96, 94, 92))
    poly([(hx0 - 2, hy + 8), (hx0 + 14, hy + 8), (hx0 - 2, hy + 11)], fill=(226, 232, 236))
    for mx_ in (x + w * 0.16, x + w * 0.86):
        ellipse(mx_ - 4, y + h - 10, 8, 8, fill=(30, 30, 34))
        line(mx_, y + h - 6, mx_ - 5, y + h - 11, (30, 30, 34), 1)
        line(mx_, y + h - 6, mx_ + 5, y + h - 1, (30, 30, 34), 1)

def draw_kyiv(x, y, w, h):
    scene_box(x, y, w, h, (22, 30, 56), (56, 64, 94))
    poly([(x + 26, y + h), (x + 52, y + 8), (x + 62, y + h)], fill=(186, 188, 168))
    poly([(x + w - 62, y + h), (x + w - 50, y + 10), (x + w - 24, y + h)], fill=(176, 178, 158))
    xs = x + 4
    while xs < x + w - 10:
        bh = 10 + (int(xs * 7) % 15)
        rect(xs, y + h - bh, 9, bh, fill=(13, 17, 29))
        if int(xs) % 3 == 0: rect(xs + 3, y + h - bh + 3, 2.5, 3, fill=(250, 210, 110))
        xs += 11
    for dx_, dy_ in [(0.34, 0.28), (0.55, 0.18), (0.72, 0.34)]:
        cx_, cy_ = x + w * dx_, y + h * dy_
        rect(cx_ - 3, cy_ - 1, 6, 2, fill=(240, 240, 240))
        line(cx_ - 4.5, cy_, cx_ + 4.5, cy_, (240, 240, 240), 1)

def draw_capsule(x, y, w, h):
    scene_box(x, y, w, h, (140, 178, 214), (216, 226, 210))
    poly([(x, y + h - 12), (x + w * 0.3, y + h - 20), (x + w * 0.55, y + h - 12)], fill=(188, 192, 168))
    rect(x, y + h - 9, w, 9, fill=(170, 160, 112))
    for gx in range(int(x + 4), int(x + w - 4), 13):
        line(gx, y + h - 9, gx + 2, y + h - 13, (120, 128, 74), 1)
    cx_, cy_ = x + w * 0.5, y + h * 0.6
    poly([(cx_ - 10, cy_ + 8), (cx_ + 10, cy_ + 8), (cx_ + 5, cy_ - 7), (cx_ - 5, cy_ - 7)], fill=(203, 207, 211))
    rect(cx_ - 5, cy_ - 3, 10, 3, fill=RED)
    for i, col in enumerate([(198, 40, 44), (240, 240, 240), (198, 40, 44), (240, 240, 240), (198, 40, 44)]):
        pieslice(cx_, cy_ - 9, 20, 180 + i * 36, 180 + (i + 1) * 36, col)
    for sx_ in (-14, 0, 14):
        line(cx_ + sx_, cy_ - 10, cx_ + (5 if sx_ > 0 else -5 if sx_ < 0 else 0), cy_ - 7, (90, 90, 90), 1)
    ellipse(cx_ - 12, cy_ + 9, 24, 3.5, fill=(152, 142, 102))

def draw_ballot(x, y, w, h):
    scene_box(x, y, w, h, (240, 234, 214), (224, 212, 182))
    line(x + w * 0.14, y + 4, x + w * 0.14, y + h - 14, (120, 110, 92), 2)
    poly([(x + w * 0.14, y + 4), (x + w * 0.34, y + 8), (x + w * 0.14, y + 13)], fill=(218, 41, 46))
    bx, by = x + w * 0.42, y + h - 22
    poly([(bx, by), (bx + w * 0.34, by), (bx + w * 0.3, by + 16), (bx + 3, by + 16)], fill=(196, 44, 48))
    poly([(bx, by), (bx + w * 0.34, by), (bx + w * 0.32, by + 5), (bx + 2, by + 5)], fill=(214, 70, 72))
    rect(bx + 4, by - 2, w * 0.27, 3.5, fill=(120, 26, 30))
    rect(bx + w * 0.11, by - 15, w * 0.13, 12, fill=(250, 250, 246), outline=(170, 164, 140), width=1)
    line(bx + w * 0.135, by - 11, bx + w * 0.16, by - 6, GREEN, 2)
    line(bx + w * 0.16, by - 6, bx + w * 0.215, by - 13, GREEN, 2)
    ellipse(x + w * 0.82, y + h - 16, 11, 11, outline=(110, 104, 92), width=2)
    ellipse(x + w * 0.82 + 3.5, y + h - 12.5, 4, 4, outline=(110, 104, 92), width=1)

def draw_shield(x, y, w, h):
    scene_box(x, y, w, h, (198, 210, 222), (166, 176, 186))
    xs = x + 4
    while xs < x + w - 10:
        bh = 9 + (int(xs * 5) % 12)
        rect(xs, y + h - bh, 10, bh, fill=(142, 150, 158))
        rect(xs + 3, y + h - bh + 3, 2.5, 3, fill=(226, 230, 234))
        xs += 13
    rect(x, y + h - 5, w, 5, fill=(150, 156, 162))
    cx_, cy_ = x + w / 2, y + h / 2
    poly([(cx_ - 13, cy_ - 14), (cx_ + 13, cy_ - 14), (cx_ + 13, cy_ + 1), (cx_, cy_ + 15), (cx_ - 13, cy_ + 1)], fill=(52, 96, 160))
    poly([(cx_ - 10, cy_ - 11), (cx_ + 10, cy_ - 11), (cx_ + 10, cy_ + 0.5), (cx_, cy_ + 11.5), (cx_ - 10, cy_ + 0.5)], fill=(240, 240, 244))
    poly([(cx_, cy_ - 7.5), (cx_ + 2.3, cy_ - 1.8), (cx_ + 8, cy_ - 1.8), (cx_ + 3.4, cy_ + 1.8), (cx_ + 5.2, cy_ + 7.5), (cx_, cy_ + 4), (cx_ - 5.2, cy_ + 7.5), (cx_ - 3.4, cy_ + 1.8), (cx_ - 8, cy_ - 1.8), (cx_ - 2.3, cy_ - 1.8)], fill=GOLD)

def draw_trucks(x, y, w, h):
    scene_box(x, y, w, h, (216, 198, 166), (186, 158, 116))
    poly([(x, y + h), (x + w * 0.3, y + 6), (x + w * 0.56, y + h)], fill=(150, 128, 94))
    poly([(x + 10, y + h), (x + w * 0.3, y + 6), (x + w * 0.5, y + h)], fill=(164, 142, 106))
    poly([(x + w * 0.44, y + h), (x + w * 0.74, y + 3), (x + w, y + h)], fill=(132, 110, 80))
    rect(x, y + h - 7, w, 7, fill=(172, 142, 98))
    line(x, y + h - 3.5, x + w, y + h - 3.5, (150, 120, 82), 1)
    for tx0 in (x + w * 0.14, x + w * 0.56):
        rect(tx0, y + h - 19, 27, 12, fill=(96, 88, 78))
        rect(tx0 + 2, y + h - 17, 10, 5, fill=(150, 162, 170))
        poly([(tx0 + 27, y + h - 19), (tx0 + 36, y + h - 13), (tx0 + 36, y + h - 7), (tx0 + 27, y + h - 7)], fill=(88, 80, 70))
        ellipse(tx0 + 4, y + h - 9, 7, 7, fill=(40, 38, 36)); ellipse(tx0 + 25, y + h - 9, 7, 7, fill=(40, 38, 36))

def draw_market(x, y, w, h):
    scene_box(x, y, w, h, (240, 208, 152), (216, 174, 118))
    ellipse(x + w - 24, y + 3, 13, 13, fill=(246, 196, 92))
    rect(x, y + h - 8, w, 8, fill=(190, 150, 98))
    for sx_ in (x + w * 0.06, x + w * 0.42):
        for i in range(5):
            poly([(sx_ + i * 8, y + h - 26), (sx_ + i * 8 + 4, y + h - 32), (sx_ + i * 8 + 10, y + h - 32), (sx_ + i * 8 + 6, y + h - 26)], fill=(198, 44, 48) if i % 2 == 0 else (240, 238, 230))
        rect(sx_ + 2, y + h - 26, 3, 18, fill=(110, 84, 58)); rect(sx_ + 34, y + h - 26, 3, 18, fill=(110, 84, 58))
        rect(sx_ + 3, y + h - 15, 32, 7, fill=(150, 108, 62))
        for c_ in range(3):
            ellipse(sx_ + 6 + c_ * 10, y + h - 18, 7, 5, fill=(226, 160, 60))
    tx0 = x + w * 0.8
    rect(tx0, y + h - 22, 24, 12, fill=(90, 84, 76))
    poly([(tx0 + 24, y + h - 22), (tx0 + 32, y + h - 16), (tx0 + 32, y + h - 10), (tx0 + 24, y + h - 10)], fill=(90, 84, 76))
    ellipse(tx0 + 4, y + h - 11, 7, 7, fill=(40, 38, 36)); ellipse(tx0 + 23, y + h - 11, 7, 7, fill=(40, 38, 36))
    for r in range(3):
        ellipse(x + w * 0.64 + r * 5, y + 4 + r * 3.5, 11 - r * 2, 7 - r, fill=(124, 112, 94))

def draw_boat(x, y, w, h):
    scene_box(x, y, w, h, (170, 200, 222), (102, 146, 176))
    ellipse(x + w - 24, y + 3, 12, 12, fill=(244, 214, 120))
    poly([(x, y + h - 12), (x + 20, y + 10), (x + 34, y + h - 12)], fill=(150, 140, 118))
    for i in range(4):
        line(x + 3, y + h - 11 + i * 3, x + w - 3, y + h - 11 + i * 3, (72, 112, 142), 1)
    bx, by = x + w * 0.24, y + h - 16
    poly([(bx, by), (bx + w * 0.46, by), (bx + w * 0.38, by + 7), (bx + 5, by + 7)], fill=(198, 90, 40))
    rect(bx + 6, by - 5.5, w * 0.32, 5.5, fill=(240, 238, 230))
    for px_ in range(5):
        ellipse(bx + 9 + px_ * 9, by - 10, 4, 4, fill=(60, 54, 48))
    bx2, by2 = x + w * 0.78, y + h - 12
    poly([(bx2, by2), (bx2 + 16, by2), (bx2 + 13, by2 + 4), (bx2 + 3, by2 + 4)], fill=(226, 160, 60))
    ellipse(bx2 + 6, by2 - 4, 3.5, 3.5, fill=(60, 54, 48))

def draw_bridge(x, y, w, h):
    scene_box(x, y, w, h, (198, 216, 202), (148, 176, 166))
    rect(x, y + h - 9, w, 9, fill=(100, 138, 128))
    line(x + 4, y + h - 13, x + w - 4, y + h - 13, (140, 168, 160), 1)
    line(x, y + h - 20, x + w, y + h - 20, (110, 96, 74), 3)
    for px_ in (0.18, 0.5, 0.82):
        line(x + w * px_, y + h - 20, x + w * px_, y + h - 9, (110, 96, 74), 2)
    line(x + 4, y + 10, x + w * 0.5, y + h - 22, (110, 96, 74), 1)
    line(x + w - 4, y + 10, x + w * 0.5, y + h - 22, (110, 96, 74), 1)
    for cx_ in (0.3, 0.62):
        ellipse(x + w * cx_, y + h - 30, 6.5, 6.5, fill=(70, 64, 56))
        rect(x + w * cx_ + 1, y + h - 24, 4.5, 4, fill=(70, 64, 56))

def draw_tennis(x, y, w, h):
    scene_box(x, y, w, h, (60, 112, 170), (42, 90, 146))
    poly([(x + 10, y + h - 6), (x + 26, y + 8), (x + w - 26, y + 8), (x + w - 10, y + h - 6)], outline=(240, 240, 240))
    line(x + w / 2, y + 8, x + w / 2, y + h - 6, (240, 240, 240), 1)
    line(x + 18, y + h * 0.55, x + w - 18, y + h * 0.55, (240, 240, 240), 1)
    rect(x + w / 2 - 1.2, y + 9, 2.4, h - 15, fill=(28, 28, 32))
    ellipse(x + w * 0.3, y + h * 0.3, 6.5, 6.5, fill=(206, 226, 90))
    tx0, ty0 = x + w * 0.68, y + h * 0.14
    poly([(tx0, ty0), (tx0 + 15, ty0), (tx0 + 12, ty0 + 11), (tx0 + 3, ty0 + 11)], fill=GOLD)
    poly([(tx0 + 2, ty0 + 1.5), (tx0 + 13, ty0 + 1.5), (tx0 + 11, ty0 + 9), (tx0 + 4, ty0 + 9)], fill=(212, 172, 60))
    rect(tx0 + 6, ty0 + 11, 3, 4.5, fill=GOLD); rect(tx0 + 2.5, ty0 + 15.5, 10, 2.5, fill=GOLD)
    line(tx0, ty0 + 2, tx0 - 4.5, ty0 + 5.5, GOLD, 2); line(tx0 + 15, ty0 + 2, tx0 + 19.5, ty0 + 5.5, GOLD, 2)

def draw_ballot_ec(x, y, w, h):
    scene_box(x, y, w, h, (240, 234, 214), (224, 212, 182))
    bx, by = x + w * 0.3, y + h - 24
    rect(bx, by, w * 0.4, 17, fill=(240, 208, 60))
    rect(bx, by + 5.5, w * 0.4, 3.5, fill=(36, 84, 160)); rect(bx, by + 11.5, w * 0.4, 3.5, fill=(198, 40, 44))
    rect(bx + 2, by, w * 0.1, 17, fill=(250, 220, 90))
    rect(bx + 3, by - 3.5, w * 0.34, 4.5, fill=(120, 100, 60))
    rect(bx + w * 0.12, by - 16, w * 0.15, 12, fill=(250, 250, 246), outline=(170, 164, 140), width=1)
    line(bx + w * 0.145, by - 12, bx + w * 0.17, by - 7, GREEN, 2)
    line(bx + w * 0.17, by - 7, bx + w * 0.235, by - 14, GREEN, 2)
    ellipse(x + w * 0.1, y + 8, 14, 10, fill=(36, 84, 160))
    ellipse(x + w * 0.82, y + 6, 12, 9, fill=(198, 40, 44))

def draw_rocket(x, y, w, h):
    scene_box(x, y, w, h, (24, 38, 72), (66, 86, 124))
    for sx_, sy_ in [(0.1, 0.18), (0.28, 0.08), (0.55, 0.14), (0.8, 0.06), (0.92, 0.24), (0.68, 0.28), (0.16, 0.36)]:
        ellipse(x + w * sx_, y + h * sy_, 2, 2, fill=(240, 240, 230))
    rect(x + w * 0.2, y + h - 10, 5, 10, fill=(70, 74, 84))
    line(x + w * 0.2 + 2.5, y + h - 10, x + w * 0.44, y + h - 16, (70, 74, 84), 2)
    cx_ = x + w * 0.52
    poly([(cx_ - 5.5, y + h - 13), (cx_ + 5.5, y + h - 13), (cx_ + 3.5, y + 10), (cx_, y + 4), (cx_ - 3.5, y + 10)], fill=(238, 238, 240))
    rect(cx_ - 3.5, y + 16, 7, 3.5, fill=(70, 110, 170))
    poly([(cx_ - 5.5, y + h - 13), (cx_ - 10, y + h - 5), (cx_ - 4.5, y + h - 7)], fill=(198, 60, 40))
    poly([(cx_ + 5.5, y + h - 13), (cx_ + 10, y + h - 5), (cx_ + 4.5, y + h - 7)], fill=(198, 60, 40))
    poly([(cx_ - 3.5, y + h - 5), (cx_ + 3.5, y + h - 5), (cx_, y + h - 0.5)], fill=(250, 180, 60))
    ellipse(cx_ - 12, y + h - 4.5, 24, 4, fill=(204, 204, 208))
    ellipse(cx_ - 7, y + h - 6.5, 14, 3.5, fill=(226, 226, 230))

# ---------------- tiles ----------------
TILES = [
    (2, 'CLAIM', '2 TANKERS', draw_tanker, 'MIDDLE EAST · Strait of Hormuz', 'Iran says 2 tankers hit mines in Hormuz', 'Not verified: the US says the main lanes are clear', 'Sun 29 Nov · Tasnim · Al Jazeera · CENTCOM'),
    (3, 'CONFIRMED', '', draw_kyiv, 'EASTERN EUROPE · Kyiv', 'Zelensky offers a front-line ceasefire', '"A very big compromise," he says', 'Sun 29 Nov · Al Jazeera · Kyiv Post'),
    (4, 'OFFICIAL', 'LANDED 21:21 UTC', draw_capsule, 'SPACE · Inner Mongolia', 'Shenzhou-23 lands in Inner Mongolia', "Pakistan's first astronaut aboard; 189 days up for two crew", '21:21 UTC landing · Xinhua · CMSA'),
    (5, 'OFFICIAL', '54.3% YES', draw_ballot, 'EUROPE · Bern', 'Swiss voters ease limits on arms exports', 'Fireworks curbs pass too; the pension VAT rise fails', '11:00 UTC polls close · FSO · swissinfo'),
    (6, 'OFFICIAL', 'PILOT APPROVED', draw_shield, 'MIDDLE EAST · Jerusalem', 'Israel backs Gaza force pilot deployment', 'Its task: disarm Hamas. Ben-Gvir votes no', 'Sun 29 Nov · Reuters · France 24'),
    (7, 'CONFIRMED', '11 DEAD', draw_trucks, 'SOUTH ASIA · Kohlu, Pakistan', 'Gunmen kill 11 coal miners in Pakistan', '11 dead, taken from two trucks, police say', 'Sun 29 Nov · Reuters · Dawn'),
    (8, 'REPORTED', '14 KILLED', draw_market, 'AFRICA · West Kordofan', 'Drone strikes kill 14 civilians in Sudan', '8 dead in a car, 6 in a restaurant; the army denies it', 'Sun 29 Nov · AFP · Sudan Tribune'),
    (9, 'OFFICIAL', '~1,700 IN 48 HOURS', draw_boat, 'EUROPE · Crete, Greece', 'About 1,700 reach Crete in 48 hours', '190 rescued on Sunday; some 2,500 now on the island', 'Sun 29 Nov · Reuters · Kathimerini'),
    (10, 'CONFIRMED', '2 KILLED', draw_bridge, 'SOUTH ASIA · Shariatpur', 'Lockdown clashes kill 2 in Bangladesh', "2 dead as the banned Awami League's 48-hour lockdown begins", 'Sun 29 Nov · Dhaka Tribune · TBS'),
    (11, 'OFFICIAL', 'ITALY 2–1 SPAIN', draw_tennis, 'EUROPE · Bologna', 'Italy beat Spain: 4th Davis Cup in a row', '2–1 final win; their fourth title in a row', 'about 22:00 UTC title win · ITF · Tennis Majors'),
    (12, 'CONFIRMED', 'MUÑOZ LEADS', draw_ballot_ec, 'LATIN AMERICA · Quito', 'Ecuador votes; Quito mayor Muñoz leads', 'Muñoz 39.7% at 72% counted; turnout tops 80%', '22:00 UTC polls close · CNE · Primicias'),
    (13, 'OFFICIAL', 'LAUNCHED 15:47 UTC', draw_rocket, 'NORTH AMERICA · Cape Canaveral', 'SpaceX sends Cygnus XL cargo ship to ISS', 'About 11,000 lb of cargo; due at the ISS 1 Dec', '15:47 UTC launch · NASA · SpaceX'),
]
STATUS_FILL = {'OFFICIAL': NAVY, 'CONFIRMED': GREEN, 'REPORTED': AMBER, 'CLAIM': RED}
TW2, TH2, TY0 = 159, 146, 368
for idx, (num, status, stat, fn, kick, head, body, src) in enumerate(TILES):
    row = 0 if idx < 6 else 1
    col = idx if idx < 6 else idx - 6
    x = 14 + col * (TW2 + 8.4)
    y = TY0 + row * (TH2 + 8)
    rect(x, y, TW2, TH2, fill=(255, 253, 247), outline=LINE, width=1)
    ellipse(x + 5, y + 5, 13, 13, fill=RED)
    text(x + 11.5, y + 6.5, str(num), F(SANSB, 8), (255, 255, 255), 'ma')
    fn(x + 5, y + 21, TW2 - 10, 44)
    chip(x + 5, y + 21, status, STATUS_FILL[status])
    if stat:
        sw_ = tw(stat, F(SANSB, 7.5)) + 10
        rect(x + TW2 - 5 - sw_, y + 21, sw_, 13, fill=(255, 253, 247))
        text(x + TW2 - 5 - sw_ / 2, y + 23.5, stat, F(SANSB, 7.5), NAVY, 'ma')
    text(x + 5, y + 69, kick, F(SANSB, 6.8), RED)
    block(x + 5, y + 79, head, F(SERIFB, 11.5), TW2 - 10, 13, INK, 2)
    block(x + 5, y + 107, body, F(SANS, 8.3), TW2 - 10, 10.5, INK, 2)
    text(x + 5, y + TH2 - 11, src, F(SANS, 6.8), GREY)

# ---------------- briefs (4 columns, height-balanced) ----------------
BY = 678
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
def brief_h4(b):
    return 21.0 if len(wrap(f'{b[0]}: ' + b[1], F(SANS, 8.0), COLW4 - 15)) > 1 else 11.0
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
        text(cx, cy, str(num), F(SANSB, 8.0), RED)
        head = f'{place}: '
        lines = wrap(head + txt, F(SANS, 8.0), COLW4 - 15)
        for li, ln in enumerate(lines[:2]):
            if li == 0:
                text(cx + 15, cy, place + ':', F(SANSB, 8.0), INK)
                rest = ln[len(head):] if ln.startswith(head) else ln
                text(cx + 15 + tw(head, F(SANSB, 8.0)), cy, rest, F(SANS, 8.0), INK)
            else:
                text(cx + 15, cy + 10, ln, F(SANS, 8.0), INK)
        cy += 21.0 if len(lines) > 1 else 11.0
    print(f'briefs column {ci + 1}: items {a + 14}–{b + 13}, bottom {cy:.0f}')

# ---------------- counted tickers + date check + legend ----------------
text(14, 892, 'ALSO COUNTED', F(SANSB, 8), RED)
text(96, 892, '12,254 Ebola cases in DR Congo (AFP) · 683rd Long March flight (Xinhua) · 3M+ US air travellers expected Sunday (TSA via USA Today) · Ecuador turnout tops 80% (CNE)', F(SANS, 8.5), INK)
text(14, 926, 'COUNTED ON SUNDAY', F(SANSB, 8), RED)
text(118, 926, '217 ships wait east of Hormuz (JMIC) · 5,280 US flights delayed, 123 cancelled (FlightAware) · 6,025 Ebola deaths in DR Congo (AFP) · 2,500 migrants now on Crete (Reuters)', F(SANS, 8.5), INK)
DY = 942
rect(14, DY, 996, 24, fill=(250, 246, 234), outline=LINE, width=1)
text(22, DY + 7, 'DATE CHECK', F(SANSB, 8.5), RED)
block(96, DY + 7, "Not Sunday's news: Sat 28: Taiwan votes · Victoria votes · Kunar blast · Myanmar air strikes · La Guaira quake · Libertadores final · Falklands ruling. Mon 30: Duterte trial; Iran claims a 3rd tanker.", F(SANS, 8.5), 906, 11, INK, 1)
LY = 978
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
