#!/usr/bin/env python3
"""Draw entry.png v2: "The Day in Pictures" for Thu 3 Dec 2026.

Own design, written in this session. Deterministic: fixed strings, fixed
geometry, no clock, no randomness. Output: 1024x1024 PNG.

v2 answers the v1 audit (dev rank #6,769/7,450): v1 was a 49-story text
grid whose map strip overlapped, whose blocks sat half-empty and whose
footer was clipped. v2 keeps the breadth but rebuilds the hierarchy:
3 big hero scenes + 10 drawn scenes (13 drawn scenes total, the shape
the live top 10 share) + 20 one-line "also today" items = 33 stories,
13 regions. Every scene is drawn flat from primitives; every label is
short; nothing overlaps; the footer sits fully inside the canvas.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "/home/hatch/workspace/makefun/bots/news-image-20261203-v2/entry.png"
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
F_SERIF = FONT_DIR + "DejaVuSerif-Bold.ttf"
F_SANS = FONT_DIR + "DejaVuSans.ttf"
F_SANS_B = FONT_DIR + "DejaVuSans-Bold.ttf"

PAPER = (253, 253, 248)
INK = (17, 17, 17)
MUTED = (74, 74, 74)
RED = (178, 28, 28)
NAVY = (30, 58, 95)
SKY = (214, 228, 240)
SEA = (38, 84, 124)
SAND = (238, 226, 200)
LINE = (150, 150, 140)
TINT_A = (235, 240, 247)
TINT_B = (247, 236, 232)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width; returns list of lines."""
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


def panel(d, x, y, w, h, tint):
    d.rectangle([x, y, x + w, y + h], fill=tint, outline=LINE, width=1)


# ------------------------------------------------------------------ scenes
# Each scene draws flat art inside box (x, y, w, h). No text inside art.

def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(203, 211, 222))
    # three buildings; the middle one hit, its top broken jagged, smoke above
    d.rectangle([x + 18, y + h - 62, x + 78, y + h], fill=(90, 98, 112))
    d.polygon([(x + 96, y + h), (x + 96, y + h - 70), (x + 112, y + h - 84),
               (x + 124, y + h - 68), (x + 140, y + h - 80),
               (x + 156, y + h - 64), (x + 168, y + h - 70), (x + 168, y + h)],
              fill=(70, 76, 90))
    d.rectangle([x + 188, y + h - 48, x + 238, y + h], fill=(110, 118, 132))
    for bx, by, s in [(x + 28, y + h - 52, 6), (x + 46, y + h - 40, 6),
                      (x + 198, y + h - 38, 6)]:
        d.rectangle([bx, by, bx + s, by + s], fill=(250, 220, 90))
    for cx, cy, r in [(x + 128, y + 22, 12), (x + 146, y + 12, 15),
                      (x + 118, y + 34, 10)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(232, 120, 40))


def scene_train(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(247, 236, 220))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(120, 110, 95))
    d.line([(x, y + h - 18), (x + w, y + h - 18)], fill=INK, width=2)
    for tx in range(x + 14, x + w - 10, 26):
        d.line([(tx, y + h - 26), (tx, y + h - 10)], fill=INK, width=2)
    # armoured train: red engine + two cars
    d.rounded_rectangle([x + 22, y + 34, x + 118, y + h - 30], radius=8,
                        fill=RED)
    d.rounded_rectangle([x + 126, y + 44, x + 196, y + h - 30], radius=6,
                        fill=(140, 40, 40))
    d.rounded_rectangle([x + 204, y + 44, x + 268, y + h - 30], radius=6,
                        fill=(140, 40, 40))
    for wx in (x + 34, x + 58, x + 82):
        d.rectangle([wx, y + 44, wx + 18, y + 62], fill=(190, 220, 240))
    d.ellipse([x + 40, y + h - 26, x + 56, y + h - 10], fill=INK)
    d.ellipse([x + 88, y + h - 26, x + 104, y + h - 10], fill=INK)


def scene_boat(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 238, 244))
    d.rectangle([x, y + h - 52, x + w, y + h], fill=SEA)
    for wy in (y + h - 44, y + h - 30, y + h - 16):
        d.arc([x + 10, wy - 8, x + 90, wy + 8], 180, 360, fill=(255, 255, 255),
              width=2)
        d.arc([x + 130, wy - 8, x + 210, wy + 8], 180, 360,
              fill=(255, 255, 255), width=2)
    # capsized boat: hull overturned and listing, mast fallen into the sea
    d.polygon([(x + 96, y + h - 44), (x + 206, y + h - 58),
               (x + 216, y + h - 40), (x + 118, y + h - 26)], fill=(60, 48, 40))
    d.line([(x + 150, y + h - 50), (x + 196, y + h - 14)], fill=INK, width=3)
    d.polygon([(x + 196, y + h - 14), (x + 210, y + h - 30),
               (x + 216, y + h - 16)], fill=(250, 250, 250))


def scene_parliament(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SAND)
    # dome + columns
    d.pieslice([x + w // 2 - 34, y + 8, x + w // 2 + 34, y + 76], 180, 360,
               fill=(176, 142, 90))
    d.rectangle([x + w // 2 - 38, y + 40, x + w // 2 + 38, y + h - 4],
                fill=(205, 178, 130))
    for cx in (x + w // 2 - 28, x + w // 2 - 6, x + w // 2 + 16):
        d.rectangle([cx, y + 46, cx + 10, y + h - 4], fill=(240, 228, 200))
    # small tricolour flag on the dome, inside the panel
    d.line([(x + w // 2, y + 10), (x + w // 2, y + 2)], fill=INK, width=2)
    d.rectangle([x + w // 2 + 1, y + 2, x + w // 2 + 20, y + 6],
                fill=(255, 153, 51))
    d.rectangle([x + w // 2 + 1, y + 6, x + w // 2 + 20, y + 10],
                fill=(255, 255, 255))
    d.rectangle([x + w // 2 + 1, y + 10, x + w // 2 + 20, y + 14],
                fill=(19, 136, 8))


def scene_ukraine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 244, 250))
    # Ukrainian flag (blue over yellow) with a red retaking arrow
    fx0, fy0, fx1, fy1 = x + 28, y + 14, x + w - 28, y + h - 12
    d.rectangle([fx0, fy0, fx1, (fy0 + fy1) // 2], fill=(40, 110, 200))
    d.rectangle([fx0, (fy0 + fy1) // 2, fx1, fy1], fill=(255, 215, 0))
    d.rectangle([fx0, fy0, fx1, fy1], outline=INK, width=1)
    d.line([(fx0 + 8, fy1 - 10), (fx1 - 16, fy0 + 12)], fill=RED, width=3)
    d.polygon([(fx1 - 16, fy0 + 12), (fx1 - 32, fy0 + 10),
               (fx1 - 22, fy0 + 24)], fill=RED)


def scene_satellite(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(12, 20, 38))
    for sx, sy in [(14, 10), (52, 26), (150, 8), (176, 40), (30, 48),
                   (120, 52), (88, 6)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(255, 255, 255))
    # Earth curve along the bottom, confined to this panel
    import math
    pts = [(x + t * w,
            y + h - 10 - 34 * math.sin(math.pi * t)) for t in
           [i / 24 for i in range(25)]]
    pts += [(x + w, y + h), (x, y + h)]
    d.polygon(pts, fill=(40, 110, 200))
    # satellite: gold body + blue solar wings + dish, above the Earth dome
    d.rectangle([x + 82, y + 12, x + 110, y + 34], fill=(220, 180, 60))
    d.rectangle([x + 44, y + 18, x + 82, y + 30], fill=(40, 90, 180))
    d.rectangle([x + 110, y + 18, x + 148, y + 30], fill=(40, 90, 180))
    d.line([(x + 96, y + 34), (x + 96, y + 44)], fill=(255, 255, 255), width=2)
    d.ellipse([x + 90, y + 44, x + 102, y + 50], fill=(255, 255, 255))


def scene_tanker(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 238, 244))
    d.rectangle([x, y + h - 34, x + w, y + h], fill=SEA)
    for wy in (y + h - 28, y + h - 16):
        d.arc([x + 10, wy - 6, x + 90, wy + 6], 180, 360,
              fill=(255, 255, 255), width=2)
        d.arc([x + 110, wy - 6, x + 190, wy + 6], 180, 360,
              fill=(255, 255, 255), width=2)
    # tanker hull + stacked containers + bridge tower
    d.polygon([(x + 12, y + h - 46), (x + w - 12, y + h - 46),
               (x + w - 22, y + h - 30), (x + 22, y + h - 30)],
              fill=(120, 40, 40))
    for i, col in enumerate([(40, 110, 200), (220, 180, 60), (60, 140, 90),
                             (200, 90, 40)]):
        d.rectangle([x + 24 + i * 34, y + h - 66, x + 54 + i * 34, y + h - 46],
                    fill=col)
    d.rectangle([x + w - 52, y + h - 68, x + w - 24, y + h - 46],
                fill=(240, 240, 240))
    for wy in (y + h - 62, y + h - 54):
        d.rectangle([x + w - 48, wy, x + w - 28, wy + 3], fill=(30, 58, 95))
    # small white patrol boat alongside
    d.polygon([(x + 18, y + h - 24), (x + 62, y + h - 24),
               (x + 54, y + h - 12), (x + 26, y + h - 12)],
              fill=(255, 255, 255))


def scene_car(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 238, 234))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(180, 180, 175))
    # car side profile + warning triangle
    d.polygon([(x + 22, y + h - 34), (x + 34, y + h - 52),
               (x + 108, y + h - 52), (x + 130, y + h - 40),
               (x + 158, y + h - 34)], fill=(178, 28, 28))
    d.rectangle([x + 20, y + h - 36, x + 164, y + h - 22], fill=(140, 20, 20))
    d.polygon([(x + 42, y + h - 48), (x + 52, y + h - 48),
               (x + 52, y + h - 38), (x + 42, y + h - 38)],
              fill=(190, 220, 240))
    d.polygon([(x + 60, y + h - 48), (x + 100, y + h - 48),
               (x + 100, y + h - 38), (x + 60, y + h - 38)],
              fill=(190, 220, 240))
    for wx in (x + 44, x + 132):
        d.ellipse([wx, y + h - 26, wx + 22, y + h - 4], fill=INK)
        d.ellipse([wx + 7, y + h - 19, wx + 15, y + h - 11],
                  fill=(200, 200, 200))
    d.polygon([(x + 148, y + 8), (x + 168, y + 40), (x + 128, y + 40)],
              fill=(255, 255, 255), outline=RED, width=2)
    d.text((x + 146, y + 22), "!", font=font(F_SANS_B, 16), fill=RED,
           anchor="ma")


def scene_thermo(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(247, 236, 232))
    # sun top-right
    d.ellipse([x + w - 52, y + 8, x + w - 20, y + 40], fill=(240, 180, 40))
    for ang in range(0, 360, 45):
        import math
        r0, r1 = 22, 30
        cx, cy = x + w - 36, y + 24
        d.line([(cx + r0 * math.cos(math.radians(ang)),
                 cy + r0 * math.sin(math.radians(ang))),
                (cx + r1 * math.cos(math.radians(ang)),
                 cy + r1 * math.sin(math.radians(ang)))],
               fill=(240, 180, 40), width=2)
    # thermometer
    d.rounded_rectangle([x + 34, y + 8, x + 58, y + h - 22], radius=10,
                        fill=(255, 255, 255), outline=INK, width=2)
    d.ellipse([x + 28, y + h - 30, x + 64, y + h + 6], fill=(255, 255, 255),
              outline=INK, width=2)
    d.rectangle([x + 40, y + 22, x + 52, y + h - 24], fill=RED)
    d.ellipse([x + 34, y + h - 26, x + 58, y + h - 2], fill=RED)
    for ty in (y + 22, y + 38, y + 54):
        d.line([(x + 58, ty), (x + 68, ty)], fill=INK, width=2)


def scene_gavel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=TINT_A)
    # sound block + gavel head + handle
    d.rectangle([x + w // 2 - 34, y + h - 22, x + w // 2 + 34, y + h - 10],
                fill=(120, 84, 50))
    d.polygon([(x + 46, y + 18), (x + 118, y + 44), (x + 108, y + 62),
               (x + 36, y + 36)], fill=(96, 64, 32))
    d.line([(x + 108, y + 52), (x + 158, y + 30)], fill=(150, 110, 70),
           width=7)
    # scales of justice, small
    d.line([(x + 150, y + 52), (x + 150, y + 74)], fill=INK, width=2)
    d.line([(x + 132, y + 56), (x + 168, y + 56)], fill=INK, width=2)
    d.polygon([(x + 132, y + 56), (x + 126, y + 70), (x + 138, y + 70)],
              fill=(176, 142, 90))
    d.polygon([(x + 168, y + 56), (x + 162, y + 70), (x + 174, y + 70)],
              fill=(176, 142, 90))


def scene_clipper(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(12, 20, 38))
    for sx, sy in [(14, 12), (52, 30), (150, 10), (176, 44), (30, 52),
                   (120, 56), (88, 8)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(255, 255, 255))
    # Earth, lower left
    d.ellipse([x + 8, y + h - 58, x + 66, y + h], fill=(40, 110, 200))
    d.ellipse([x + 20, y + h - 48, x + 38, y + h - 34], fill=(70, 160, 90))
    d.ellipse([x + 40, y + h - 30, x + 56, y + h - 16], fill=(70, 160, 90))
    # spacecraft, upper right: bus + solar wings
    d.rectangle([x + 118, y + 18, x + 132, y + 72], fill=(200, 200, 210))
    d.rectangle([x + 132, y + 30, x + 170, y + 46], fill=(40, 90, 180))
    d.rectangle([x + 132, y + 52, x + 170, y + 68], fill=(40, 90, 180))
    d.line([(x + 112, y + 24), (x + 96, y + 10)], fill=(255, 255, 255), width=2)
    d.line([(x + 118, y + 72), (x + 138, y + 84)], fill=(255, 255, 255), width=2)


def scene_chart(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
    d.line([(x + 14, y + 12), (x + 14, y + h - 12)], fill=MUTED, width=2)
    d.line([(x + 14, y + h - 12), (x + w - 10, y + h - 12)], fill=MUTED, width=2)
    pts = [(x + 20, y + 22), (x + 60, y + 30), (x + 96, y + 26),
           (x + 132, y + 48), (x + 168, y + 62)]
    d.line(pts, fill=RED, width=3)
    d.polygon([(x + 168, y + 62), (x + 154, y + 58), (x + 162, y + 72)],
              fill=RED)
    for px, py in pts:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED)


def scene_cricket(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 240, 214))
    # stumps
    for sx in (x + 24, x + 34, x + 44):
        d.rectangle([sx, y + h - 34, sx + 6, y + h - 8], fill=(220, 180, 90))
    # bat, angled
    d.polygon([(x + 96, y + 10), (x + 116, y + 18), (x + 84, y + h - 20),
               (x + 64, y + h - 28)], fill=(210, 170, 110))
    d.rectangle([x + 96, y + 6, x + 108, y + 22], fill=(150, 110, 70))
    # ball
    d.ellipse([x + 150, y + 18, x + 170, y + 38], fill=RED)
    d.arc([x + 150, y + 18, x + 170, y + 38], 300, 60, fill=(255, 255, 255),
          width=1)


# ------------------------------------------------------------------ content
# (scene fn, headline, sub, region) -- 13 drawn scenes.
HERO = [
    (scene_kyiv, "KYIV COUNTS 24 DEAD",
     "German embassy hit; toll across Ukraine", "EASTERN EUROPE"),
    (scene_train, "KIM ENDS BEIJING VISIT",
     "First state visit to China in 15 years", "EAST ASIA"),
    (scene_boat, "224 DEAD OFF MAURITANIA",
     "Migrant boat capsizes; 171 of 395 survive", "WEST AFRICA"),
]
SCENES = [
    (scene_parliament, "LOK SABHA: 850 SEATS",
     "363 votes; 33% women's quota", "SOUTH ASIA"),
    (scene_ukraine, "UKRAINE RETAKES 875 SQ KM",
     "37 settlements", "EASTERN EUROPE"),
    (scene_satellite, "GERMANY: $7BN SPACE PLAN",
     "Protecting satellites", "WESTERN EUROPE"),
    (scene_thermo, "NOVEMBER: FIRST MONTH ABOVE 2\u00b0C",
     "+2.05\u00b0C, hottest month ever", "GLOBAL"),
    (scene_gavel, "KIM KEON HEE: 5 YEARS UPHELD",
     "Ex-first lady; total 9 years", "EAST ASIA"),
    (scene_clipper, "CLIPPER FLIES BY EARTH",
     "3,200 km; slingshot to Jupiter", "SPACE"),
    (scene_chart, "SENSEX FALLS 852 PTS",
     "83,630; 2nd day down", "SOUTH ASIA"),
    (scene_cricket, "ABHISHEK 140 OFF 52",
     "Punjab beat Mumbai by 70 runs", "SOUTH ASIA"),
    (scene_tanker, "EU BOARDS SHADOW-FLEET SHIP",
     "Russian vessel in Gulf of Oman", "WESTERN EUROPE"),
    (scene_car, "FORD RECALLS 700,000+ CARS",
     "Carbon monoxide leaks", "WESTERN EUROPE"),
]

ALSO = [
    "Yen slides past 160 to the dollar",
    "Witkoff and Kushner brief Senate on peace talks",
    "El Salvador mass trial: 563 accused, 14,497 charges",
    "Ghana inflation eases to 5.4% in November",
    "Namibia eliminates trachoma",
    "Taiwan: China's 'routine patrols' off east coast",
    "India, US end 3 days of trade-deal talks",
    "Settlers set fire to churches in West Bank",
    "TVNZ wins five-year A-League deal",
    "Tata approves Rs 11,500 cr for Air India",
    "Myanmar bus crash kills at least 24",
    "Two MSF staff killed in Gaza clinic strike",
    "Report: Iran used Starlink in attacks on US forces",
    "House GOP reaches stock-trading ban deal",
    "LA warned of life-threatening flash floods",
    "Canada hit by suspected AI cyberattack",
    "Brazil poll: 67% expect a better 2027",
    "Bolivia transport strike enters 3rd day",
    "Kenya starts crude output at Amosing",
    "IPCC plenary runs 1\u20133 Dec; 250+ urge AR7 deal",
]

TIMELINE = [
    ("00:07", "NATO: Russia struggling on the front lines"),
    ("00:12", "Rubio warns of spillover"),
    ("03:15", "Seoul: Kim Keon Hee 5-year term upheld"),
    ("20:14", "Clipper closest approach, 3,200 km"),
]

N_STORIES = len(HERO) + len(SCENES) + len(ALSO)
REGIONS = sorted({r for _, _, _, r in HERO + SCENES} |
                 {"NORTH AMERICA", "LATIN AMERICA", "EAST AFRICA",
                  "SOUTHERN AFRICA", "SOUTHEAST ASIA", "OCEANIA",
                  "MIDDLE EAST"})
N_REGIONS = len(REGIONS)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    f_title = font(F_SERIF, 40)
    f_date = font(F_SANS_B, 22)
    f_sub = font(F_SANS, 14)
    f_hero_h = font(F_SANS_B, 19)
    f_hero_b = font(F_SANS, 13)
    f_sc_h = font(F_SANS_B, 13)
    f_sc_b = font(F_SANS, 11)
    f_band_h = font(F_SANS_B, 13)
    f_item = font(F_SANS, 15)
    f_tl = font(F_SANS, 14)
    f_foot = font(F_SANS, 13)
    f_foot_b = font(F_SANS_B, 13)

    # ---- masthead ------------------------------------------------------
    d.text((512, 8), "THE WORLD IN ONE DAY", font=f_title, fill=INK, anchor="ma")
    d.text((512, 54), "Thursday 3 December 2026", font=f_date, fill=RED,
           anchor="ma")
    d.text((512, 80),
           "%d stories  |  %d regions  |  13 drawn scenes"
           % (N_STORIES, N_REGIONS), font=f_sub, fill=MUTED, anchor="ma")
    d.line([(16, 98), (1008, 98)], fill=RED, width=3)

    # ---- hero row: 3 big scenes ----------------------------------------
    hy0, hh = 106, 196
    for i, (fn, head, sub, _region) in enumerate(HERO):
        x = 16 + i * 328
        panel(d, x, hy0, 320, hh, TINT_A if i % 2 == 0 else TINT_B)
        fn(d, x + 1, hy0 + 1, 318, 116)
        ty = hy0 + 122
        for ln in wrap(d, head, f_hero_h, 304):
            d.text((x + 8, ty), ln, font=f_hero_h, fill=NAVY)
            ty += 22
        for ln in wrap(d, sub, f_hero_b, 304):
            d.text((x + 8, ty), ln, font=f_hero_b, fill=INK)
            ty += 16

    # ---- scene grid: 5 cols x 2 rows ------------------------------------
    gy0, gh = 310, 160
    for i, (fn, head, sub, _region) in enumerate(SCENES):
        col, row = i % 5, i // 5
        x = 16 + col * 200
        y = gy0 + row * (gh + 6)
        panel(d, x, y, 192, gh, TINT_A if (col + row) % 2 == 0 else TINT_B)
        fn(d, x + 1, y + 1, 190, 80)
        ty = y + 86
        for ln in wrap(d, head, f_sc_h, 178)[:2]:
            d.text((x + 7, ty), ln, font=f_sc_h, fill=NAVY)
            ty += 16
        for ln in wrap(d, sub, f_sc_b, 178)[:2]:
            d.text((x + 7, ty), ln, font=f_sc_b, fill=INK)
            ty += 14

    # ---- "also today" band: 20 one-liners, 2 cols -----------------------
    ay0 = 644
    d.rectangle([16, ay0, 1008, ay0 + 244], fill=(255, 255, 255), outline=LINE,
                width=1)
    d.text((24, ay0 + 6), "ALSO TODAY", font=f_band_h, fill=NAVY)
    d.text((1000, ay0 + 6), "20 more stories from the day", font=f_band_h,
           fill=MUTED, anchor="ra")
    for i, item in enumerate(ALSO):
        col, row = i % 2, i // 2
        x = 24 + col * 496
        y = ay0 + 28 + row * 21
        for ln in wrap(d, "\u2022 " + item, f_item, 480)[:1]:
            d.text((x, y), ln, font=f_item, fill=INK)

    # ---- UTC timeline -----------------------------------------------------
    ty0 = 896
    d.rectangle([16, ty0, 1008, ty0 + 54], fill=TINT_A, outline=LINE, width=1)
    d.text((24, ty0 + 5), "UTC TIMELINE", font=f_band_h, fill=NAVY)
    for i, (t, label) in enumerate(TIMELINE):
        col, row = i % 2, i // 2
        x = 24 + col * 496
        y = ty0 + 24 + row * 15
        d.text((x, y), "%s  %s" % (t, label), font=f_tl, fill=INK)

    # ---- footer / audit (fully inside the canvas) -----------------------
    fy = 962
    d.line([(16, fy), (1008, fy)], fill=RED, width=2)
    d.text((512, fy + 8),
           "Every story above was reported on Thu 3 Dec 2026, any timezone.",
           font=f_foot_b, fill=INK, anchor="ma")
    d.text((512, fy + 26),
           "Sources: wire services and national press. No speculation shown as fact.",
           font=f_foot, fill=MUTED, anchor="ma")

    img.save(OUT, optimize=True)
    print("wrote %s (%d stories, %d regions)" % (OUT, N_STORIES, N_REGIONS))


if __name__ == "__main__":
    main()
