#!/usr/bin/env python3
"""THE WORLD IN ONE DAY — Sunday 29 November 2026. Drawn at 2048, downscaled to 1024 (LANCZOS)."""
from PIL import Image, ImageDraw, ImageFont
import sys

SS = 2
W = 1024 * SS
PAPER = (247, 243, 233); INK = (20, 35, 46); NAVY = (22, 50, 74); RED = (179, 52, 42)
GOLD = (193, 154, 31); CREAM = (255, 252, 244); GREY = (96, 104, 110); LINE = (178, 170, 152)
FD = '/usr/share/fonts/truetype/dejavu/'
def F(name, size): return ImageFont.truetype(FD + name, size * SS)
SANS = 'DejaVuSans.ttf'; SANSB = 'DejaVuSans-Bold.ttf'; SERIF = 'DejaVuSerif.ttf'; SERIFB = 'DejaVuSerif-Bold.ttf'

img = Image.new('RGB', (W, W), PAPER)
d = ImageDraw.Draw(img)

def rect(x, y, w, h, fill=None, outline=None, width=1):
    d.rectangle([x * SS, y * SS, (x + w) * SS, (y + h) * SS], fill=fill, outline=outline, width=width * SS)
def line(x1, y1, x2, y2, fill=INK, width=1):
    d.line([x1 * SS, y1 * SS, x2 * SS, y2 * SS], fill=fill, width=width * SS)
def text(x, y, s, font, fill=INK, anchor='la'):
    d.text((x * SS, y * SS), s, font=font, fill=fill, anchor=anchor)
def tw(s, font):
    return d.textlength(s, font=font) / SS
def wrap(s, font, maxw):
    words = s.split(); out = []; cur = ''
    for wd in words:
        t = (cur + ' ' + wd).strip()
        if tw(t, font) <= maxw: cur = t
        else:
            if cur: out.append(cur)
            cur = wd
    if cur: out.append(cur)
    return out
def block(x, y, s, font, maxw, lh, fill=INK, maxlines=None):
    lines = wrap(s, font, maxw)
    if maxlines and len(lines) > maxlines:
        print(f'AUDIT-OVERFLOW: "{s[:40]}..." needs {len(lines)} lines > {maxlines}', file=sys.stderr)
    for i, ln in enumerate(lines[:maxlines] if maxlines else lines):
        text(x, y + i * lh, ln, font, fill)
    return len(lines)

# ---------------- header ----------------
text(14, 12, 'THE WORLD IN ONE DAY', F(SANSB, 11), NAVY)
text(1010, 12, '50 STORIES · 13 REGIONS · 13 DRAWN SCENES · ALL HAPPENED OR FIRST REPORTED SUN 29 NOV 2026', F(SANSB, 8.5), GREY, 'ra')
line(14, 27, 1010, 27, NAVY, 2)
text(512, 33, 'Sunday 29 November 2026', F(SERIFB, 47), INK, 'ma')
rect(14, 82, 996, 21, fill=RED)
text(512, 86, 'Spain swings right · Iran claims two tankers mined in Hormuz · Zelensky offers a front-line ceasefire', F(SERIF, 12.5), (255, 255, 255), 'ma')

# ---------------- timeline ----------------
tl = [('11:00', 'Swiss polls shut'), ('15:47', 'Cygnus launch'), ('19:00', 'Spain polls shut'),
      ('21:21', 'Shenzhou lands'), ('about 22:00', 'Italy win Davis Cup'), ('22:00', 'Ecuador polls shut')]
text(14, 108, 'SUNDAY IN UTC', F(SANSB, 8.5), RED)
x = 108
for tme, ev in tl:
    text(x, 108, tme, F(SANSB, 9), NAVY)
    w1 = tw(tme, F(SANSB, 9))
    text(x + w1 + 4, 108, ev, F(SANS, 9), INK)
    x += w1 + 4 + tw(ev, F(SANS, 9)) + 16
line(14, 124, 1010, 124, LINE, 1)

# ---------------- hero: Spain ----------------
HX, HY, HW, HH = 14, 130, 586, 208
rect(HX, HY, HW, HH, fill=CREAM, outline=NAVY, width=2)
# parliament scene (left part of hero)
SX, SY, SW, SH = HX + 8, HY + 8, 218, 130
rect(SX, SY, SW, SH, fill=(214, 226, 233))
# seat semicircle gauge: PP+UPN share arc
cx, cy, r = SX + SW / 2, SY + SH - 16, 86
cols = [(134, (43, 84, 150)), (116, (196, 60, 48)), (52, (90, 160, 60)), (48, (150, 150, 150))]
start = 180.0
for seats, col in cols:
    sweep = 180.0 * seats / 350
    d.pieslice([(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS], start, start + sweep, fill=col)
    start += sweep
d.pieslice([(cx - 44) * SS, (cy - 44) * SS, (cx + 44) * SS, (cy + 44) * SS], 180, 360, fill=(214, 226, 233))
rect(cx - r, cy - 2, 2 * r, 4, fill=(214, 226, 233))
text(cx, cy - 38, '186', F(SERIFB, 27), INK, 'ma')
text(cx, cy - 13, 'of 350 seats', F(SANS, 8.5), GREY, 'ma')
text(SX + 4, SY + SH + 6, 'Turnout 79.5% — highest since 1982', F(SANS, 9), INK)
# seat-math stat cells under the scene (fills the hero's lower-left)
for i, (lab, val) in enumerate([('PP + VOX', '186'), ('MAJORITY', '176'), ('MARGIN', '+10')]):
    cx0 = SX + i * 72
    rect(cx0, SY + SH + 22, 66, 30, fill=(238, 233, 216), outline=LINE, width=1)
    text(cx0 + 33, SY + SH + 25, lab, F(SANSB, 7), GREY, 'ma')
    text(cx0 + 33, SY + SH + 35, val, F(SERIFB, 14), NAVY, 'ma')
# hero text (right part)
TX = HX + 238; TW = HW - 250
text(TX, HY + 8, 'MADRID · EUROPE · ELECTION', F(SANSB, 9), RED)
block(TX, HY + 22, "Spain's right wins 186 of 350 seats; Sánchez concedes", F(SERIFB, 21), TW, 25, INK, 3)
text(TX, HY + 100, 'SEATS IN CONGRESS · 99.7% COUNTED · INTERIOR MINISTRY', F(SANSB, 8), GREY)
# seat bars
bars = [('PP 132 + UPN 2', 134, (43, 84, 150)), ('PSOE 116', 116, (196, 60, 48)), ('Vox 52', 52, (90, 160, 60)), ('Others 48', 48, (150, 150, 150))]
by = HY + 116
for label, seats, col in bars:
    text(TX, by, label, F(SANSB, 8.5), INK)
    bw = (seats / 350) * (TW - 118)
    rect(TX + 86, by + 1, bw, 8, fill=col)
    by += 13
majx = TX + 86 + (176 / 350) * (TW - 118)
line(majx, HY + 112, majx, HY + 164, RED, 1)
text(majx + 4, HY + 116, 'majority 176', F(SANS, 7.5), RED)
block(TX, HY + 170, 'WHY IT MATTERS  Ends Sánchez\u2019s 8 years in power. PP + Vox pass the 176-seat majority; Congress meets 23 Dec.', F(SANS, 9), TW, 12, INK, 2)
text(TX, HY + HH - 12, '19:00 UTC polls close · Interior Ministry · RTE · Reuters', F(SANS, 7.5), GREY)
chip_w = tw('OFFICIAL', F(SANSB, 8)) + 10
rect(HX + HW - chip_w - 8, HY + 8, chip_w, 13, fill=(43, 84, 150))
text(HX + HW - chip_w - 3, HY + 10.5, 'OFFICIAL', F(SANSB, 8), (255, 255, 255))

# ---------------- map (right column) ----------------
MX, MY, MW, MH = 608, 130, 402, 130
rect(MX, MY, MW, MH, fill=(238, 233, 216), outline=LINE, width=1)
text(MX + 8, MY + 5, 'WHERE IT HAPPENED', F(SANSB, 9), NAVY)
text(MX + MW - 8, MY + 5, 'pins = picture numbers', F(SANS, 8), GREY, 'ra')
# world map: continent polygons from rough lon/lat coastlines
def LL(lon, lat):
    return (MX + (lon + 170) / 360 * MW, MY + 18 + (78 - lat) / 130 * (MH - 46))
NA = [(-168,66),(-150,70),(-130,70),(-115,72),(-100,73),(-90,78),(-82,72),(-86,66),(-80,62),(-76,60),(-68,58),(-60,52),(-56,50),(-64,44),(-70,42),(-74,39),(-76,34),(-80,31),(-81,25),(-84,30),(-90,29),(-97,28),(-97,25),(-94,17),(-87,13),(-79,9),(-83,15),(-90,15),(-97,16),(-104,20),(-110,24),(-114,29),(-120,34),(-124,42),(-125,48),(-132,55),(-150,60),(-162,60)]
SA = [(-79,9),(-75,11),(-68,11),(-61,9),(-54,6),(-50,0),(-44,-3),(-35,-8),(-39,-14),(-40,-21),(-48,-27),(-53,-34),(-58,-39),(-62,-42),(-65,-46),(-67,-51),(-69,-54),(-71,-53),(-73,-47),(-73,-39),(-72,-31),(-70,-19),(-74,-15),(-78,-8),(-80,-4),(-80,1),(-77,4)]
AF = [(-17,15),(-10,29),(-6,35),(0,36),(10,37),(11,34),(20,32),(30,31),(33,30),(35,27),(38,21),(40,15),(43,12),(48,11),(51,12),(46,5),(42,-2),(40,-9),(40,-16),(37,-21),(35,-25),(31,-29),(27,-34),(20,-35),(18,-33),(16,-28),(14,-19),(12,-13),(13,-6),(9,-1),(9,4),(-8,5),(-13,8),(-17,12)]
EU = [(-9,44),(-9,37),(-6,36),(-2,37),(0,39),(3,42),(7,44),(10,44),(13,41),(16,38),(19,40),(16,44),(14,45),(19,46),(21,42),(23,40),(26,39),(23,36),(27,35),(30,36),(36,36),(37,31),(40,31),(44,38),(48,39),(49,44),(53,47),(55,51),(60,55),(66,60),(70,66),(75,70),(85,72),(95,75),(105,77),(115,73),(125,72),(135,71),(145,72),(155,70),(165,69),(178,66),(178,64),(170,60),(162,58),(157,51),(150,45),(142,42),(140,38),(135,35),(129,33),(126,38),(122,37),(120,32),(122,28),(118,24),(110,20),(108,14),(105,8),(102,6),(100,9),(98,13),(95,16),(92,16),(89,22),(86,20),(80,14),(77,8),(76,10),(73,18),(70,22),(66,25),(60,25),(56,26),(51,27),(49,30),(50,25),(55,24),(58,22),(56,18),(52,15),(45,12),(43,12),(40,15),(38,21),(35,27),(34,28),(36,36),(30,36),(27,37),(22,37),(18,40),(12,44),(8,44),(3,43),(-2,44),(-2,49),(-5,48),(-1,50),(2,51),(5,53),(8,54),(8,57),(11,58),(18,56),(21,55),(24,58),(24,61),(21,65),(18,69),(12,70),(5,68),(5,62),(8,57),(5,55),(0,52),(-3,49),(-6,44)]
for poly in (NA, SA, AF, EU):
    d.polygon([(LL(lon, lat)[0] * SS, LL(lon, lat)[1] * SS) for (lon, lat) in poly], fill=(203, 196, 168))
d.ellipse([LL(112, -2)[0] * SS, LL(112, 4)[1] * SS, LL(128, -10)[0] * SS, LL(128, -2)[1] * SS], fill=(203, 196, 168))
d.ellipse([LL(114, -16)[0] * SS, LL(114, -11)[1] * SS, LL(148, -34)[0] * SS, LL(148, -16)[1] * SS], fill=(203, 196, 168))
d.ellipse([LL(166, -38)[0] * SS, LL(166, -34)[1] * SS, LL(176, -46)[0] * SS, LL(176, -38)[1] * SS], fill=(203, 196, 168))
pins = {1:(-3.7,40.4),2:(56.5,26.5),3:(30.5,50.4),4:(112,42),5:(5.0,49.0),6:(35.2,31.8),7:(66,29.2),
        8:(30,13.5),9:(24.8,35.3),10:(90.5,24),11:(11.3,44.5),12:(-78.5,-0.2),13:(-80.6,28.5)}
for n, (lon, lat) in pins.items():
    px, py = LL(lon, lat)
    d.ellipse([(px - 6) * SS, (py - 6) * SS, (px + 6) * SS, (py + 6) * SS], fill=RED)
    text(px, py - 4.5, str(n), F(SANSB, 7), (255, 255, 255), 'ma')
for lab, lon, lat in [('NORTH AMERICA', -102, 57), ('SOUTH AMERICA', -61, -24), ('EUROPE', 16, 53), ('AFRICA', 20, 4), ('ASIA', 96, 50), ('OCEANIA', 141, -29)]:
    lx, ly = LL(lon, lat)
    text(lx, ly, lab, F(SANSB, 6.5), (168, 160, 138), 'ma')
leg = ['1 Madrid  2 Hormuz  3 Kyiv  4 Inner Mongolia  5 Bern  6 Jerusalem  7 Kohlu  8 West Kordofan  9 Crete  10 Shariatpur  11 Bologna  12 Quito  13 Cape Canaveral']
block(MX + 8, MY + MH - 26, leg[0], F(SANS, 8), MW - 16, 11, INK, 2)

# KPI strip under hero+map
KPIS = [('186', 'of 350 seats: PP bloc + Vox'), ('101 / 140', 'Russian drones downed, Kyiv says'),
        ('~1,700', 'reach Crete in 48 hours'), ('54.3%', 'Swiss yes on arms exports'),
        ('189 days', 'in orbit for Shenzhou crew'), ('4th', 'straight Davis Cup for Italy')]
KY = 346; KW = 996 / 6
for i, (big, small) in enumerate(KPIS):
    kx = 14 + i * KW
    if i: line(kx, KY + 2, kx, KY + 30, LINE, 1)
    text(kx + 8, KY, big, F(SERIFB, 19), NAVY)
    block(kx + 8, KY + 24, small, F(SANS, 8), KW - 14, 10, GREY, 1)
line(14, KY + 38, 1010, KY + 38, LINE, 1)

# ---------------- mosaic tiles ----------------
def scene_canvas(w, h, bg):
    t = Image.new('RGB', (int(w * SS), int(h * SS)), bg)
    return t, ImageDraw.Draw(t)

def draw_tanker(t, dr, w, h):
    dr.rectangle([0, h * SS * 0.62, w * SS, h * SS], fill=(70, 110, 140))
    dr.polygon([(w*SS*0.12, h*SS*0.62), (w*SS*0.88, h*SS*0.62), (w*SS*0.80, h*SS*0.78), (w*SS*0.20, h*SS*0.78)], fill=(40, 40, 44))
    dr.rectangle([w*SS*0.22, h*SS*0.44, w*SS*0.72, h*SS*0.62], fill=(120, 60, 40))
    dr.rectangle([w*SS*0.74, h*SS*0.34, w*SS*0.84, h*SS*0.62], fill=(90, 90, 96))
    dr.ellipse([w*SS*0.55, h*SS*0.10, w*SS*0.75, h*SS*0.30], outline=(179, 52, 42), width=2 * SS)
    dr.line([w*SS*0.65, h*SS*0.30, w*SS*0.65, h*SS*0.44], fill=(179, 52, 42), width=2 * SS)

def draw_drones(t, dr, w, h):
    dr.rectangle([0, 0, w * SS, h * SS], fill=(38, 52, 74))
    for (fx, fy, s) in [(0.18, 0.30, 1.0), (0.45, 0.20, 0.8), (0.68, 0.34, 1.1), (0.85, 0.18, 0.7)]:
        cx, cy = w * SS * fx, h * SS * fy
        dr.line([cx - 9*s*SS, cy, cx + 9*s*SS, cy], fill=(230, 230, 230), width=2 * SS)
        dr.line([cx, cy - 5*s*SS, cx, cy + 5*s*SS], fill=(230, 230, 230), width=2 * SS)
        dr.ellipse([cx - 2*SS, cy - 2*SS, cx + 2*SS, cy + 2*SS], fill=(255, 200, 80))
    dr.polygon([(0, h*SS), (w*SS*0.3, h*SS*0.66), (w*SS*0.55, h*SS), ], fill=(24, 34, 48))
    dr.polygon([(w*SS*0.5, h*SS), (w*SS*0.8, h*SS*0.6), (w*SS, h*SS)], fill=(24, 34, 48))

def draw_capsule(t, dr, w, h):
    dr.rectangle([0, 0, w * SS, h * SS], fill=(196, 178, 138))
    for i in range(7):
        dr.line([0, (h*0.15 + i*h*0.12) * SS, w * SS, (h*0.05 + i*h*0.12) * SS], fill=(178, 158, 118), width=2 * SS)
    cx, cy = w * SS * 0.5, h * SS * 0.42
    dr.polygon([(cx - 16*SS, cy + 12*SS), (cx + 16*SS, cy + 12*SS), (cx + 9*SS, cy - 12*SS), (cx - 9*SS, cy - 12*SS)], fill=(240, 240, 240), outline=(120, 120, 120))
    dr.line([cx - 9*SS, cy - 12*SS, cx - 26*SS, cy - 30*SS], fill=(200, 60, 40), width=2 * SS)
    dr.line([cx + 9*SS, cy - 12*SS, cx + 26*SS, cy - 30*SS], fill=(200, 60, 40), width=2 * SS)
    dr.ellipse([cx - 26*SS, cy - 40*SS, cx - 4*SS, cy - 28*SS], fill=(200, 60, 40))
    dr.ellipse([cx + 4*SS, cy - 40*SS, cx + 26*SS, cy - 28*SS], fill=(200, 60, 40))

def draw_ballot(t, dr, w, h, cross=True):
    dr.rectangle([0, 0, w * SS, h * SS], fill=(240, 238, 230))
    dr.rectangle([w*SS*0.30, h*SS*0.30, w*SS*0.70, h*SS*0.82], fill=(255, 255, 255), outline=(150, 150, 150))
    if cross:
        dr.rectangle([w*SS*0.44, h*SS*0.38, w*SS*0.56, h*SS*0.74], fill=(210, 40, 40))
        dr.rectangle([w*SS*0.36, h*SS*0.50, w*SS*0.64, h*SS*0.62], fill=(210, 40, 40))
    else:
        dr.line([w*SS*0.38, h*SS*0.58, w*SS*0.48, h*SS*0.70], fill=(40, 130, 60), width=3 * SS)
        dr.line([w*SS*0.48, h*SS*0.70, w*SS*0.64, h*SS*0.40], fill=(40, 130, 60), width=3 * SS)
    dr.rectangle([w*SS*0.24, h*SS*0.82, w*SS*0.76, h*SS*0.90], fill=(90, 90, 96))

def draw_shield(t, dr, w, h):
    dr.rectangle([0, 0, w * SS, h * SS], fill=(214, 222, 228))
    cx, cy = w * SS * 0.5, h * SS * 0.5
    dr.polygon([(cx - 18*SS, cy - 18*SS), (cx + 18*SS, cy - 18*SS), (cx + 18*SS, cy + 4*SS), (cx, cy + 22*SS), (cx - 18*SS, cy + 4*SS)], fill=(43, 84, 150))
    dr.polygon([(cx - 12*SS, cy - 12*SS), (cx + 12*SS, cy - 12*SS), (cx + 12*SS, cy + 2*SS), (cx, cy + 15*SS), (cx - 12*SS, cy + 2*SS)], fill=(240, 240, 240))
    dr.ellipse([cx - 5*SS, cy - 8*SS, cx + 5*SS, cy + 2*SS], fill=(193, 154, 31))

def draw_trucks(t, dr, w, h):
    dr.rectangle([0, 0, w * SS, h * SS], fill=(206, 188, 152))
    dr.polygon([(0, h*SS*0.55), (w*SS*0.4, h*SS*0.2), (w*SS*0.75, h*SS*0.55)], fill=(176, 154, 116))
    dr.rectangle([0, h*SS*0.72, w*SS, h*SS], fill=(150, 128, 92))
    for fx in (0.30, 0.62):
        bx = w * SS * fx
        dr.rectangle([bx, h*SS*0.55, bx + 34*SS, h*SS*0.72], fill=(60, 60, 66))
        dr.rectangle([bx + 34*SS, h*SS*0.60, bx + 44*SS, h*SS*0.72], fill=(90, 90, 96))
        dr.ellipse([bx + 4*SS, h*SS*0.70, bx + 13*SS, h*SS*0.79], fill=(20, 20, 20))
        dr.ellipse([bx + 28*SS, h*SS*0.70, bx + 37*SS, h*SS*0.79], fill=(20, 20, 20))

def draw_market(t, dr, w, h):
    dr.rectangle([0, 0, w * SS, h * SS], fill=(226, 206, 170))
    for fx, col in [(0.16, (170, 80, 50)), (0.46, (80, 120, 90)), (0.74, (90, 100, 160))]:
        bx = w * SS * fx
        dr.polygon([(bx, h*SS*0.42), (bx + 30*SS, h*SS*0.42), (bx + 24*SS, h*SS*0.28), (bx + 6*SS, h*SS*0.28)], fill=col)
        dr.rectangle([bx + 4*SS, h*SS*0.42, bx + 26*SS, h*SS*0.78], fill=(120, 100, 76))
    dr.ellipse([w*SS*0.44, h*SS*0.08, w*SS*0.54, h*SS*0.20], fill=(90, 90, 96))
    dr.line([w*SS*0.49, h*SS*0.20, w*SS*0.49, h*SS*0.30], fill=(90, 90, 96), width=2 * SS)

def draw_boat(t, dr, w, h):
    dr.rectangle([0, 0, w * SS, h * SS], fill=(86, 128, 158))
    for i in range(4):
        dr.arc([ (i*0.25 - 0.05) * w*SS, h*SS*0.72, (i*0.25 + 0.2) * w*SS, h*SS*0.92], 0, 180, fill=(230, 240, 245), width=2 * SS)
    dr.polygon([(w*SS*0.16, h*SS*0.62), (w*SS*0.84, h*SS*0.62), (w*SS*0.74, h*SS*0.76), (w*SS*0.26, h*SS*0.76)], fill=(150, 60, 40))
    for fx in (0.34, 0.46, 0.58):
        dr.ellipse([w*SS*fx, h*SS*0.44, w*SS*fx + 7*SS, h*SS*0.44 + 7*SS], fill=(240, 200, 150))
        dr.rectangle([w*SS*fx, h*SS*0.44 + 7*SS, w*SS*fx + 7*SS, h*SS*0.62], fill=(60, 90, 140))

def draw_bridge(t, dr, w, h):
    dr.rectangle([0, 0, w * SS, h * SS], fill=(170, 196, 210))
    dr.rectangle([0, h*SS*0.66, w*SS, h*SS], fill=(90, 130, 100))
    dr.rectangle([0, h*SS*0.52, w*SS, h*SS*0.60], fill=(110, 110, 116))
    for fx in (0.1, 0.45, 0.8):
        dr.rectangle([w*SS*fx, h*SS*0.60, w*SS*fx + 8*SS, h*SS*0.85], fill=(90, 90, 96))
    dr.polygon([(w*SS*0.42, h*SS*0.30), (w*SS*0.58, h*SS*0.30), (w*SS*0.52, h*SS*0.52), (w*SS*0.48, h*SS*0.52)], fill=(196, 60, 48))

def draw_tennis(t, dr, w, h):
    dr.rectangle([0, 0, w * SS, h * SS], fill=(64, 110, 74))
    dr.rectangle([w*SS*0.08, h*SS*0.14, w*SS*0.92, h*SS*0.88], fill=(70, 130, 180))
    dr.line([w*SS*0.5, h*SS*0.14, w*SS*0.5, h*SS*0.88], fill=(255, 255, 255), width=2 * SS)
    dr.line([w*SS*0.08, h*SS*0.5, w*SS*0.92, h*SS*0.5], fill=(30, 30, 30), width=3 * SS)
    dr.ellipse([w*SS*0.62, h*SS*0.26, w*SS*0.68, h*SS*0.34], fill=(220, 230, 90))
    dr.ellipse([w*SS*0.24, h*SS*0.62, w*SS*0.34, h*SS*0.72], outline=(240, 240, 240), width=2 * SS)

def draw_rocket(t, dr, w, h):
    dr.rectangle([0, 0, w * SS, h * SS], fill=(40, 56, 84))
    cx = w * SS * 0.5
    dr.polygon([(cx - 8*SS, h*SS*0.62), (cx + 8*SS, h*SS*0.62), (cx + 8*SS, h*SS*0.22), (cx, h*SS*0.08), (cx - 8*SS, h*SS*0.22)], fill=(235, 235, 235))
    dr.polygon([(cx - 8*SS, h*SS*0.50), (cx - 18*SS, h*SS*0.68), (cx - 8*SS, h*SS*0.68)], fill=(196, 60, 48))
    dr.polygon([(cx + 8*SS, h*SS*0.50), (cx + 18*SS, h*SS*0.68), (cx + 8*SS, h*SS*0.68)], fill=(196, 60, 48))
    dr.polygon([(cx - 5*SS, h*SS*0.68), (cx + 5*SS, h*SS*0.68), (cx, h*SS*0.92)], fill=(255, 170, 60))
    dr.rectangle([0, h*SS*0.90, w*SS, h*SS], fill=(24, 32, 44))

CHIPCOL = {'OFFICIAL': (43, 84, 150), 'CONFIRMED': (40, 130, 60), 'REPORTED': (196, 130, 40), 'CLAIM': (179, 52, 42)}
TILES = [
    (2, 'CLAIM', '2 TANKERS, IRAN SAYS', draw_tanker, 'MIDDLE EAST · Strait of Hormuz', "Iran says 2 tankers hit mines in Hormuz", 'Not verified: the US says the main lanes are clear', 'Sun 29 Nov · Tasnim · Al Jazeera · CENTCOM'),
    (3, 'CONFIRMED', 'CEASEFIRE OFFER', draw_drones, 'EASTERN EUROPE · Kyiv', 'Zelensky offers a front-line ceasefire', '"A very big compromise," he says', 'Sun 29 Nov · Al Jazeera · Kyiv Post'),
    (4, 'OFFICIAL', 'LANDED 21:21 UTC', draw_capsule, 'SPACE · Inner Mongolia', "Shenzhou-23 lands in Inner Mongolia", "Pakistan's first astronaut aboard; 189 days up for two crew", '21:21 UTC landing · Xinhua · CMSA'),
    (5, 'OFFICIAL', '54.3% YES', lambda t, dr, w, h: draw_ballot(t, dr, w, h, True), 'EUROPE · Bern', 'Swiss voters ease limits on arms exports', 'Fireworks curbs pass too; the pension VAT rise fails', '11:00 UTC polls close · FSO · swissinfo'),
    (6, 'OFFICIAL', 'PILOT APPROVED', draw_shield, 'MIDDLE EAST · Jerusalem', 'Israel backs Gaza force pilot deployment', 'Its task: disarm Hamas. Ben-Gvir votes no', 'Sun 29 Nov · Reuters · France 24'),
    (7, 'CONFIRMED', '11 MINERS KILLED', draw_trucks, 'SOUTH ASIA · Kohlu, Pakistan', 'Gunmen kill 11 coal miners in Balochistan', '11 dead, taken from two trucks, police say', 'Sun 29 Nov · Reuters · Dawn'),
    (8, 'REPORTED', '14 KILLED', draw_market, 'NORTH AFRICA · West Kordofan', 'Drone strikes kill 14 civilians in Sudan', '8 dead in a car, 6 in a restaurant; the army denies it', 'Sun 29 Nov · AFP · Sudan Tribune'),
    (9, 'OFFICIAL', '~1,700 IN 48 HOURS', draw_boat, 'EUROPE · Crete, Greece', "About 1,700 reach Crete in 48 hours", '190 rescued on Sunday; some 2,500 now on the island', 'Sun 29 Nov · Reuters · Kathimerini'),
    (10, 'CONFIRMED', '2 KILLED', draw_bridge, 'SOUTH ASIA · Shariatpur', 'Lockdown clashes kill 2 in Bangladesh', '2 dead as the banned Awami League\u2019s 48-hour lockdown begins', 'Sun 29 Nov · Dhaka Tribune · TBS'),
    (11, 'OFFICIAL', 'ITALY 2–1 SPAIN', draw_tennis, 'EUROPE · Bologna', 'Italy beat Spain: 4th Davis Cup in a row', '2–1 final win; their fourth title in a row', 'about 22:00 UTC title win · ITF · Tennis Majors'),
    (12, 'CONFIRMED', 'MUÑOZ LEADS', lambda t, dr, w, h: draw_ballot(t, dr, w, h, False), 'LATIN AMERICA · Quito', 'Ecuador votes; Quito mayor Muñoz leads', 'About 40% with most tallies counted; turnout tops 80%', '22:00 UTC polls close · CNE · Primicias'),
    (13, 'OFFICIAL', 'LAUNCHED 15:47 UTC', draw_rocket, 'NORTH AMERICA · Cape Canaveral', 'SpaceX sends Cygnus XL cargo ship to ISS', 'About 11,000 lb of cargo; due at the ISS 1 Dec', '15:47 UTC launch · NASA · SpaceX'),
]
TX0, TY0, TW2, TH2, GAP = 14, 390, 159, 146, 8.4
for idx, (num, chip, chip2, drawfn, kicker, head, body, src) in enumerate(TILES):
    col, row = idx % 6, idx // 6
    x = TX0 + col * (TW2 + GAP); y = TY0 + row * (TH2 + GAP)
    rect(x, y, TW2, TH2, fill=CREAM, outline=LINE, width=1)
    d.ellipse([(x + 5) * SS, (y + 5) * SS, (x + 19) * SS, (y + 19) * SS], fill=NAVY)
    text(x + 12, y + 7.5, str(num), F(SANSB, 8.5), (255, 255, 255), 'ma')
    cw = tw(chip, F(SANSB, 7.5)) + 8
    rect(x + TW2 - cw - 5, y + 5, cw, 12, fill=CHIPCOL[chip])
    text(x + TW2 - cw - 1, y + 7.5, chip, F(SANSB, 7.5), (255, 255, 255))
    text(x + 22, y + 6.5, chip2, F(SANSB, 7.5), INK)
    t, dr = scene_canvas(TW2 - 10, 44, (230, 228, 218))
    drawfn(t, dr, TW2 - 10, 44)
    img.paste(t, (int((x + 5) * SS), int((y + 21) * SS)))
    text(x + 5, y + 69, kicker, F(SANSB, 7), RED)
    block(x + 5, y + 79, head, F(SERIFB, 11), TW2 - 10, 13.5, INK, 2)
    block(x + 5, y + 107, body, F(SANS, 8.3), TW2 - 10, 10.5, INK, 2)
    text(x + 5, y + TH2 - 11, src, F(SANS, 7.3), GREY)

# ---------------- briefs ----------------
BY = 700
line(14, BY - 6, 1010, BY - 6, NAVY, 2)
text(14, BY, 'ALSO ON SUNDAY 29 NOVEMBER', F(SANSB, 10.5), NAVY)
text(240, BY + 1, '37 more stories, each with its source', F(SANS, 9.5), GREY)
text(1010, BY + 1, 'SCOREBOARD  Arsenal 2–2 Man City · Everton 1–1 Liverpool · Deportivo 1–5 Barcelona · Como 3–0 Juventus', F(SANSB, 8.5), NAVY, 'ra')
BRIEFS = [
    ('Kyiv', '101 of 140 Russian drones downed (Air Force)'),
    ('Ukraine', 'Russian strikes hit at least 3 (AP)'),
    ('Moscow', 'says it downed 1,017 drones CLAIM (MoD)'),
    ('Russia', 'drones hit a rubber factory (Kyiv Independent)'),
    ('Albania', 'second day of street clashes (Euronews)'),
    ('Moldova', 'Gagauzia elects a governor (Moldova 1)'),
    ('Vatican', 'Pope Leo XIV opens Advent (Vatican News)'),
    ('Israel', 'Netanyahu–Eisenkot talks fail (Reuters)'),
    ('Riyadh', 'says it downed 3 missiles CLAIM (Coalition)'),
    ('Pakistan', 'to send troops to Saudi Arabia (Reuters)'),
    ('Gulf', 'US destroys an Iran mine-laying vessel (CENTCOM)'),
    ('Iran', 'says US drone hit a fishing boat CLAIM (Xinhua)'),
    ('Jordan', 'church attack toll rises to 10 (Petra)'),
    ('Hormuz', 'about 217 ships wait east of the strait (JMIC)'),
    ('DR Congo', 'Ebola deaths pass 6,000 (AFP)'),
    ('Karachi', 'building collapse toll rises to 16 (Dawn)'),
    ('India', 'highway crash kills 13 pilgrims (Police)'),
    ('Bondi', 'hero Ahmed Al-Ahmed gets the Cross of Valour (Australia)'),
    ('Seoul', 'Kim–Xi summit not confirmed (Korea Times)'),
    ('China', 'rocket puts 4 satellites in orbit (Xinhua)'),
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
    ('Tennis', 'Musetti & Vavassori win the deciding doubles 6-2 7-5 (ITF)'),
    ('Rugby', 'France beat South Africa 40–34 (AP)'),
    ('MotoGP', 'Fernandez wins in Valencia (MotoGP)'),
    ('Chess', 'Sindarov leads Gukesh 3–2 in Geneva (FIDE)'),
    ('Formula 1', 'Antonelli wins Qatar Grand Prix (F1)'),
    ('Cricket', 'NZ lead India by 243 runs (Cricinfo)'),
    ('Skiing', "Shiffrin's 100th slalom podium (AP)"),
]
COLW = 324; COLS = 3
def brief_h(b):
    return 21.5 if len(wrap(f'{b[0]}: ' + b[1], F(SANS, 8.3), COLW - 16)) > 1 else 11.5
hs = [brief_h(b) for b in BRIEFS]
# choose two split points (order preserved) minimising the tallest column
best = None
for s1 in range(1, len(BRIEFS) - 1):
    for s2 in range(s1 + 1, len(BRIEFS)):
        m = max(sum(hs[:s1]), sum(hs[s1:s2]), sum(hs[s2:]))
        if best is None or m < best[0]: best = (m, s1, s2)
_, S1, S2 = best
spans = [(0, S1), (S1, S2), (S2, len(BRIEFS))]
for ci, (a, b) in enumerate(spans):
    cx = 14 + ci * (COLW + 12)
    cy = BY + 18
    for k in range(a, b):
        place, txt = BRIEFS[k]
        num = 14 + k
        text(cx, cy, str(num), F(SANSB, 8.3), RED)
        head = f'{place}: '
        lines = wrap(head + txt, F(SANS, 8.3), COLW - 16)
        for li, ln in enumerate(lines[:2]):
            if li == 0:
                text(cx + 16, cy, place + ':', F(SANSB, 8.3), INK)
                rest = ln[len(head):] if ln.startswith(head) else ln
                text(cx + 16 + tw(head, F(SANSB, 8.3)), cy, rest, F(SANS, 8.3), INK)
            else:
                text(cx + 16, cy + 10.5, ln, F(SANS, 8.3), INK)
        cy += 21.5 if len(lines) > 1 else 11.5
    print(f'briefs column {ci + 1}: items {a + 14}–{b + 13}, bottom {cy:.0f}')

# ---------------- counted ticker + date check + legend ----------------
text(14, 884, 'COUNTED ON SUNDAY', F(SANSB, 8), RED)
text(118, 884, '217 ships wait east of Hormuz (JMIC) · 5,280 US flights delayed, 123 cancelled (FlightAware) · 6,025 Ebola deaths in DR Congo (AFP) · 2,500 migrants now on Crete (Reuters)', F(SANS, 8.5), INK)
DY = 902
rect(14, DY, 996, 24, outline=RED, width=1)
text(20, DY + 6, 'DATE CHECK', F(SANSB, 9), RED)
block(96, DY + 6, 'Not Sunday\u2019s news: Sat 28: Taiwan, Victoria votes · Kunar blast · Myanmar air strikes · La Guaira quake · Libertadores final · Falklands ruling. Mon 30: Duterte trial; Iran claims a 3rd tanker.', F(SANS, 8.5), 900, 11, INK, 2)
LY = 934
for i, (lab, col) in enumerate([('OFFICIAL', 'an authority\u2019s word'), ('CONFIRMED', '2+ outlets'), ('REPORTED', 'witnesses or one outlet'), ('CLAIM', 'one side, unverified')]):
    lx = 14 + i * 190
    cw = tw(lab, F(SANSB, 8)) + 8
    rect(lx, LY, cw, 12, fill=CHIPCOL[lab])
    text(lx + 4, LY + 2, lab, F(SANSB, 8), (255, 255, 255))
    text(lx + cw + 5, LY + 2, col, F(SANS, 8), GREY)
text(1010, LY + 2, 'Times are UTC · "Sun 29 Nov" = hour not reported · all scenes are drawn', F(SANS, 8), GREY, 'ra')
# colophon band
rect(14, 958, 996, 44, fill=(238, 233, 216), outline=LINE, width=1)
text(22, 965, 'HOW THIS PAGE WAS MADE', F(SANSB, 8.5), NAVY)
block(22, 978, 'Every figure was checked against the day\u2019s reporting before a single line was drawn: Reuters · AP · AFP · Al Jazeera · Xinhua · the Swiss FSO · Spain\u2019s Interior Ministry · CENTCOM · JMIC · FlightAware · ITF · FIDE · F1. Where only one side spoke, the page says CLAIM.', F(SANS, 8.5), 980, 11, INK, 2)

img = img.resize((1024, 1024), Image.LANCZOS)
img.save('/home/hatch/workspace/makefun/news29/bot/entry.png')
print('saved entry.png', img.size)
