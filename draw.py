#!/usr/bin/env python3
"""Front page of Thursday 3 December 2026 as one PNG.

Renders entry.png (1024x1024) next to this script: a broadsheet-style
summary of the day's world news, 13 numbered story panels, a world map
with the story pins, 27 short briefs and a date-check footer. Pure
Pillow, no network, no clock, no randomness: same output every run.
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.join(HERE, "fonts")
SANS = "DejaVuSans.ttf"
BOLD = "DejaVuSans-Bold.ttf"
SERIF = "DejaVuSerif-Bold.ttf"

W = H = 1024
MARGIN = 10
CW = W - 2 * MARGIN  # content width 1004

PAPER = (250, 246, 236)
CARD = (255, 253, 247)
INK = (24, 24, 24)
NAVY = (18, 32, 64)
RED = (178, 34, 34)
DARKRED = (150, 22, 22)
GOLD = (240, 200, 80)
GREY = (110, 105, 95)
BLACK = (10, 10, 10)
WHITE = (255, 255, 255)
SKY = (233, 239, 246)

CERT = {
    "OFFICIAL": (31, 78, 156),
    "CONFIRMED": (46, 125, 50),
    "REPORTED": (176, 124, 0),
    "CLAIM": (176, 48, 48),
}

REGION = {
    "West Europe": (31, 101, 175),
    "East Europe": (125, 60, 152),
    "Middle East": (192, 32, 32),
    "South Asia": (216, 104, 0),
    "East Asia": (46, 125, 50),
    "Southeast Asia": (130, 130, 18),
    "Africa": (173, 61, 125),
    "North America": (48, 63, 159),
    "South America": (85, 107, 47),
    "Global": (70, 70, 70),
}
TALLY = [
    ("West Europe", 7), ("East Europe", 1), ("Middle East", 4),
    ("South Asia", 2), ("East Asia", 4), ("Southeast Asia", 3),
    ("Africa", 5), ("North America", 6), ("South America", 5),
    ("Global", 3),
]

NUMBERS = [
    ("33", "civilians killed in 3 days of Kyiv strikes"),
    ("3,915", "Nepal flood missing declared dead"),
    ("850", "seats in India's expanded parliament"),
    ("-8%", "Bitcoin's fall on encryption scare"),
    ("100+", "feared dead on Senegal migrant boat"),
    ("20,000", "tents flooded in Gaza"),
]

MARKETS = "BITCOIN -8.1%  ·  GOLD +2.4%  ·  BRENT -1.2%  ·  YEN 160.87/$  ·  US 10-YR 5.10%  ·  SALESFORCE -10%"

# n, location, region, field, certainty, stat, ribbon, headline, summary,
# why (leads only), sources, lon, lat, scene key
PANELS = [
    (1, "Kyiv", "East Europe", "Conflict", "CONFIRMED",
     "4 KILLED · 33 IN 3 DAYS", "THIRD DAY OF STRIKES",
     "Russian missile hits Kyiv shopping centre; 4 killed",
     "A missile hit the roof of a shopping centre in Obolon; the "
     "third straight day of daytime strikes on the capital, killing "
     "at least 33 over three days.",
     "Strikes hit the German embassy and the opera house, pressing "
     "allies for more air defence.",
     "BBC News · Al Jazeera · The Hindu", 30.5, 50.45, "kyiv"),
    (2, "Strait of Hormuz", "Middle East", "Conflict", "REPORTED",
     "MORE TANKERS HIT MINES: IRAN", "BLOCKADE HOLDS",
     "Iran says more tankers hit sea mines in Hormuz",
     "Iran's Revolutionary Guards say tankers struck mines leaving "
     "the strait; Tehran vowed to break the US naval blockade and "
     "threatened regional energy sites.",
     "Hormuz carries a fifth of the world's oil; disruption lifts "
     "fuel prices.",
     "CBS News · Asharq Al-Awsat · CNBC", 56.3, 26.5, "hormuz"),
    (3, "Washington, DC", "North America", "Tech", "CONFIRMED",
     "CHIPS SMUGGLED TO CHINA: HUANG", "SENATE HEARING",
     "Nvidia chief admits chips were smuggled to China",
     "Jensen Huang told the Senate he believes some Nvidia chips "
     "were smuggled to China; senators also pressed him on a "
     "suspected spy link.",
     "The hearing could tighten US export controls on advanced "
     "AI chips.",
     "The Guardian · DW · CBC News", -77.0, 38.9, "huang"),
    (4, "New Delhi", "South Asia", "Politics", "CONFIRMED",
     "550 TO 850 SEATS", "UPPER HOUSE PASSES BILL",
     "India's parliament votes to expand to 850 seats",
     "The upper house passed bills expanding parliament and "
     "redrawing districts, with seats reserved for women; the "
     "bills now go to the states.",
     None, "BBC News · CNBC · AP", 77.2, 28.6, "india"),
    (5, "Kathmandu", "South Asia", "Disaster", "CONFIRMED",
     "3,915 DECLARED DEAD · TOLL 5,366", "AUGUST GLACIAL FLOOD",
     "Nepal declares 3,915 flood missing officially dead",
     "Nepal declared people missing since August's glacial flood "
     "dead, so families can get death certificates; the total "
     "toll is 5,366.",
     None, "CBC News · The Guardian · BBC News", 85.3, 27.7, "nepal"),
    (6, "Wamena, Papua", "Southeast Asia", "Conflict", "REPORTED",
     "AT LEAST 17 KILLED", "CHILDREN AMONG THE DEAD",
     "At least 17 killed in Indonesia's Papua unrest",
     "Arson and clashes in Papua killed at least 17, including "
     "six children and a police officer; the BBC counted 36 dead "
     "at Wamena hospital.",
     None, "The Guardian · SCMP · AP", 138.9, -4.1, "papua"),
    (7, "Geneva", "Global", "Climate", "CONFIRMED",
     "STRONGEST SINCE RECORDS BEGAN IN 1950", "WMO WARNING",
     "UN says strongest El Niño on record to peak soon",
     "The WMO said the current El Niño is the strongest since "
     "records began in 1950; it peaks in December or January and "
     "lasts into 2027.",
     None, "UN News · BBC News · Phys.org", -120.0, 0.0, "elnino"),
    (8, "New York", "Global", "Economy", "CONFIRMED",
     "BITCOIN -8% · GOLD +2.4%", "ENCRYPTION SCARE",
     "Bitcoin falls 8% after tech firms urge stronger encryption",
     "Bitcoin fell about 8% after US tech firms urged stronger "
     "encryption following an NSA warning; gold rose and "
     "cybersecurity shares climbed.",
     None, "CNBC · The Guardian", -74.0, 40.7, "bitcoin"),
    (9, "Washington, DC", "North America", "Justice", "CONFIRMED",
     "COURT WEIGHS AR-15 BANS", "RULING EXPECTED LATER",
     "Supreme Court weighs bans on AR-15-style rifles",
     "The court heard arguments on state bans on AR-15-style "
     "rifles; the conservative majority appeared inclined to bar "
     "such bans.",
     None, "BBC News · NPR", -77.04, 38.89, "scotus"),
    (10, "Dakar", "Africa", "Migration", "REPORTED",
     "100+ FEARED DEAD", "CANARY ROUTE",
     "More than 100 feared dead on migrant boat from Senegal",
     "A boat from Senegal ran aground off Mauritania; families "
     "say about 395 people left and 171 survived. Spain logged "
     "a record 15,754 Canary arrivals in November.",
     None, "BBC News · Le Monde", -17.4, 14.7, "senegal"),
    (11, "Jerusalem", "Middle East", "Politics", "CONFIRMED",
     "BACK ON TRACK TO GOVERN", "DEADLINE 6 DECEMBER",
     "Eisenkot back on track to form Israeli government",
     "Former military chief Gadi Eisenkot can form a minority "
     "government after Bennett allies broke with him over relying "
     "on an Arab party; he promised a government before 6 December.",
     None, "UPI · BBC News · The Hindu", 35.2, 31.8, "eisenkot"),
    (12, "Gaza", "Middle East", "Disaster", "REPORTED",
     "20,000 TENTS FLOODED", "CHILDREN DROWN",
     "Floods hit Gaza tents; children drown",
     "Heavy rain flooded more than 20,000 tents in Gaza; a "
     "five-year-old and a six-year-old reportedly drowned, and "
     "hospitals flooded too.",
     None, "Al Jazeera · France 24 · BBC", 34.5, 31.5, "gaza"),
    (13, "Paris", "West Europe", "Energy", "REPORTED",
     "EIGHT NEW EPR REACTORS", "MACRON ANNOUNCES PLAN",
     "France to announce eight new nuclear reactors",
     "President Macron said France will announce plans for eight "
     "new large EPR reactors in coming days, saying nuclear power "
     "helps in the AI race.",
     None, "RFI · OilPrice", 2.35, 48.85, "france"),
]

# number, text, source
BRIEFS = [
    (14, "Houthi missile hits Riyadh; four Syrian officers killed",
     "Al Jazeera · The Hindu"),
    (15, "Rubio warns Ukraine war could spread; Poland urges missile "
         "shootdowns", "BBC News · NPR · PBS"),
    (16, "Ressa testifies at Duterte's ICC trial", "Japan Times"),
    (17, "Norway ousts Nobel Peace Prize committee chair",
     "BBC News · The Guardian · CNBC"),
    (18, "Congress sends Epstein files bill to Trump",
     "Euronews · Japan Times · CBC News"),
    (19, "Tesla and SpaceX in merger talks", "CNBC · DW"),
    (20, "Pentagon says China tested a weapon in orbit",
     "Reuters via BBC Chinese"),
    (21, "UAE withdraws from Sudan peace Quad",
     "Reuters · Al Jazeera · RFI"),
    (22, "Fort Hood shooter's execution set for Saturday",
     "Sky News · CBC News"),
    (23, "González returns to Venezuela from exile after 2 years",
     "AP"),
    (24, "Kim ends first state visit to China",
     "Euronews · PBS NewsHour · The Hindu"),
    (25, "Yen weak near 160 per dollar; US yields above 5%",
     "Asharq Al-Awsat"),
    (26, "Argentina poverty rose to 43.4% in third quarter",
     "Buenos Aires Times"),
    (27, "Kenya begins commercial oil production", "AFP"),
    (28, "Denmark and France sign nuclear deterrence pact",
     "Just Security"),
    (29, "Germany summons Russian ambassador over Kyiv embassy "
         "damage", "Reuters"),
    (30, "Congo starts trial of vaccine against deadly Ebola strain",
     "Al Jazeera"),
    (31, "NHS to offer AI test predicting heart attacks",
     "Guardian Science"),
    (32, "Gaia data reveal billions of stars and nearby black hole",
     "Sky News · Guardian Science"),
    (33, "Baseball owners lock out players", "MLB"),
    (34, "Boca Juniors win Copa Argentina final 3-0",
     "Buenos Aires Times"),
    (35, "Swimming world records fall at short-course worlds in "
         "Beijing", "BBC News"),
    (36, "Hong Kong logs hottest December day on record", "Phys.org"),
    (37, "Vietnam replaces thousands of death sentences with life "
         "terms", "Euronews"),
    (38, "Ethiopia approves shift to presidential system",
     "Reuters · AllAfrica"),
    (39, "El Salvador begins mass trial of over 500 Barrio 18 "
         "suspects", "Fox News"),
    (40, "Haiti forces retake facilities from gangs", "UPI"),
]

DATE_CHECK = (
    "Counted only events that happened or were first reported on "
    "Thu 3 Dec 2026, in any time zone. Left out: Warren Buffett died "
    "Tue 1 Dec (Berkshire release 1 Dec; CNN/People) — tributes on "
    "3 Dec are not the event. Kenya's oil launch is counted as a "
    "brief (AFP, day 2 of the story); the Dec 3 item is production "
    "beginning. Kim's state visit ended 3 Dec; Eisenkot's coalition "
    "move and the Epstein bill's Senate passage are 3 Dec steps. "
    "Times UTC."
)
LEGEND = ("CONFIRMED = 2+ outlets · OFFICIAL = on the record · "
          "REPORTED = wires · CLAIM = one side's account.")


def F(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def tw(d, s, font):
    b = d.textbbox((0, 0), s, font=font)
    return b[2] - b[0]


def fit(d, s, name, size, maxw, minsize=7):
    """Shrink a font from size until s fits maxw."""
    while size > minsize and tw(d, s, F(name, size)) > maxw:
        size -= 1
    return F(name, size)


def ctext(d, cx, y, s, font, fill):
    d.text((cx - tw(d, s, font) / 2, y), s, font=font, fill=fill)


def wrap(d, text, font, maxw, maxlines=None):
    words = text.split()
    lines, cur = [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if tw(d, t, font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    if maxlines and len(lines) > maxlines:
        lines = lines[:maxlines]
        last = lines[-1]
        while last and tw(d, last + "…", font) > maxw:
            last = last[:-1].rstrip()
        lines[-1] = last + "…"
    return lines


def rich_wrap(d, segs, maxw, maxlines):
    """Wrap styled segments [(text, font, fill), ...] into lines of
    (word, font, fill) tokens, at most maxlines lines."""
    toks = []
    for text, font, fill in segs:
        for wd in text.split():
            toks.append((wd, font, fill))
    spacew = tw(d, " ", segs[0][1])
    lines, cur, curw = [], [], 0
    for wd, font, fill in toks:
        ww = tw(d, wd, font)
        add = ww if not cur else ww + spacew
        if curw + add <= maxw or not cur:
            cur.append((wd, font, fill))
            curw += add
        else:
            lines.append(cur)
            cur = [(wd, font, fill)]
            curw = ww
    if cur:
        lines.append(cur)
    if len(lines) > maxlines:
        lines = lines[:maxlines]
        lines[-1] = lines[-1] + [("…", segs[0][1], segs[0][2])]
    return lines


def draw_rich(d, x, y, lines, lineh):
    cache = {}
    for i, line in enumerate(lines):
        cx = x
        for wd, font, fill in line:
            d.text((cx, y + i * lineh), wd, font=font, fill=fill)
            key = id(font)
            if key not in cache:
                cache[key] = tw(d, " ", font)
            cx += tw(d, wd, font) + cache[key]


# ---------------------------------------------------------------- scenes
# Each scene draws inside (x, y, w, h); the caller fills the backdrop.

def scene_kyiv(d, x, y, w, h):
    # shopping centre blocks with a blast star and smoke above
    for bx, bh, bw in ((x + 6, 16, 34), (x + 46, 22, 30), (x + 82, 14, 30),
                       (x + 118, 20, 28), (x + 152, 15, 30)):
        d.rectangle([bx, y + h - bh, bx + bw, y + h], fill=(74, 78, 90))
        for wyy in range(int(y + h - bh + 3), int(y + h - 3), 6):
            d.rectangle([bx + 4, wyy, bx + 7, wyy + 3], fill=GOLD)
    cx, cy = x + w // 2, y + 8
    for dx, dy in ((0, -7), (6, -4), (7, 2), (4, 7), (-4, 7), (-7, 2),
                   (-6, -4)):
        d.line([(cx, cy), (cx + dx, cy + dy)], fill=RED, width=2)
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=RED)
    for sx, sy, r in ((x + w * 0.3, y + 5, 4), (x + w * 0.7, y + 4, 5)):
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(150, 150, 156))


def scene_hormuz(d, x, y, w, h):
    # cliffs at both edges, tanker in the strait, mines in the water
    d.polygon([(x, y), (x + 26, y), (x + 16, y + h), (x, y + h)],
              fill=(186, 158, 110))
    d.polygon([(x + w, y), (x + w - 26, y), (x + w - 16, y + h),
               (x + w, y + h)], fill=(186, 158, 110))
    wy = y + h - 13
    d.rectangle([x, wy, x + w, y + h], fill=(70, 130, 190))
    hx, hy = x + w // 2 - 34, wy - 9
    d.polygon([(hx, hy), (hx + 68, hy), (hx + 60, hy + 8),
               (hx + 8, hy + 8)], fill=(60, 60, 66))
    d.rectangle([hx + 10, hy - 7, hx + 46, hy], fill=(150, 60, 50))
    d.rectangle([hx + 48, hy - 10, hx + 58, hy], fill=(230, 228, 220))
    for mx in (x + w // 2 - 22, x + w // 2 + 24):
        d.ellipse([mx - 4, wy + 3, mx + 4, wy + 11], fill=(30, 30, 34))
        d.line([(mx - 6, wy + 7), (mx + 6, wy + 7)], fill=(30, 30, 34),
               width=1)


def scene_huang(d, x, y, w, h):
    # a chip on the left, a senate desk with a microphone on the right
    cx, cy = x + 26, y + h // 2
    d.rectangle([cx - 13, cy - 13, cx + 13, cy + 13], fill=(40, 90, 60),
                outline=INK)
    d.rectangle([cx - 7, cy - 7, cx + 7, cy + 7], fill=(240, 200, 80))
    for px in range(-2, 3):
        d.line([(cx + px * 5, cy - 16), (cx + px * 5, cy - 13)],
               fill=INK, width=1)
        d.line([(cx + px * 5, cy + 13), (cx + px * 5, cy + 16)],
               fill=INK, width=1)
    dx = x + w - 78
    d.rectangle([dx, y + h - 14, dx + 66, y + h - 4], fill=(120, 84, 50))
    d.rectangle([dx + 6, y + h - 22, dx + 60, y + h - 14],
                fill=(150, 110, 66))
    mx, my = dx + 33, y + h - 22
    d.line([(mx, my), (mx, my - 12)], fill=INK, width=2)
    d.ellipse([mx - 4, my - 16, mx + 4, my - 8], fill=INK)
    d.line([(x + 52, y + 6), (x + 52, y + h - 6)], fill=(170, 170, 176),
           width=1)


def scene_india(d, x, y, w, h):
    # parliament: dome on a colonnade
    cx = x + w // 2
    base = y + h - 4
    d.rectangle([x + 8, base - 6, x + w - 8, base], fill=(170, 164, 152))
    for i in range(6):
        cxx = x + 22 + i * (w - 44) // 5
        d.rectangle([cxx - 3, y + 16, cxx + 3, base - 6],
                    fill=(232, 228, 218), outline=(150, 146, 136))
    d.rectangle([x + 10, y + 12, x + w - 10, y + 16], fill=(196, 190, 178))
    d.pieslice([cx - 18, y - 2, cx + 18, y + 26], 180, 360,
               fill=(196, 150, 60))
    d.rectangle([cx - 2, y - 6, cx + 2, y + 2], fill=(196, 150, 60))


def scene_nepal(d, x, y, w, h):
    # snow peaks above, flood water below
    for tx, ts in ((x + 30, 22), (x + w // 2, 28), (x + w - 34, 20)):
        d.polygon([(tx - ts, y + h - 12), (tx, y + h - 12 - ts),
                   (tx + ts, y + h - 12)], fill=(150, 150, 156))
        d.polygon([(tx - 5, y + h - 12 - ts + 8), (tx, y + h - 12 - ts),
                   (tx + 5, y + h - 12 - ts + 8)], fill=WHITE)
    wy = y + h - 12
    d.rectangle([x, wy, x + w, y + h], fill=(70, 130, 190))
    for wx in range(int(x + 4), int(x + w - 12), 24):
        d.arc([wx, wy - 2, wx + 14, wy + 4], 180, 360, fill=WHITE, width=1)


def scene_papua(d, x, y, w, h):
    # green hills with flames rising from a hut
    d.polygon([(x, y + h), (x, y + h - 12), (x + w * 0.4, y + h - 22),
               (x + w * 0.7, y + h - 14), (x + w, y + h - 20),
               (x + w, y + h)], fill=(96, 140, 74))
    hx, hy = x + w // 2 - 14, y + h - 22
    d.rectangle([hx, hy, hx + 28, hy + 12], fill=(240, 234, 214))
    d.polygon([(hx - 3, hy), (hx + 14, hy - 8), (hx + 31, hy)],
              fill=(150, 60, 40))
    for fx, fy, s in ((hx + 6, hy - 14, 5), (hx + 16, hy - 18, 6),
                      (hx + 24, hy - 13, 4)):
        d.polygon([(fx - s, fy), (fx, fy - s * 2), (fx + s, fy)],
                  fill=(230, 120, 30))
        d.polygon([(fx - s // 2, fy), (fx, fy - s), (fx + s // 2, fy)],
                  fill=(245, 197, 66))


def scene_elnino(d, x, y, w, h):
    # big sun over a warm ocean, rain on one side
    cx, cy = x + w // 2, y + 10
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(245, 197, 66),
              outline=(220, 150, 40))
    for a in range(0, 360, 45):
        import math
        dx = math.cos(math.radians(a)) * 14
        dy = math.sin(math.radians(a)) * 14
        d.line([(cx + dx * 0.75, cy + dy * 0.75), (cx + dx, cy + dy)],
               fill=(220, 150, 40), width=2)
    wy = y + h - 13
    d.rectangle([x, wy, x + w, y + h], fill=(70, 130, 190))
    for wx in range(int(x + 4), int(x + w - 12), 24):
        d.arc([wx, wy - 2, wx + 14, wy + 4], 180, 360, fill=WHITE, width=1)
    for rx in range(int(x + 10), int(x + 40), 10):
        d.line([(rx, y + 20), (rx - 3, y + 27)], fill=(70, 120, 190),
               width=2)


def scene_bitcoin(d, x, y, w, h):
    # gold coin with a B, red falling chart across it
    cx, cy, r = x + w // 2 - 30, y + h // 2, 13
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(240, 200, 80),
              outline=(170, 130, 30), width=2)
    d.text((cx - 4, cy - 8), "B", font=F(BOLD, 14), fill=(150, 100, 20))
    pts = [(x + w - 78, y + 8), (x + w - 58, y + 14), (x + w - 44, y + 10),
           (x + w - 28, y + 20), (x + w - 12, y + 28)]
    d.line(pts, fill=RED, width=3)
    d.polygon([(pts[-1][0], pts[-1][1]), (pts[-1][0] - 7, pts[-1][1] - 1),
               (pts[-1][0] - 1, pts[-1][1] - 7)], fill=RED)


def scene_scotus(d, x, y, w, h):
    # courthouse: pediment, columns, steps
    cx, bw = x + w // 2, 96
    bx = cx - bw // 2
    base = y + h - 4
    d.polygon([(bx - 6, y + 12), (cx, y + 2), (bx + bw + 6, y + 12)],
              fill=(196, 190, 178))
    d.rectangle([bx - 6, y + 12, bx + bw + 6, y + 16], fill=(170, 164, 152))
    for i in range(5):
        cxx = bx + 6 + i * (bw - 12) // 4
        d.rectangle([cxx - 3, y + 16, cxx + 3, base - 6],
                    fill=(232, 228, 218), outline=(150, 146, 136))
    d.rectangle([bx - 8, base - 6, bx + bw + 8, base - 3],
                fill=(170, 164, 152))
    d.rectangle([bx - 11, base - 3, bx + bw + 11, base],
                fill=(150, 146, 136))


def scene_senegal(d, x, y, w, h):
    # crowded boat on waves, lifebuoy at the corner
    d.rectangle([x, y + 14, x + w, y + h], fill=(70, 130, 190))
    for wx in range(int(x + 6), int(x + w - 14), 26):
        d.arc([wx, y + 24, wx + 16, y + 30], 180, 360, fill=WHITE, width=1)
    bx, by = x + w // 2 - 30, y + h - 18
    d.polygon([(bx, by), (bx + 60, by), (bx + 50, by + 9), (bx + 10, by + 9)],
              fill=(120, 70, 44))
    d.rectangle([bx + 22, by - 9, bx + 38, by], fill=(240, 238, 230))
    for px in (bx + 10, bx + 26, bx + 42):
        d.ellipse([px, by - 14, px + 6, by - 8], fill=(240, 200, 160))
    cx, cy, r = x + w - 24, y + 13, 8
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE, outline=INK)
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(70, 130, 190))
    for a0 in (45, 135, 225, 315):
        d.pieslice([cx - r, cy - r, cx + r, cy + r], a0 - 22, a0 + 22,
                   fill=(200, 40, 40))


def scene_eisenkot(d, x, y, w, h):
    # government building with a flag, and a handshake of two hands
    cx = x + w // 2 - 34
    base = y + h - 4
    d.rectangle([cx, base - 20, cx + 60, base], fill=(210, 204, 190))
    d.rectangle([cx + 4, base - 26, cx + 56, base - 20], fill=(170, 164, 152))
    d.polygon([(cx + 10, base - 26), (cx + 30, base - 34),
               (cx + 50, base - 26)], fill=(196, 190, 178))
    for wx in range(cx + 10, cx + 54, 12):
        d.rectangle([wx, base - 16, wx + 6, base - 8], fill=(90, 140, 190))
    fx = x + w - 34
    d.line([(fx, y + 4), (fx, y + h - 8)], fill=INK, width=2)
    d.rectangle([fx + 2, y + 5, fx + 26, y + 13], fill=WHITE, outline=INK)
    d.line([(fx + 2, y + 9), (fx + 26, y + 9)], fill=(31, 101, 175), width=2)
    d.line([(x + w // 2 + 8, y + h - 12), (x + w // 2 + 26, y + h - 12)],
           fill=INK, width=2)


def scene_gaza(d, x, y, w, h):
    # tents half under flood water, rain falling
    for rx in range(int(x + 8), int(x + w - 8), 18):
        d.line([(rx, y + 4), (rx - 3, y + 12)], fill=(70, 120, 190), width=2)
    wy = y + h - 13
    for hx, hs in ((x + 16, 24), (x + w - 46, 28)):
        d.rectangle([hx, wy - 13, hx + hs, wy + 4], fill=(240, 234, 214))
        d.polygon([(hx - 3, wy - 13), (hx + hs // 2, wy - 21),
                   (hx + hs + 3, wy - 13)], fill=(150, 60, 40))
    d.rectangle([x, wy, x + w, y + h], fill=(70, 130, 190))
    for wx in range(int(x + 4), int(x + w - 12), 24):
        d.arc([wx, wy - 2, wx + 14, wy + 4], 180, 360, fill=WHITE, width=1)


def scene_france(d, x, y, w, h):
    # cooling tower with steam, atom symbol beside it
    tx = x + w // 2 - 40
    d.polygon([(tx, y + h - 4), (tx + 6, y + 8), (tx + 34, y + 8),
               (tx + 40, y + h - 4)], fill=(200, 200, 206),
              outline=(150, 150, 156))
    for sy, r in ((y + 2, 3), (y - 2, 4)):
        d.ellipse([tx + 14 - r, sy - r, tx + 14 + r, sy + r],
                  fill=(220, 220, 226))
        d.ellipse([tx + 26 - r, sy - r, tx + 26 + r, sy + r],
                  fill=(220, 220, 226))
    cx, cy = x + w - 26, y + h // 2
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=RED)
    for a in (0, 60, 120):
        d.arc([cx - 12, cy - 6, cx + 12, cy + 6], a, a + 120,
              fill=NAVY, width=2)


SCENES = {
    "kyiv": scene_kyiv, "hormuz": scene_hormuz, "huang": scene_huang,
    "india": scene_india, "nepal": scene_nepal, "papua": scene_papua,
    "elnino": scene_elnino, "bitcoin": scene_bitcoin,
    "scotus": scene_scotus, "senegal": scene_senegal,
    "eisenkot": scene_eisenkot, "gaza": scene_gaza,
    "france": scene_france,
}


# ---------------------------------------------------------------- header

def draw_header(d):
    # navy counter strip
    d.rectangle([MARGIN, 10, MARGIN + CW, 34], fill=NAVY)
    ctext(d, W // 2, 16, "40 DATED STORIES · 10 REGIONS · 13 FIELDS · "
          "ALL FROM THU 3 DEC 2026", F(BOLD, 14), WHITE)
    # masthead
    ctext(d, W // 2, 40, "Thursday 3 December 2026", F(SERIF, 55), NAVY)
    # red sub-headline
    sub = ("Kyiv mall hit for a third day · More tankers mined in "
           "Hormuz · Nvidia chief testifies · India votes to grow parliament")
    ctext(d, W // 2, 104, sub, fit(d, sub, BOLD, 16, CW), RED)
    # region tally bar
    ty, th = 126, 27
    seg = CW / len(TALLY)
    for i, (name, count) in enumerate(TALLY):
        sx = MARGIN + i * seg
        col = REGION[name]
        d.rectangle([sx, ty, sx + seg - 1, ty + th], fill=col)
        f1 = fit(d, name.upper(), BOLD, 9, seg - 4, minsize=6)
        ctext(d, sx + seg / 2, ty + 2, name.upper(), f1, WHITE)
        ctext(d, sx + seg / 2, ty + 14, str(count), F(BOLD, 11), WHITE)
    # markets strip
    ly = 157
    d.rectangle([MARGIN, ly, MARGIN + CW, ly + 15], fill=BLACK)
    d.rectangle([MARGIN, ly, MARGIN + 74, ly + 15], fill=RED)
    ctext(d, MARGIN + 37, ly + 2, "MARKETS", F(BOLD, 10), WHITE)
    mf = fit(d, MARKETS, BOLD, 11, CW - 86, minsize=8)
    d.text((MARGIN + 82, ly + 2), MARKETS, font=mf, fill=GOLD)


# ---------------------------------------------------------------- panels

def draw_panel(d, px, py, pw, ph, p, lead=False):
    (n, loc, region, field, cert, stat, ribbon, headline, summary,
     why, sources, lon, lat, scene) = p
    accent = REGION[region]
    d.rectangle([px, py, px + pw, py + ph], fill=CARD, outline=accent,
                width=2)
    d.rectangle([px, py, px + pw, py + 3], fill=accent)
    # number badge
    bcx, bcy = px + 13, py + 14
    d.ellipse([bcx - 9, bcy - 9, bcx + 9, bcy + 9], fill=accent)
    ctext(d, bcx, bcy - 6, str(n), F(BOLD, 11), WHITE)
    # certainty badge at the right of the header row
    cf = F(BOLD, 8)
    cbw = tw(d, cert, cf) + 10
    d.rounded_rectangle([px + pw - cbw - 5, py + 7, px + pw - 5, py + 20],
                        3, fill=CERT[cert])
    ctext(d, px + pw - 5 - cbw / 2, py + 9, cert, cf, WHITE)
    # tag line (shrink, then truncate with an ellipsis if still wide)
    tag = (loc + " · " + field).upper()
    avail = pw - 32 - cbw - 4
    tf = fit(d, tag, BOLD, 10, avail, minsize=6)
    if tw(d, tag, tf) > avail:
        while tag and tw(d, tag + "…", tf) > avail:
            tag = tag[:-1].rstrip()
        tag += "…"
    d.text((px + 26, py + 8), tag, font=tf, fill=accent)
    # scene
    sx, sy, sw = px + 6, py + 24, pw - 12
    sh = 34
    d.rectangle([sx, sy, sx + sw, sy + sh], fill=SKY)
    SCENES[scene](d, sx, sy, sw, sh)
    if ribbon:
        rf = F(BOLD, 8)
        rw = tw(d, ribbon, rf) + 8
        d.rectangle([sx + sw - rw, sy, sx + sw, sy + 12], fill=DARKRED)
        d.text((sx + sw - rw + 4, sy + 2), ribbon, font=rf, fill=WHITE)
    # stat strip
    sty = sy + sh + 2
    d.rectangle([px + 6, sty, px + pw - 6, sty + 14], fill=BLACK)
    ctext(d, px + pw / 2, sty + 2, stat,
          fit(d, stat, BOLD, 11, pw - 18, minsize=7), WHITE)
    # headline
    hy = sty + 18
    hf = F(BOLD, 12 if lead else 11)
    for ln in wrap(d, headline, hf, pw - 12, 2):
        d.text((px + 6, hy), ln, font=hf, fill=INK)
        hy += 13
    # summary
    sf = F(SANS, 9)
    for ln in wrap(d, summary, sf, pw - 12, 2):
        d.text((px + 6, hy + 1), ln, font=sf, fill=INK)
        hy += 11
    # why-it-matters on leads
    if why:
        wf = F(SANS, 8)
        segs = [("WHY IT MATTERS ", F(BOLD, 8), RED), (why, wf, INK)]
        lines = rich_wrap(d, segs, pw - 12, 2)
        draw_rich(d, px + 6, hy + 2, lines, 10)
    # source credit
    srcf = fit(d, sources, SANS, 8, pw - 12, minsize=6)
    d.text((px + 6, py + ph - 11), sources, font=srcf, fill=GREY)


def draw_numbers_rail(d, rx, ry, rw, rh):
    d.rectangle([rx, ry, rx + rw, ry + rh], fill=NAVY)
    ctext(d, rx + rw / 2, ry + 7, "THE DAY IN NUMBERS", F(BOLD, 14), GOLD)
    y = ry + 32
    for fig, cap in NUMBERS:
        ff = fit(d, fig, BOLD, 21, 74, minsize=12)
        d.text((rx + 12, y), fig, font=ff, fill=WHITE)
        cf = F(SANS, 9)
        lines = wrap(d, cap, cf, rw - 100, 2)
        for i, ln in enumerate(lines):
            d.text((rx + 92, y + 1 + i * 11), ln, font=cf,
                   fill=(198, 206, 224))
        y += 21


# ---------------------------------------------------------------- bottom

LAND = [
    # North America
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80),
     (-85, 70), (-80, 73), (-75, 62), (-65, 60), (-55, 52), (-65, 45),
     (-70, 42), (-74, 39), (-76, 35), (-80, 32), (-80, 26), (-84, 30),
     (-90, 21), (-97, 16), (-105, 20), (-110, 23), (-114, 29),
     (-120, 34), (-124, 40), (-124, 46), (-130, 55), (-150, 60),
     (-165, 60)],
    # Greenland
    [(-45, 60), (-30, 68), (-22, 70), (-20, 76), (-30, 82), (-55, 76),
     (-58, 68)],
    # South America
    [(-80, 9), (-72, 12), (-62, 10), (-52, 5), (-50, 0), (-44, -3),
     (-35, -8), (-39, -13), (-40, -20), (-48, -26), (-52, -33),
     (-58, -39), (-62, -41), (-65, -45), (-67, -50), (-68, -54),
     (-71, -54), (-73, -46), (-73, -37), (-71, -30), (-70, -20),
     (-75, -15), (-79, -8), (-81, -4), (-80, 1)],
    # Africa
    [(-17, 15), (-10, 29), (-6, 35), (3, 37), (10, 37), (11, 34),
     (20, 32), (30, 31), (35, 28), (38, 22), (43, 12), (48, 11),
     (51, 12), (46, 5), (41, -2), (40, -10), (37, -18), (35, -24),
     (32, -29), (26, -34), (19, -35), (17, -32), (14, -22), (12, -15),
     (13, -5), (9, -1), (9, 4), (-8, 5), (-13, 8), (-17, 12)],
    # Eurasia
    [(-10, 36), (-9, 43), (-2, 48), (-5, 50), (0, 52), (5, 53),
     (8, 55), (8, 57), (18, 56), (21, 60), (18, 65), (25, 66),
     (30, 70), (50, 68), (70, 72), (90, 75), (110, 74), (130, 72),
     (150, 70), (170, 66), (178, 65), (170, 60), (160, 55), (158, 52),
     (142, 50), (140, 40), (135, 35), (129, 33), (122, 31), (120, 25),
     (110, 20), (108, 12), (105, 8), (103, 1), (100, 7), (98, 15),
     (94, 17), (91, 22), (88, 22), (86, 20), (80, 13), (77, 8),
     (73, 20), (68, 23), (61, 25), (57, 26), (52, 26), (50, 29),
     (48, 30), (44, 29), (42, 31), (39, 36), (36, 36), (33, 36),
     (30, 36), (27, 37), (23, 36), (19, 40), (15, 38), (12, 44),
     (10, 44), (7, 44), (3, 42), (0, 38), (-2, 37)],
    # Indonesia / Papua
    [(95, 5), (100, 0), (105, -5), (110, -7), (115, -8), (120, -9),
     (125, -10), (131, -3), (136, -2), (141, -3), (147, -6), (147, -9),
     (141, -8), (136, -4), (131, -1), (126, -1), (120, -1), (115, -3),
     (110, -3), (105, -6), (100, -2), (97, 3)],
    # Japan
    [(130, 31), (133, 34), (137, 35), (140, 36), (141, 40), (142, 44),
     (140, 42), (139, 38), (136, 34), (132, 33)],
    # Britain
    [(-5, 50), (-3, 53), (-5, 55), (-3, 57), (-5, 58), (-7, 55),
     (-8, 52), (-6, 50)],
    # Australia
    [(113, -22), (114, -28), (115, -33), (118, -35), (124, -33),
     (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
     (145, -38), (147, -38), (150, -37), (153, -30), (153, -25),
     (151, -24), (146, -19), (142, -15), (142, -11), (137, -12),
     (136, -15), (135, -12), (132, -11), (130, -12), (126, -14),
     (122, -17), (118, -20)],
    # New Zealand
    [(167, -45), (170, -43), (172, -41), (174, -39), (176, -38),
     (174, -37), (172, -40), (169, -46)],
    # Madagascar
    [(43, -16), (47, -15), (50, -16), (48, -20), (47, -24), (45, -25),
     (44, -20), (43, -18)],
]


def draw_map(d, bx, by, bw, bh):
    d.rectangle([bx, by, bx + bw, by + bh], fill=CARD, outline=INK, width=1)
    d.text((bx + 8, by + 6), "WHERE IT HAPPENED · PINS 1-13", font=F(BOLD, 11),
           fill=INK)
    mx, my, mw, mh = bx + 8, by + 24, bw - 16, 138

    def proj(lon, lat):
        return (mx + (lon + 180) / 360 * mw,
                my + (85 - lat) / 145 * mh)

    d.rectangle([mx, my, mx + mw, my + mh], fill=(198, 220, 238))
    for glon in range(-150, 180, 30):
        gx, _ = proj(glon, 85)
        d.line([(gx, my), (gx, my + mh)], fill=(170, 200, 225), width=1)
    for glat in range(-60, 90, 30):
        _, gy = proj(0, glat)
        d.line([(mx, gy), (mx + mw, gy)], fill=(170, 200, 225), width=1)
    for poly in LAND:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=(238, 230, 198), outline=(150, 140, 108))
    # pins (tuple fields 11 and 12 are lon and lat); nudge a pin that
    # would land on an earlier one (panels 3 and 9 are both in DC)
    pf = F(BOLD, 8)
    placed = []
    for p in PANELS:
        cx, cy = proj(p[11], p[12])
        col = REGION[p[2]]
        dx, dy = 0, 0
        while any(abs(cx + dx - ox) < 13 and abs(cy + dy - oy) < 13
                  for ox, oy in placed):
            dx += 11
            dy -= 8
        if dx or dy:
            d.line([(cx, cy), (cx + dx, cy + dy)], fill=col, width=1)
        cx, cy = cx + dx, cy + dy
        placed.append((cx, cy))
        d.ellipse([cx - 6.5, cy - 6.5, cx + 6.5, cy + 6.5], fill=col,
                  outline=WHITE, width=1)
        ctext(d, cx, cy - 5, str(p[0]), pf, WHITE)
    # legend, two columns of five
    ly = my + mh + 8
    names = [name for name, _ in TALLY]
    counts = dict(TALLY)
    lf = F(SANS, 9)
    for i, name in enumerate(names):
        colx = bx + 8 + (i // 5) * (bw // 2)
        rowy = ly + (i % 5) * 15
        d.rectangle([colx, rowy + 2, colx + 9, rowy + 11], fill=REGION[name])
        d.text((colx + 13, rowy + 1), name + " " + str(counts[name]),
               font=lf, fill=INK)
    d.text((bx + 8, by + bh - 13),
           "Pins 1-13 locate the numbered panels above.",
           font=F(SANS, 8), fill=GREY)


def draw_briefs(d, bx, by, bw, bh):
    d.text((bx, by), "ALSO ON THURSDAY", font=F(BOLD, 14), fill=RED)
    sub = " · 27 more dated briefs"
    d.text((bx + tw(d, "ALSO ON THURSDAY", F(BOLD, 14)), by + 2), sub,
           font=F(SANS, 10), fill=GREY)
    cols = [BRIEFS[:14], BRIEFS[14:]]
    colw = (bw - 14) // 2
    nf, tf, sf = F(BOLD, 8), F(SANS, 8), F(SANS, 8)
    for ci, col in enumerate(cols):
        cx = bx + ci * (colw + 14)
        cy = by + 20
        for n, text, source in col:
            segs = [(str(n) + ". ", nf, NAVY), (text + " ", tf, INK),
                    ("(" + source + ")", sf, GREY)]
            lines = rich_wrap(d, segs, colw, 2)
            draw_rich(d, cx, cy, lines, 10)
            cy += 20


def draw_date_check(d, by):
    d.rectangle([MARGIN, by, MARGIN + CW, H - MARGIN], fill=(244, 238, 226),
                outline=INK, width=1)
    d.rectangle([MARGIN, by, MARGIN + 62, H - MARGIN], fill=RED)
    ctext(d, MARGIN + 31, by + 24, "DATE", F(BOLD, 13), WHITE)
    ctext(d, MARGIN + 31, by + 40, "CHECK", F(BOLD, 13), WHITE)
    tx = MARGIN + 72
    tf = F(SANS, 9)
    y = by + 6
    for ln in wrap(d, DATE_CHECK, tf, MARGIN + CW - tx - 6, 5):
        d.text((tx, y), ln, font=tf, fill=INK)
        y += 11
    d.text((tx, y + 2), LEGEND, font=F(BOLD, 9), fill=NAVY)
    d.text((tx, y + 15), "Pictures are drawn illustrations, "
           "not photographs.", font=F(SANS, 9), fill=GREY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_header(d)
    # row 1: three leads + numbers rail
    for i in range(3):
        draw_panel(d, MARGIN + i * 249, 172, 243, 162, PANELS[i], lead=True)
    draw_numbers_rail(d, 757, 172, 257, 162)
    # rows 2 and 3: five panels each
    for r, y in enumerate((338, 482)):
        for c in range(5):
            draw_panel(d, MARGIN + c * 202, y, 196, 140,
                       PANELS[3 + r * 5 + c])
    # bottom section
    draw_map(d, MARGIN, 626, 300, 300)
    draw_briefs(d, 318, 626, 696, 300)
    draw_date_check(d, 930)
    out = os.path.join(HERE, "entry.png")
    img.save(out)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
