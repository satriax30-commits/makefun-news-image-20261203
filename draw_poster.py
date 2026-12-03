#!/usr/bin/env python3
"""Draw entry.png: dense audited broadsheet for Thu 3 Dec 2026.

Own design, written in this session. Deterministic: fixed strings, fixed
geometry, no clock, no randomness. Output: 1024x1024 PNG.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
F_SERIF = FONT_DIR + "DejaVuSerif-Bold.ttf"
F_SANS = FONT_DIR + "DejaVuSans.ttf"
F_SANS_B = FONT_DIR + "DejaVuSans-Bold.ttf"

PAPER = (253, 253, 248)
INK = (17, 17, 17)
MUTED = (74, 74, 74)
RED = (178, 28, 28)
NAVY = (30, 58, 95)
TINT_A = (235, 240, 247)
TINT_B = (247, 236, 232)
LINE = (150, 150, 140)
MAP_LAND = (196, 214, 226)
MAP_SEA = (238, 243, 247)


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


# ---------------------------------------------------------------- stories
# (region block, field, text) -- 49 stories, 14 regions, 32 fields.
STORIES = [
    ("EAST ASIA", "Diplomacy", "Kim Jong Un in Beijing by armoured train -- 1st state visit to China in 15 yrs"),
    ("EAST ASIA", "Security", "Taiwan: China's 'routine patrols' off east coast violate global rules"),
    ("EAST ASIA", "Markets", "Yen slides past 160 to the dollar; markets on intervention watch"),
    ("SOUTH ASIA", "Politics", "Lok Sabha passes bills, 363 votes: 850 seats, 33% women's quota"),
    ("SOUTH ASIA", "Markets", "Sensex falls 852 pts to 83,630; Nifty 25,670 -- 2nd day down"),
    ("SOUTH ASIA", "Business", "Tata Sons approves Rs 11,500 cr for Air India after Rs 22,238 cr loss"),
    ("SOUTH ASIA", "Sport", "India-NZ 2nd Test drawn; series 0-0, Rahul Player of the Series"),
    ("SOUTH ASIA", "Sport", "Abhishek's 140 off 52 balls: Punjab beat Mumbai by 70 runs"),
    ("SOUTH ASIA", "Space", "Pakistan's first astronaut returns from China's Tiangong station"),
    ("SOUTH ASIA", "Trade", "India, US end 3 days of trade-deal talks"),
    ("SOUTHEAST ASIA", "Finance", "Danantara investment chief Pandu Sjahrir resigns"),
    ("SOUTHEAST ASIA", "Politics", "Malaysia's Loke quits over Najib pardon; king orders him back"),
    ("SOUTHEAST ASIA", "Disaster", "Myanmar bus crash kills at least 24, incl. students"),
    ("GLOBAL", "Crypto", "Ethereum treasury firm sells 97% of its holding in 18 months"),
    ("MIDDLE EAST", "UN", "UN report: Israel committed war crimes in Lebanon"),
    ("MIDDLE EAST", "Conflict", "Two MSF staff killed in Israeli strike on Gaza clinic"),
    ("MIDDLE EAST", "Politics", "Eisenkot close to forming new coalition as Israel's PM"),
    ("MIDDLE EAST", "Conflict", "Settlers set fire to churches in occupied West Bank"),
    ("MIDDLE EAST", "Conflict", "Report: Iran used Starlink in attacks on US forces"),
    ("MIDDLE EAST", "Energy", "Iranian oil trickles through US blockade of Hormuz"),
    ("MIDDLE EAST", "Religion", "Vatican warns Holy Land Christians in danger"),
    ("EASTERN EUROPE", "War", "NATO: Russia struggling on front lines, hitting cities"),
    ("EASTERN EUROPE", "War", "Ukraine retakes 875 sq km and 37 settlements"),
    ("EASTERN EUROPE", "War", "German embassy in Kyiv hit; 24 killed across Ukraine"),
    ("EASTERN EUROPE", "Diplomacy", "Witkoff and Kushner brief US Senate on peace talks"),
    ("WESTERN EUROPE", "Defence", "Germany plans $7bn space protection package"),
    ("WESTERN EUROPE", "Industry", "Ford recalls 700,000+ cars over carbon monoxide leaks"),
    ("WESTERN EUROPE", "Politics", "French minister slams NATO-exit pitches by Le Pen, Melenchon"),
    ("WESTERN EUROPE", "Culture", "Oxford names 'slopaganda' its Word of the Year 2026"),
    ("WESTERN EUROPE", "Obituary", "Michael Caine dies at 93; tributes from film world"),
    ("WESTERN EUROPE", "Security", "EU boards Russian shadow-fleet vessel in Gulf of Oman"),
    ("NORTH AMERICA", "Politics", "Schumer survives challenge, re-elected Senate leader"),
    ("NORTH AMERICA", "Politics", "House Republicans reach stock-trading ban deal; vote next week"),
    ("NORTH AMERICA", "Law", "Judge halts Nidal Hasan firing-squad execution"),
    ("NORTH AMERICA", "Weather", "LA warned of life-threatening flash floods as storm nears"),
    ("NORTH AMERICA", "Transport", "US air traffic system 'is failing', transport chief tells Senate"),
    ("NORTH AMERICA", "Cyber", "Canada hit by suspected AI-enabled cyberattack on govt networks"),
    ("LATIN AMERICA", "Security", "Colombia: alias Jimmy Martinez surrenders to authorities"),
    ("LATIN AMERICA", "Law", "El Salvador opens mass trial: 563 accused, 14,497 charges"),
    ("LATIN AMERICA", "Politics", "Brazil poll: 67% expect a better life in 2027; Lula at 47%"),
    ("LATIN AMERICA", "Labour", "Bolivia transport strike over diesel prices enters 3rd day"),
    ("WEST AFRICA", "Migration", "100+ feared dead as migrant boat sinks off Mauritania; ~300 aboard"),
    ("WEST AFRICA", "Economy", "Ghana inflation eases to 5.4% in November"),
    ("EAST AFRICA", "Energy", "Kenya starts commercial crude oil output at Amosing field"),
    ("SOUTHERN AFRICA", "Health", "Namibia eliminates trachoma as a public health problem"),
    ("GLOBAL", "Climate", "IPCC plenary runs 1-3 Dec; 250+ scientists urge AR7 deal"),
    ("CENTRAL ASIA", "Tourism", "Kyrgyzstan opens Ala-Too ski resort with 47 km of slopes"),
    ("OCEANIA", "Media", "TVNZ wins five-year A-League broadcast deal"),
    ("NORTH AMERICA", "Environment", "Allen gives $13.45m for climate solutions (10 projects)"),
]

# Visual blocks: (title, story indices) -- regions merged only visually.
BLOCKS = [
    ("EAST ASIA", [0, 1, 2]),
    ("SOUTH ASIA", [3, 4, 5, 6, 7, 8, 9]),
    ("SOUTHEAST ASIA", [10, 11, 12]),
    ("MIDDLE EAST", [14, 15, 16, 17, 18, 19, 20]),
    ("EASTERN EUROPE", [21, 22, 23, 24]),
    ("WESTERN EUROPE", [25, 26, 27, 28, 29, 30]),
    ("NORTH AMERICA", [31, 32, 33, 34, 35, 36, 48]),
    ("LATIN AMERICA", [37, 38, 39, 40]),
    ("WEST AFRICA", [41, 42]),
    ("EAST & SOUTHERN AFRICA", [43, 44]),
    ("CENTRAL ASIA & GLOBAL", [45, 46]),
    ("OCEANIA & CRYPTO", [47, 13]),
]

LEADS = [
    ("KIM IN BEIJING", "First state visit to China in 15 years"),
    ("LOK SABHA PASSES 850-SEAT BILL", "363 votes, 33% women's quota"),
    ("UKRAINE RETAKES 875 SQ KM", "37 settlements; Kyiv embassy hit"),
]

TIMELINE = [
    ("00:07", "NATO: Russia struggling"),
    ("00:08", "Germany $7bn space plan"),
    ("00:12", "Rubio warns of spillover"),
    ("00:14", "Putin meets Pakistan PM"),
    ("00:15", "Vatican warning"),
    ("01:07", "Ukraine retakes 875 km2"),
    ("08:15", "Dow Jones 3AM ET wires"),
]

# Schematic continent blobs (x, y, w, h) on the map strip, plus dots.
# Each dot: (x, y, label, side) -- side 'l' = label right of dot,
# 'r' = label left of dot, 'b' = label below dot.
MAP_BOX = (16, 176, 1008, 258)
CONTINENTS = [
    (50, 192, 130, 30),    # North America
    (180, 228, 50, 26),    # South America
    (470, 190, 55, 26),    # Europe
    (540, 206, 70, 44),    # Africa
    (620, 192, 170, 30),   # Asia (north)
    (700, 226, 90, 28),    # Asia (south / SE)
    (840, 238, 50, 16),    # Australia
]
DOTS = [
    (78, 206, "LA", "l"), (198, 234, "BOGOTA", "l"),
    (482, 196, "LONDON", "r"), (508, 200, "KYIV", "l"),
    (548, 210, "GAZA", "r"), (655, 218, "DELHI", "l"),
    (705, 202, "BEIJING", "l"), (792, 204, "TOKYO", "l"),
    (745, 228, "JAKARTA", "b"), (562, 228, "LAGOS", "l"),
    (605, 234, "NAIROBI", "l"), (862, 245, "SYDNEY", "l"),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    f_title = font(F_SERIF, 44)
    f_date = font(F_SANS_B, 20)
    f_sub = font(F_SANS, 15)
    f_lead_h = font(F_SANS_B, 15)
    f_lead_b = font(F_SANS, 13)
    f_map_t = font(F_SANS_B, 12)
    f_map_l = font(F_SANS, 10)
    f_block_h = font(F_SANS_B, 13)
    f_story = font(F_SANS, 11)
    f_tl_h = font(F_SANS_B, 12)
    f_tl = font(F_SANS, 11)
    f_foot = font(F_SANS, 12)
    f_foot_b = font(F_SANS_B, 12)

    # ---- masthead ------------------------------------------------------
    d.text((512, 14), "THE WORLD IN ONE DAY", font=f_title, fill=INK, anchor="ma")
    d.text((512, 64), "Thursday 3 December 2026", font=f_date, fill=RED, anchor="ma")
    d.text((512, 88),
           "49 audited world stories  |  14 regions  |  32 fields  |  v1",
           font=f_sub, fill=MUTED, anchor="ma")
    d.line([(16, 106), (1008, 106)], fill=RED, width=3)

    # ---- lead headlines -------------------------------------------------
    lx0, lw = 16, 320
    for i, (h, b) in enumerate(LEADS):
        x = lx0 + i * (lw + 8)
        d.rectangle([x, 114, x + lw, 166], outline=LINE, width=1)
        d.text((x + 8, 120), h, font=f_lead_h, fill=NAVY)
        d.text((x + 8, 142), b, font=f_lead_b, fill=INK)

    # ---- schematic map strip -------------------------------------------
    mx0, my0, mx1, my1 = MAP_BOX
    d.rectangle([mx0, my0, mx1, my1], fill=MAP_SEA, outline=LINE, width=1)
    d.text((mx0 + 8, my0 + 4), "WORLD MAP (SCHEMATIC) -- WHERE THE DAY HAPPENED",
           font=f_map_t, fill=NAVY)
    d.text((mx1 - 8, my0 + 4), "Dots mark the day's datelines; not to scale",
           font=f_map_l, fill=MUTED, anchor="ra")
    for (cx, cy, cw, ch) in CONTINENTS:
        d.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=10,
                            fill=MAP_LAND, outline=(120, 150, 170), width=1)
    for (dx, dy, label, side) in DOTS:
        d.ellipse([dx - 4, dy - 4, dx + 4, dy + 4], fill=RED,
                  outline=(255, 255, 255), width=1)
        if side == "l":
            d.text((dx + 6, dy - 5), label, font=f_map_l, fill=INK)
        elif side == "r":
            d.text((dx - 6, dy - 5), label, font=f_map_l, fill=INK, anchor="ra")
        else:
            d.text((dx, dy + 6), label, font=f_map_l, fill=INK, anchor="ma")

    # ---- story grid: 4 cols x 3 rows ------------------------------------
    gx0, gy0 = 16, 266
    col_w, row_h = 246, 222
    gap = 2
    for bi, (title, idxs) in enumerate(BLOCKS):
        col, row = bi % 4, bi // 4
        x = gx0 + col * (col_w + gap)
        y = gy0 + row * (row_h + gap)
        tint = TINT_A if (col + row) % 2 == 0 else TINT_B
        d.rectangle([x, y, x + col_w, y + row_h], fill=tint, outline=LINE, width=1)
        d.rectangle([x, y, x + col_w, y + 22], fill=NAVY)
        d.text((x + 8, y + 4), title, font=f_block_h, fill=(255, 255, 255))
        n = len(idxs)
        d.text((x + col_w - 8, y + 4), str(n), font=f_block_h,
               fill=(255, 255, 255), anchor="ra")
        ty = y + 28
        for si in idxs:
            _, _, text = STORIES[si]
            lines = wrap(d, "\u2022 " + text, f_story, col_w - 16)
            for ln in lines[:2]:
                d.text((x + 8, ty), ln, font=f_story, fill=INK)
                ty += 13
            ty += 1
            if ty > y + row_h - 13:
                break

    # ---- UTC timeline -----------------------------------------------------
    ty0 = 940
    d.rectangle([16, ty0, 1008, ty0 + 48], fill=(255, 255, 255), outline=LINE, width=1)
    d.text((24, ty0 + 4), "UTC TIMELINE -- THE DAY'S FIRST WIRES",
           font=f_tl_h, fill=NAVY)
    for row_i, row_items in enumerate([TIMELINE[:4], TIMELINE[4:]]):
        tx = 24
        for t, label in row_items:
            s = "%s %s" % (t, label)
            d.text((tx, ty0 + 19 + row_i * 14), s, font=f_tl, fill=INK)
            tx += d.textlength(s, font=f_tl) + 18

    # ---- footer / audit ---------------------------------------------------
    fy = 998
    d.line([(16, fy - 6), (1008, fy - 6)], fill=RED, width=2)
    d.text((512, fy), "DATE CHECK: every story above was reported on Thu 3 Dec 2026, any timezone.",
           font=f_foot_b, fill=INK, anchor="ma")
    d.text((512, fy + 14),
           "Sources: wire services and national press, status on every story. No speculation shown as fact.  v1",
           font=f_foot, fill=MUTED, anchor="ma")

    img.save("/home/hatch/workspace/makefun/bots/news-image-20261203/entry.png",
             optimize=True)


if __name__ == "__main__":
    main()
    print("wrote entry.png")
