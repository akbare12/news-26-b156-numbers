#!/usr/bin/env python3
"""news-image-20261126, b156, layout V152 (fresh build, numbers angle).

V152 composition (new, unlike V1-V151): masthead + DATE CHECK strip,
then THREE hero bands stacked full-width (art right, text left, big
number on the left edge), 10 cards in 5x2, a full-width PANORAMA world
map strip, a map legend line, ALSO in 4 columns, a timeline strip and
a footer. No text is ever drawn on top of art: every scene is drawn on
its own layer sized exactly to its art box, then pasted.

Revision 27 Nov 2026 (b156 reviser): pin 1 NYC and pin 11 WASHINGTON
now draw at offset centres with leader lines (their geographic points
are ~8.6 px apart, less than a pin diameter), plus a pin-vs-pin
non-overlap assert; ALSO item 32 replaced (NATO AWACS was a 23 Nov
story, not 26 Nov) with the Eisenkot coalition deal.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


F_TITLE = font(FB, 30)
F_DATE = font(FB, 14)
F_SUB = font(FR, 11)
F_DC = font(FR, 12)
F_HNUM = font(FB, 26)
F_HT = font(FB, 17)
F_HD = font(FR, 11)
F_WHY = font(FB, 10)
F_STAT = font(FB, 11)
F_CK = font(FB, 8)
F_CT = font(FB, 10)
F_CD = font(FR, 9)
F_CS = font(FB, 9)
F_ALSO = font(FR, 9)
F_LEG = font(FR, 9)
F_TL = font(FB, 8)
F_TLE = font(FR, 8)
F_FT = font(FR, 9)
F_PIN = font(FB, 7)

NAVY = (13, 27, 62)
NAVY2 = (24, 48, 96)
GOLD = (255, 196, 66)
GOLD_D = (176, 124, 0)
INK = (18, 18, 18)
PAPER = (250, 247, 240)
CARD = (255, 255, 255)
LINE = (180, 175, 165)
RED = (200, 40, 35)
TEAL = (14, 110, 110)
OCEAN = (72, 132, 192)
LAND = (122, 176, 106)
LAND_EDGE = (70, 120, 70)

# ---------------------------------------------------------------- data
HEROES = [
    {
        "num": "01", "tag": "[C]", "place": "NEW YORK",
        "title": "MACY'S 100TH PARADE POSTPONED",
        "deck": "New York's 100th Thanksgiving parade is postponed for the "
                "first time ever over weather, with 60 mph gusts grounding "
                "its giant balloons until Saturday.",
        "why": "WHY IT MATTERS: America's most iconic Thanksgiving parade "
               "moves to Saturday, and balloon safety rules face a rethink "
               "after a century.",
        "stat": "100TH  ·  FIRST WEATHER DELAY  ·  GUSTS 60 MPH",
        "scene": "balloon",
    },
    {
        "num": "02", "tag": "[CL]", "place": "STRAIT OF HORMUZ",
        "title": "IRGC: 2 TANKERS HIT BY MINES",
        "deck": "Iran's IRGC claims two tankers, one a supertanker carrying "
                "over 2 million barrels, exploded after hitting mines near "
                "Khasab in the Strait of Hormuz.",
        "why": "WHY IT MATTERS: The claim widens the Iran war to the "
               "world's key oil chokepoint, and Brent crude rose to $93.8 "
               "a barrel.",
        "stat": "2M BARRELS  ·  BRENT $93.8 (+0.9%)",
        "scene": "tanker",
    },
    {
        "num": "03", "tag": "[C]", "place": "GLOBAL MARKETS",
        "title": "TRUMP TARIFFS: MARKETS REBOUND",
        "deck": "Global markets rebound as investors judge Trump's new "
                "tariff salvo on 14 partners less harsh than feared, with "
                "Europe and Asia rising.",
        "why": "WHY IT MATTERS: The rebound eases fears of a wider trade "
               "shock, since the new duties will not stack on July's "
               "tariffs.",
        "stat": "14 PARTNERS  ·  20% CHINA  ·  STOXX +1.6%",
        "scene": "chart",
    },
]

CARDS = [
    ("GAZA", "[C]", "GAZA: HAMAS EDUCATION OFFICIAL KILLED",
     "Israeli strike in Deir al-Balah kills Khaled Abu Nada and his wife.",
     "9 KILLED OVERNIGHT", "gaza"),
    ("KYIV", "[C]", "KYIV: BALLISTIC STRIKE HITS MALL",
     "Missiles and 113 drones hit Kyiv; a mall in Desnianskyi is struck.",
     "7 HURT · 113 DRONES", "kyiv"),
    ("BOGOR", "[C]", "BOGOR: FLOODED GOLD MINE",
     "Illegal gold mine floods in Bogor, trapping miners 100 metres down.",
     "13 DEAD · 13 MISSING", "bogor"),
    ("JERUSALEM", "[C]", "NETANYAHU: JUDGE URGES CHARGE DROPPED",
     "Judge urges prosecutors to drop Case 4000, the sole bribery charge.",
     "CASE 4000 · BRIBERY", "court"),
    ("PYONGYANG", "[R]", "N. KOREA: KIM TOURS NUCLEAR PLANT",
     "Kim tours a nuclear-material plant and urges tactical nuclear use.",
     "TACTICAL NUCLEAR PUSH", "nuke"),
    ("WASHINGTON", "[C]", "SPACEX: 1M SATELLITES APPROVED",
     "FCC lets SpaceX launch up to 1 million orbital compute modules.",
     "1M ORBITAL MODULES", "space"),
    ("LONDON", "[C]", "UK: NET MIGRATION FALLS TO 77,000",
     "Net migration falls to 77,000 in the year to June, lowest since 1997.",
     "77,000 · LOWEST SINCE 1997", "uk"),
    ("MOSCOW", "[C]", "RUSSIA: RECORD MILITARY BUDGET",
     "Russia approves a record post-Soviet military budget.",
     "RECORD POST-SOVIET", "budget"),
    ("BANGKOK", "[C]", "BANGKOK: OIL DEPOT BLAST",
     "Blast at a Bangkok oil depot injures 7; evacuation warning issued.",
     "7 HURT · FIRE OUT IN 30 MIN", "fire"),
    ("COLOGNE", "[C]", "GERMANY: SYNAGOGUE PLOT FOILED",
     "Two Iraqi suspects held in Cologne and Heidelberg over a March plot.",
     "2 HELD · COLOGNE + HEIDELBERG", "shield"),
]

ALSO = [
    "UKMTO: blast near tanker 50 nm west of Dubai [R]",
    "UKMTO: tanker hit east of Khasab, 25 Nov [CL]",
    "Saudi downs 2 missiles to Riyadh, 25 Nov [CL]",
    "Houthi claim on Ras Tanura, 25 Nov [CL]",
    "Philadelphia parade cancelled over weather [C]",
    "Parade rescheduled Sat 28 Nov, 08:30 ET [C]",
    "NBC airs 2025 parade rerun Thursday [C]",
    "NYC bars balloons over 23 mph wind [C]",
    "OPEC+ meets 29 Nov on 2027 output [C]",
    "Nvidia -3.91% to $149.30 [C]",
    "Tariff hearings 25 Jan; rollout Feb/Mar [R]",
    "Ebola in Congo: 12,021 cases, 5,904 dead [C]",
    "Kryvyi Rih strike leaves 18 wounded [C]",
    "Kharkiv couple aged 37, 38 killed [C]",
    "Ukraine hits 5 jets at Savasleyka [R]",
    "Pump station fire in Bashkortostan [R]",
    "Merz warns Russia aims beyond Ukraine [R]",
    "UK on alert over drone threat to airbases [C]",
    "Norse Atlantic halts flights; bankruptcy [C]",
    "Poundland in administration; 11,000 jobs [C]",
    "Malaysia sues Google for $146m [C]",
    "Kenya court halts US-backed Ebola facility [C]",
    "Belarus offers to fly Zelensky; he declines [R]",
    "Kushner: Putin 'grandmaster of politics' [R]",
    "Estonia decides to shut its border [C]",
    "Copernicus confirms longest stretch above 2C [C]",
    "Nvidia halts AI server shipments, 4 nations [R]",
    "US Bitcoin funds hit record $4.94bn [C]",
    "Bank of Korea raises rate 0.25pp to 3.25% [C]",
    "ECB picks De Cos as next president [C]",
    "Guinea-Bissau election delayed to 2028 [C]",
    "Eisenkot seals first Israeli coalition deal [R]",
    "Diesel tanker sinks off Ibiza, 1 killed [C]",
    "Spain votes in election on 29 Nov [C]",
    "Andy Taylor dies aged 65 [C]",
    "Steelers release Aaron Rodgers [C]",
    "Musk pledges 2 SpaceX shares per child [R]",
]

DATE_CHECK = [
    "DATE CHECK — NOT 26 NOV: COP31 failed 22 Nov · Shenzhou-24 launched 25 Nov · Cairo tanker blast, 31 dead, 25 Nov · Cartagena freed 25 Nov",
    "Australia–Solomon pact 25 Nov · UK energy cap +26% announced 25 Nov · Huawei convicted 24 Nov — all excluded from today's stories.",
]

TIMELINE = [
    ("00:00", "Kyiv mall hit overnight"),
    ("04:00", "Gaza strike kills 9"),
    ("08:00", "Parade delay stands"),
    ("10:00", "NYC wind warning"),
    ("12:00", "Hormuz mine claim"),
    ("16:00", "Markets rebound"),
    ("20:00", "UK migration falls"),
    ("23:00", "Kim nuclear tour"),
]

PINS = [  # (number, lon, lat, legend label)
    (1, -74.0, 40.7, "NYC"), (2, 56.2, 26.2, "HORMUZ"),
    (3, -0.1, 51.5, "LONDON"), (4, 34.5, 31.5, "GAZA"),
    (5, 30.5, 50.4, "KYIV"), (6, 37.6, 55.7, "MOSCOW"),
    (7, 100.5, 13.7, "BANGKOK"), (8, 106.8, -6.2, "BOGOR"),
    (9, 7.0, 50.9, "COLOGNE"), (10, 46.7, 24.6, "RIYADH"),
    (11, -77.0, 38.9, "WASHINGTON"), (12, 125.7, 39.0, "PYONGYANG"),
]

LAND_POLYS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 60),
     (-55, 47), (-70, 42), (-75, 35), (-80, 25), (-90, 21), (-97, 16),
     (-105, 20), (-115, 28), (-125, 40), (-125, 49), (-140, 60), (-165, 60)],
    [(-55, 60), (-40, 65), (-30, 70), (-45, 76), (-60, 76), (-58, 70)],
    [(-80, 10), (-75, 5), (-60, 0), (-50, -5), (-35, -8), (-40, -20),
     (-50, -30), (-60, -35), (-70, -40), (-73, -50), (-70, -55),
     (-65, -45), (-70, -30), (-75, -18), (-80, -5)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31),
     (35, 28), (43, 12), (51, 11), (48, 0), (40, -10), (35, -20),
     (30, -35), (20, -35), (15, -27), (12, -18), (9, -1), (-8, 4)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 59), (28, 60), (30, 62), (35, 65), (45, 68),
     (55, 69), (70, 72), (90, 75), (110, 76), (130, 72), (150, 70),
     (170, 67), (178, 65), (170, 60), (162, 56), (158, 52), (142, 50),
     (140, 40), (135, 35), (130, 33), (127, 35), (122, 38), (120, 32),
     (115, 23), (108, 18), (105, 10), (100, 8), (98, 12), (95, 16),
     (92, 22), (88, 22), (80, 15), (77, 8), (73, 20), (66, 25),
     (60, 25), (57, 26), (52, 28), (48, 30), (44, 29), (40, 36),
     (36, 36), (30, 36), (27, 37), (23, 36), (19, 40), (15, 44),
     (12, 44), (8, 44), (3, 43), (-2, 37), (-9, 37)],
    [(-5, 50), (-3, 53), (-5, 56), (-2, 58), (0, 53), (1, 51), (-3, 50)],
    [(130, 31), (132, 33), (135, 34), (138, 35), (140, 38), (142, 42),
     (144, 44), (141, 40), (139, 37)],
    [(95, 5), (100, 0), (104, -5), (106, -6), (102, -3), (97, 3)],
    [(105, -6.0), (108, -6.0), (111, -6.5), (114, -7.0), (114, -8.5),
     (110, -8.5), (106, -8.0), (105, -7.0)],
    [(109, 1), (113, 4), (117, 6), (119, 1), (117, -3), (112, -3), (109, 0)],
    [(131, -1), (136, -2), (141, -3), (147, -6), (150, -9), (146, -8),
     (141, -8), (135, -4), (131, -2)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (129, -32),
     (132, -32), (137, -35), (140, -38), (145, -38), (150, -37),
     (153, -27), (150, -22), (146, -19), (142, -11), (137, -12),
     (135, -15), (132, -12), (130, -13), (126, -14), (122, -17),
     (118, -20)],
    [(44, -16), (47, -15), (50, -16), (49, -20), (45, -25), (43, -22)],
    [(32, 31), (34, 29), (36, 29), (36, 36), (32, 36)],
    [(39, 32), (43, 28), (48, 28), (52, 25), (55, 24), (57, 26),
     (59, 22), (55, 17), (51, 15), (48, 14), (43, 13), (40, 16),
     (39, 21), (39, 28)],
    [(98, 16), (101, 14), (103, 10), (101, 7), (99, 9), (98, 12)],
    [(55.5, 25.0), (55.8, 27.0), (57.0, 27.0), (57.0, 25.5), (56.0, 25.0)],
]

# Drawn-position offsets (px) for pins whose geographic points sit too
# close together to read: pin 1 NYC (-74.0, 40.7) and pin 11 WASHINGTON
# (-77.0, 38.9) are only ~8.6 px apart while a pin radius is 7 px, so
# pin 11 used to cover pin 1 entirely. Each offset pin is drawn at its
# offset centre with a short leader line back to its true geographic
# point (marked by a small red dot); the legend and pin numbers are
# unchanged. All other pins draw at their geographic point.
PIN_OFFSETS = {1: (-16, -14), 11: (16, 13)}

# ---------------------------------------------------------------- helpers
TEXT_BOXES = []   # (x0, y0, x1, y1, label)
ART_BOXES = []    # (x0, y0, x1, y1, label)


def tw(draw, text, fnt):
    return draw.textbbox((0, 0), text, font=fnt)[2]


def th(draw, text, fnt):
    b = draw.textbbox((0, 0), text, font=fnt)
    return b[3] - b[1]


def reg(x0, y0, x1, y1, label):
    TEXT_BOXES.append((x0, y0, x1, y1, label))


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if tw(draw, trial, fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, parent, label, lh=None):
    if lh is None:
        lh = th(draw, "Ag", fnt) + 3
    y0 = y
    last_bottom = y
    for ln in lines:
        b = draw.textbbox((x, y), ln, font=fnt)
        draw.text((x, y), ln, font=fnt, fill=fill)
        reg(b[0], b[1], b[2], b[3], label)
        assert b[0] >= parent[0] + 2 and b[1] >= parent[1] + 2, label
        assert b[2] <= parent[2] - 2 and b[3] <= parent[3] - 2, label
        last_bottom = b[3]
        y += lh
    return (x, y0, x + max((tw(draw, ln, fnt) for ln in lines), default=0),
            last_bottom)


def box_overlap(a, b):
    return not (a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1])

# ---------------------------------------------------------------- scenes
def scene_layer(w, h, kind):
    lay = Image.new("RGB", (w, h), (235, 240, 245))
    d = ImageDraw.Draw(lay)
    if kind == "balloon":
        d.rectangle([0, 0, w, h], fill=(150, 190, 225))
        d.ellipse([8, 6, 52, 22], fill=(255, 255, 255))
        d.ellipse([w - 70, 14, w - 20, 28], fill=(255, 255, 255))
        d.ellipse([w // 2 - 52, 2, w // 2 + 52, 62], fill=(200, 40, 35))
        d.ellipse([w // 2 - 52, 2, w // 2 + 52, 62], outline=(140, 20, 20), width=2)
        d.polygon([(w // 2 - 20, 10), (w // 2 + 20, 10), (w // 2 + 14, 58),
                   (w // 2 - 14, 58)], fill=(40, 80, 160))
        d.polygon([(w // 2 - 52, 30), (w // 2 - 30, 30), (w // 2 - 30, 52),
                   (w // 2 - 52, 52)], fill=(255, 196, 66))
        d.line([(w // 2 - 18, 62), (w // 2 - 12, 78)], fill=(60, 40, 20), width=2)
        d.line([(w // 2 + 18, 62), (w // 2 + 12, 78)], fill=(60, 40, 20), width=2)
        d.rectangle([w // 2 - 14, 78, w // 2 + 14, 92], fill=(120, 80, 40))
        d.rectangle([0, h - 6, w, h], fill=(90, 110, 90))
    elif kind == "tanker":
        d.rectangle([0, 0, w, h], fill=(240, 180, 90))
        d.rectangle([0, h - 26, w, h], fill=(30, 70, 110))
        d.rectangle([w // 2 - 110, h - 52, w // 2 + 110, h - 26], fill=(25, 25, 25))
        d.rectangle([w // 2 + 60, h - 72, w // 2 + 100, h - 52], fill=(200, 200, 200))
        for fx, fh in [(-70, 34), (-40, 48), (-10, 30), (20, 42)]:
            cx = w // 2 + fx
            d.polygon([(cx - 12, h - 52), (cx, h - 52 - fh), (cx + 12, h - 52)],
                      fill=(255, 120, 0))
            d.polygon([(cx - 6, h - 52), (cx, h - 52 - fh + 14), (cx + 6, h - 52)],
                      fill=(255, 220, 60))
        d.ellipse([w - 46, 8, w - 22, 32], fill=(40, 40, 40))
        d.ellipse([w - 40, 14, w - 28, 26], fill=(255, 196, 66))
        d.ellipse([30, 10, 46, 26], fill=(40, 40, 40))
    elif kind == "chart":
        d.rectangle([0, 0, w, h], fill=(255, 255, 255))
        for gy in range(12, h - 8, 16):
            d.line([(8, gy), (w - 8, gy)], fill=(225, 225, 225), width=1)
        pts = [(12, h - 22), (60, h - 34), (105, h - 28), (150, h - 48),
               (195, h - 44), (240, h - 62), (285, h - 70)]
        for i in range(len(pts) - 1):
            d.line([pts[i], pts[i + 1]], fill=(14, 140, 90), width=3)
        for x, y in pts:
            d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(14, 140, 90))
        d.polygon([(12, h - 22), (60, h - 34), (105, h - 28), (150, h - 48),
                   (195, h - 44), (240, h - 62), (285, h - 70),
                   (285, h - 8), (12, h - 8)], fill=(14, 140, 90))
        d.rectangle([0, 0, w, 4], fill=(14, 110, 110))
    elif kind in ("gaza", "kyiv", "bogor", "court", "nuke", "space",
                  "uk", "budget", "fire", "shield"):
        d.rectangle([0, 0, w, h], fill=(24, 48, 96))
        if kind == "gaza":
            for bx in (14, 62, 110, 152):
                d.rectangle([bx, 8, bx + 34, 32], fill=(120, 120, 130))
                d.rectangle([bx + 6, 14, bx + 12, 20], fill=(255, 220, 100))
                d.rectangle([bx + 20, 14, bx + 26, 20], fill=(255, 220, 100))
        elif kind == "kyiv":
            d.rectangle([20, 12, 172, 30], fill=(90, 140, 200))
            d.polygon([(20, 12), (96, 2), (172, 12)], fill=(200, 60, 50))
            d.rectangle([40, 18, 52, 30], fill=(255, 220, 100))
            d.rectangle([140, 18, 152, 30], fill=(255, 220, 100))
        elif kind == "bogor":
            d.rectangle([0, 20, w, 34], fill=(90, 70, 40))
            d.polygon([(70, 20), (96, 2), (122, 20)], fill=(60, 45, 25))
            d.ellipse([88, 6, 104, 18], fill=(255, 196, 66))
        elif kind == "court":
            d.rectangle([86, 4, 106, 12], fill=(255, 196, 66))
            d.line([(96, 12), (96, 28)], fill=(255, 255, 255), width=3)
            d.line([(70, 28), (122, 28)], fill=(255, 255, 255), width=3)
        elif kind == "nuke":
            d.ellipse([78, 4, 114, 32], outline=(255, 196, 66), width=3)
            for a in range(0, 360, 60):
                import math
                x1 = 96 + 12 * math.cos(math.radians(a))
                y1 = 18 + 12 * math.sin(math.radians(a))
                d.ellipse([x1 - 3, y1 - 3, x1 + 3, y1 + 3], fill=(255, 196, 66))
            d.ellipse([93, 15, 99, 21], fill=(255, 196, 66))
        elif kind == "space":
            d.ellipse([88, 8, 104, 20], fill=(255, 255, 255))
            d.rectangle([70, 14, 88, 18], fill=(120, 180, 255))
            d.rectangle([104, 14, 122, 18], fill=(120, 180, 255))
            for sx, sy in [(30, 8), (150, 26), (170, 8), (50, 26)]:
                d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))
        elif kind == "uk":
            d.rectangle([20, 22, 60, 30], fill=(200, 60, 50))
            d.rectangle([70, 16, 110, 30], fill=(255, 196, 66))
            d.rectangle([120, 10, 160, 30], fill=(14, 140, 90))
        elif kind == "budget":
            d.rectangle([30, 18, 60, 30], fill=(255, 196, 66))
            d.rectangle([70, 12, 100, 30], fill=(255, 220, 100))
            d.rectangle([110, 6, 140, 30], fill=(255, 240, 160))
        elif kind == "fire":
            d.polygon([(96, 2), (116, 26), (76, 26)], fill=(255, 120, 0))
            d.polygon([(96, 12), (108, 26), (84, 26)], fill=(255, 220, 60))
        elif kind == "shield":
            d.polygon([(96, 2), (122, 8), (122, 18), (96, 32), (70, 18),
                       (70, 8)], fill=(14, 140, 90))
            d.line([(86, 16), (93, 23), (108, 9)], fill=(255, 255, 255), width=3)
    return lay


# ---------------------------------------------------------------- map
MAP_BOX = (12, 638, 1012, 792)


def project(lon, lat):
    x = MAP_BOX[0] + (lon + 170.0) / 360.0 * (MAP_BOX[2] - MAP_BOX[0])
    y = MAP_BOX[1] + (84.0 - lat) / 142.0 * (MAP_BOX[3] - MAP_BOX[1])
    return x, y


def build_map():
    mw, mh = MAP_BOX[2] - MAP_BOX[0], MAP_BOX[3] - MAP_BOX[1]
    lay = Image.new("RGB", (mw, mh), OCEAN)
    d = ImageDraw.Draw(lay)
    for poly in LAND_POLYS:
        pts = [(project(lon, lat)[0] - MAP_BOX[0],
                project(lon, lat)[1] - MAP_BOX[1]) for lon, lat in poly]
        d.polygon(pts, fill=LAND)
    pin_boxes = []
    drawn = []   # (drawn centre x, drawn centre y, number), layer coords
    for num, lon, lat, _lab in PINS:
        cx, cy = project(lon, lat)
        lx, ly = cx - MAP_BOX[0], cy - MAP_BOX[1]
        # PIN ON LAND — pixel check, not point-in-polygon; this checks
        # the TRUE geographic point, never the offset drawn centre.
        px = lay.getpixel((int(round(lx)), int(round(ly))))
        assert px == LAND, ("pin %d off land: pixel %s at (%.1f,%.1f)"
                            % (num, px, lx, ly))
        r = 7
        ox, oy = PIN_OFFSETS.get(num, (0, 0))
        dx, dy = lx + ox, ly + oy
        if (ox, oy) != (0, 0):
            # leader line from the true point to the offset circle
            d.line([(lx, ly), (dx, dy)], fill=(255, 255, 255), width=1)
            d.ellipse([lx - 2, ly - 2, lx + 2, ly + 2], fill=RED,
                      outline=(255, 255, 255), width=1)
        d.ellipse([dx - r, dy - r, dx + r, dy + r], fill=RED,
                  outline=(255, 255, 255), width=1)
        s = str(num)
        sw = d.textbbox((0, 0), s, font=F_PIN)[2]
        assert sw <= 14, "pin %d label too wide %d" % (num, sw)
        d.text((dx - sw / 2, dy - 5), s, font=F_PIN, fill=(255, 255, 255))
        pin_boxes.append((cx + ox - r, cy + oy - r,
                          cx + ox + r, cy + oy + r, num))
        drawn.append((dx, dy, num))
        assert dx - r >= 2 and dy - r >= 2, "pin %d off panel" % num
        assert dx + r <= mw - 2 and dy + r <= mh - 2, \
            "pin %d off panel" % num
    # PIN-VS-PIN: drawn circles must not overlap — centre distance at
    # least 2*radius + 2 px. (The old code only checked pins inside the
    # panel, which is why pin 1 NYC hid under pin 11 Washington.)
    for i in range(len(drawn)):
        for j in range(i + 1, len(drawn)):
            x1, y1, n1 = drawn[i]
            x2, y2, n2 = drawn[j]
            dist = ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5
            assert dist >= 2 * r + 2, \
                "pins %d and %d overlap: %.1f px apart" % (n1, n2, dist)
    return lay, pin_boxes

# ---------------------------------------------------------------- render
def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead (0-62)
    mast = (0, 0, W, 62)
    d.rectangle(mast, fill=NAVY)
    b = d.textbbox((24, 10), "THE WORLD IN ONE DAY", font=F_TITLE)
    d.text((24, 10), "THE WORLD IN ONE DAY", font=F_TITLE, fill=(255, 255, 255))
    reg(b[0], b[1], b[2], b[3], "masthead title")
    assert b[2] <= mast[2] - 2 and b[3] <= mast[3] - 2
    dt = "THURSDAY 26 NOVEMBER 2026"
    bw = tw(d, dt, F_DATE)
    b2 = d.textbbox((W - 24 - bw, 14), dt, font=F_DATE)
    d.text((W - 24 - bw, 14), dt, font=F_DATE, fill=GOLD)
    reg(b2[0], b2[1], b2[2], b2[3], "masthead date")
    sub = "World news of Thursday 26 November 2026  ·  50 stories  ·  10+ regions"
    b3 = d.textbbox((24, 44), sub, font=F_SUB)
    d.text((24, 44), sub, font=F_SUB, fill=(200, 210, 235))
    reg(b3[0], b3[1], b3[2], b3[3], "masthead sub")

    # DATE CHECK strip (62-102), two lines
    dc = (0, 62, W, 102)
    d.rectangle(dc, fill=GOLD)
    y = 65
    for i, line in enumerate(DATE_CHECK):
        b = d.textbbox((24, y), line, font=F_DC)
        d.text((24, y), line, font=F_DC, fill=(40, 25, 0))
        reg(b[0], b[1], b[2], b[3], "date check %d" % i)
        assert b[2] <= dc[2] - 24, "date check line %d overflows" % i
        y += 18

    # hero bands, full-width stacked (102-420)
    hy = 102
    hero_boxes = []
    for hero in HEROES:
        band = (12, hy, 1012, hy + 106)
        hero_boxes.append(band)
        d.rectangle(band, fill=CARD, outline=LINE, width=1)
        d.rectangle([12, hy, 12 + 6, hy + 106], fill=RED if hero["num"] == "02"
                    else TEAL if hero["num"] == "03" else NAVY2)
        # art on its own layer, right side only
        art = (700, hy + 6, 1006, hy + 100)
        ART_BOXES.append((art[0], art[1], art[2], art[3],
                          "hero art " + hero["num"]))
        lay = scene_layer(art[2] - art[0], art[3] - art[1], hero["scene"])
        img.paste(lay, (art[0], art[1]))
        tx = 30
        nb = d.textbbox((tx, hy + 8), hero["num"], font=F_HNUM)
        d.text((tx, hy + 8), hero["num"], font=F_HNUM, fill=NAVY2)
        reg(nb[0], nb[1], nb[2], nb[3], "hero num " + hero["num"])
        title = "%s  %s · %s" % (hero["title"], hero["tag"], hero["place"])
        tb = d.textbbox((78, hy + 12), title, font=F_HT)
        d.text((78, hy + 12), title, font=F_HT, fill=INK)
        reg(tb[0], tb[1], tb[2], tb[3], "hero title " + hero["num"])
        assert tb[2] <= 694, "hero title overflows into art"
        deck_lines = wrap(d, hero["deck"], F_HD, 606)
        assert len(deck_lines) <= 2, "hero deck too long: %s" % deck_lines
        dek = draw_lines(d, deck_lines, 78, hy + 34, F_HD, (50, 50, 50),
                         band, "hero deck " + hero["num"], lh=14)
        why_lines = wrap(d, hero["why"], F_WHY, 606)
        assert len(why_lines) <= 2, "hero why too long"
        why = draw_lines(d, why_lines, 78, hy + 64, F_WHY, NAVY2,
                         band, "hero why " + hero["num"], lh=13)
        assert not box_overlap(dek, why), "dek vs WHY overlap"
        sb = d.textbbox((78, hy + 90), hero["stat"], font=F_STAT)
        d.text((78, hy + 90), hero["stat"], font=F_STAT, fill=RED)
        reg(sb[0], sb[1], sb[2], sb[3], "hero stat " + hero["num"])
        assert sb[2] <= 694, "hero stat overflows into art"
        assert sb[3] <= band[3] - 2, "hero stat below band"
        hy += 106

    # cards 5x2 (420-638)
    col_xs = [12, 214, 416, 618, 820]
    row_ys = [420, 529]
    for idx, (place, tag, title, deck, stat, kind) in enumerate(CARDS):
        cx = col_xs[idx % 5]
        cy = row_ys[idx // 5]
        card = (cx, cy, cx + 192, cy + 109)
        d.rectangle(card, fill=CARD, outline=LINE, width=1)
        art = (cx + 1, cy + 1, cx + 191, cy + 35)
        ART_BOXES.append((art[0], art[1], art[2], art[3],
                          "card art %d" % (idx + 1)))
        lay = scene_layer(art[2] - art[0], art[3] - art[1], kind)
        img.paste(lay, (art[0], art[1]))
        kb = d.textbbox((cx + 8, cy + 40), "%s · %s" % (place, tag), font=F_CK)
        d.text((cx + 8, cy + 40), "%s · %s" % (place, tag), font=F_CK,
               fill=TEAL)
        reg(kb[0], kb[1], kb[2], kb[3], "card kicker %d" % (idx + 1))
        t_lines = wrap(d, title, F_CT, 176)
        assert len(t_lines) <= 2, "card title too long: %s" % t_lines
        draw_lines(d, t_lines, cx + 8, cy + 49, F_CT, INK, card,
                   "card title %d" % (idx + 1), lh=11)
        d_lines = wrap(d, deck, F_CD, 176)
        assert len(d_lines) <= 2, "card deck too long: %s" % d_lines
        draw_lines(d, d_lines, cx + 8, cy + 72, F_CD, (60, 60, 60), card,
                   "card deck %d" % (idx + 1), lh=10)
        st = d.textbbox((cx + 8, cy + 95), stat, font=F_CS)
        d.text((cx + 8, cy + 95), stat, font=F_CS, fill=RED)
        reg(st[0], st[1], st[2], st[3], "card stat %d" % (idx + 1))
        assert st[2] <= card[2] - 4, "card stat overflows"

    # panorama map strip (638-792) — own layer, exact panel size
    map_lay, _pins = build_map()
    img.paste(map_lay, (MAP_BOX[0], MAP_BOX[1]))
    d.rectangle(MAP_BOX, outline=NAVY2, width=2)
    d2 = ImageDraw.Draw(img)

    # map legend line (792-816)
    leg = "MAP: " + "  ·  ".join("%d %s" % (n, lab)
                                 for n, _lo, _la, lab in PINS)
    lb = d2.textbbox((12, 796), leg, font=F_LEG)
    d2.text((12, 796), leg, font=F_LEG, fill=INK)
    reg(lb[0], lb[1], lb[2], lb[3], "map legend")
    assert lb[2] <= 1012, "map legend overflows"

    # ALSO header + 4 columns (816-960)
    ah = d2.textbbox((12, 820), "ALSO ON 26 NOVEMBER", font=F_STAT)
    d2.text((12, 820), "ALSO ON 26 NOVEMBER", font=F_STAT, fill=NAVY2)
    reg(ah[0], ah[1], ah[2], ah[3], "also header")
    also_xs = [12, 265, 518, 771]
    also_w = 241
    cols = [ALSO[0:10], ALSO[10:19], ALSO[19:28], ALSO[28:37]]
    assert sum(len(c) for c in cols) == 37
    for ci, col in enumerate(cols):
        x = also_xs[ci]
        y = 840
        for item in col:
            assert tw(d2, item, F_ALSO) <= also_w, "also too wide: %s" % item
            assert item.count("[") == 1 and item.endswith((" [C]", " [R]",
                                                           " [CL]")), item
            b = d2.textbbox((x, y), item, font=F_ALSO)
            d2.text((x, y), "• " + item, font=F_ALSO, fill=INK)
            # bullet shifts text right; measure with bullet too
            bw2 = tw(d2, "• " + item, F_ALSO)
            assert bw2 <= also_w + 12, "also+bullet too wide: %s" % item
            reg(b[0], b[1], b[2], b[3], "also %d" % ci)
            y += 12
    # timeline strip (962-986)
    d2.rectangle([0, 962, W, 986], fill=NAVY)
    labels = [t for t, _e in TIMELINE]
    assert len(set(labels)) == len(labels), "timeline labels not unique"
    for i, (t, ev) in enumerate(TIMELINE):
        x = 12 + i * 126
        assert len(ev) <= 28, "timeline event too long"
        tb = d2.textbbox((x, 964), t, font=F_TL)
        d2.text((x, 964), t, font=F_TL, fill=GOLD)
        reg(tb[0], tb[1], tb[2], tb[3], "timeline time %d" % i)
        eb = d2.textbbox((x, 975), ev, font=F_TLE)
        d2.text((x, 975), ev, font=F_TLE, fill=(220, 225, 240))
        reg(eb[0], eb[1], eb[2], eb[3], "timeline event %d" % i)
        assert eb[2] <= x + 124, "timeline event overflows slot"

    # footer (986-1024)
    ft1 = "Sources: Reuters · AP · BBC · CNN · UKMTO · FCC · ONS · KCNA"
    fb = d2.textbbox((12, 998), ft1, font=F_FT)
    d2.text((12, 998), ft1, font=F_FT, fill=(90, 90, 90))
    reg(fb[0], fb[1], fb[2], fb[3], "footer sources")
    ft2 = "All stories 26 Nov 2026 unless noted  ·  news-image-20261126"
    fw = tw(d2, ft2, F_FT)
    fb2 = d2.textbbox((W - 12 - fw, 998), ft2, font=F_FT)
    d2.text((W - 12 - fw, 998), ft2, font=F_FT, fill=(90, 90, 90))
    reg(fb2[0], fb2[1], fb2[2], fb2[3], "footer note")

    # ---------------------------------------------------------- asserts
    for (x0, y0, x1, y1, lab) in TEXT_BOXES:
        assert 0 <= x0 and 0 <= y0 and x1 <= W and y1 <= H, lab
    for a in ART_BOXES:
        for (x0, y0, x1, y1, lab) in TEXT_BOXES:
            assert not box_overlap(a, (x0, y0, x1, y1)), \
                "art vs text: %s vs %s" % (a, lab)
    for (x0, y0, x1, y1, lab) in TEXT_BOXES:
        assert not box_overlap(MAP_BOX, (x0, y0, x1, y1)), \
            "map panel vs text: %s" % lab
    # banned stories must NOT appear in cards/heroes/ALSO (only DATE CHECK)
    story_text = " ".join(
        [h["title"] + " " + h["deck"] + " " + h["why"] for h in HEROES]
        + [" ".join(c) for c in CARDS] + ALSO)
    for banned in ("Shenzhou", "Cartagena", "Australia", "energy cap",
                   "Huawei", "COP31", "Cairo tanker", "AWACS"):
        assert banned not in story_text, "banned in stories: " + banned
    assert "third senior Hamas official" not in story_text
    assert "Bangchak" not in story_text
    assert story_text.count("Ras Tanura") == 1, "Ras Tanura count != 1"
    assert story_text.count("Philadelphia") == 1, "Philadelphia count != 1"
    assert "grandmaster of politics" in story_text
    assert "Kryvyi Rih" in story_text
    # every ALSO item tagged; 25 Nov items are [CL] + say 25 Nov
    for item in ALSO:
        if "25 Nov" in item:
            assert item.endswith(" [CL]"), "25 Nov ALSO not [CL]: " + item
    # DATE CHECK holds exactly the seven banned stories, nothing else banned
    dc_text = " ".join(DATE_CHECK)
    for req in ("COP31", "Shenzhou", "Cairo tanker", "Cartagena",
                "Australia", "energy cap", "Huawei"):
        assert req in dc_text, "date check missing: " + req
    assert "tariffs announced" not in dc_text
    assert "Ras Tanura" not in dc_text
    # Bank of Korea hike, Brazil-WTO and Australia gas-law traps
    assert "raises rate 0.25pp to 3.25%" in story_text
    assert "Brazil wins" not in story_text
    assert "gas law" not in story_text
    img.save(OUT, optimize=True)
    print("saved", OUT, img.size)
    print("stories: heroes 3 + cards 10 + also %d = %d"
          % (len(ALSO), 3 + 10 + len(ALSO)))
    print("text boxes %d, art boxes %d" % (len(TEXT_BOXES), len(ART_BOXES)))


if __name__ == "__main__":
    render()
