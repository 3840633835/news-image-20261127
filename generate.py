#!/usr/bin/env python3
"""Draw the front page for Friday 27 November 2026.

One 1024x1024 PNG: a newspaper front page that sums up the day's world
news. Three big stories with drawn scenes (the Gulf drone escalation,
Ukraine's deep strike, London's Tube strike), a briefs section in six
region groups, a stat strip, a numbered world map, and a DATE CHECK box
that names the big stories that are NOT 27 November news.

Run:  python3 generate.py   (writes entry.png next to this file)
Deterministic: same inputs, same bytes. Standard library + Pillow only.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")

W, H = 1024, 1024
PAPER = (246, 241, 226)
INK = (26, 26, 26)
RED = (176, 42, 32)
NAVY = (31, 56, 100)
GREY = (90, 86, 76)
LIGHT_LINE = (180, 172, 150)
PANEL = (255, 253, 245)


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)      # noqa: E731
SERIF = lambda s: font("DejaVuSerif.ttf", s)             # noqa: E731
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)         # noqa: E731
SANS = lambda s: font("DejaVuSans.ttf", s)                # noqa: E731


def wrap(draw, text, fnt, width):
    """Greedy word wrap to a pixel width; returns a list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, width, fill=INK, leading=None):
    """Draw wrapped text; returns the y just below the last line."""
    x, y = xy
    lh = leading or int(fnt.size * 1.28)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def rule(draw, x0, y, x1, width=1, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def kicker(draw, xy, text, fill=RED):
    draw.text(xy, text, font=SANS_B(12), fill=fill)


# ---------------------------------------------------------------- scenes
def scene_gulf(draw, x, y, w, h):
    """Aramco Jazan refinery: towers, flare, smoke plume, drone."""
    draw.rectangle([x, y, x + w, y + h], fill=(207, 227, 238))
    draw.ellipse([x + w - 78, y + 14, x + w - 26, y + 66], fill=(240, 200, 120))
    draw.rectangle([x, y + h - 34, x + w, y + h], fill=(120, 110, 88))
    for tx, th, tw in [(18, 96, 26), (52, 128, 30), (90, 84, 24), (122, 112, 28)]:
        draw.rectangle([x + tx, y + h - 34 - th, x + tx + tw, y + h - 34],
                       fill=(70, 74, 82))
        draw.rectangle([x + tx - 3, y + h - 34 - th - 10, x + tx + tw + 3,
                        y + h - 34 - th], fill=(52, 55, 62))
    # flare stack + flame (stack 110 tall, flame tip stays inside the scene)
    draw.rectangle([x + 168, y + h - 34 - 110, x + 178, y + h - 34],
                   fill=(70, 74, 82))
    draw.polygon([(x + 163, y + h - 34 - 110), (x + 183, y + h - 34 - 110),
                  (x + 173, y + h - 34 - 132)], fill=(240, 120, 30))
    for cx, cy, r in [(120, 46, 18), (150, 34, 22), (186, 44, 16),
                      (210, 60, 12), (96, 60, 12)]:
        draw.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r],
                     fill=(96, 96, 96))
    dx, dy = x + w - 130, y + 96
    draw.ellipse([dx - 22, dy - 8, dx - 6, dy + 2], outline=(40, 40, 40), width=2)
    draw.ellipse([dx + 6, dy - 8, dx + 22, dy + 2], outline=(40, 40, 40), width=2)
    draw.rectangle([dx - 10, dy - 3, dx + 10, dy + 7], fill=(40, 40, 40))
    draw.line([(dx, dy + 7), (dx, dy + 26)], fill=(176, 42, 32), width=2)
    draw.ellipse([dx - 5, dy + 24, dx + 5, dy + 34], fill=(176, 42, 32))


def scene_missile(draw, x, y, w, h):
    """Neptune missile over a burning airbase: rocket, flame, hangars.
    Drawn for a 164x112 scene; every coordinate stays inside it."""
    draw.rectangle([x, y, x + w, y + h], fill=(223, 232, 242))
    draw.ellipse([x + w - 42, y + 8, x + w - 10, y + 40], fill=(240, 200, 120))
    draw.polygon([(x, y + h), (x + w, y + h), (x + w - 30, y + h - 30),
                  (x + 30, y + h - 30)], fill=(110, 110, 110))
    for hx in (12, 96):
        draw.pieslice([x + hx, y + h - 58, x + hx + 56, y + h - 4], 180, 360,
                      fill=(90, 96, 106))
        draw.rectangle([x + hx, y + h - 32, x + hx + 56, y + h - 4],
                       fill=(90, 96, 106))
    for cx, cy, r in [(128, 40, 12), (142, 30, 14), (154, 42, 10)]:
        draw.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r],
                     fill=(120, 120, 120))
    draw.polygon([(x + 138, y + 78), (x + 150, y + 78), (x + 144, y + 58)],
                 fill=(240, 120, 30))
    mx, my = x + 52, y + 46
    draw.polygon([(mx, my - 26), (mx + 10, my - 8), (mx + 4, my + 26),
                  (mx - 4, my + 26), (mx - 10, my - 8)], fill=(176, 42, 32))
    draw.polygon([(mx - 4, my + 26), (mx + 4, my + 26), (mx + 12, my + 40),
                  (mx, my + 34), (mx - 12, my + 40)], fill=(240, 150, 40))
    draw.polygon([(mx - 10, my - 8), (mx - 22, my + 8), (mx - 8, my + 6)],
                 fill=(120, 30, 24))
    draw.polygon([(mx + 10, my - 8), (mx + 22, my + 8), (mx + 8, my + 6)],
                 fill=(120, 30, 24))


def scene_tube(draw, x, y, w, h):
    """London Underground: roundel, empty platform, train doors shut.
    Drawn for a 164x112 scene; every coordinate stays inside it."""
    draw.rectangle([x, y, x + w, y + h], fill=(243, 227, 216))
    for i in range(0, w, 26):
        draw.line([(x + i, y + 8), (x + i, y + h - 40)], fill=(214, 196, 172))
    cx, cy = x + 34, y + 40
    draw.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], outline=(200, 30, 30),
                 width=6)
    draw.rectangle([cx - 32, cy - 7, cx + 32, cy + 7], fill=(20, 60, 160))
    tw = draw.textlength("TUBE", font=SANS_B(11))
    draw.text((cx - tw / 2, cy - 17), "TUBE", font=SANS_B(11),
              fill=(255, 255, 255))
    draw.rectangle([x + 78, y + 20, x + w - 8, y + h - 40], fill=(200, 30, 30))
    draw.rectangle([x + 78, y + 20, x + w - 8, y + 32], fill=(240, 240, 240))
    for dx in (86, 120):
        draw.rectangle([x + dx, y + 38, x + dx + 26, y + 54],
                       fill=(180, 220, 240))
    draw.text((x + 84, y + 58), "NO SERVICE", font=SANS_B(10),
              fill=(255, 255, 255))
    draw.rectangle([x, y + h - 40, x + w, y + h - 30], fill=(240, 240, 240))
    draw.rectangle([x, y + h - 30, x + w, y + h], fill=(90, 86, 76))
    draw.text((x + 8, y + h - 26), "CIRCLE + PICCADILLY: SHUT",
              font=SANS_B(9), fill=(255, 255, 255))


def scene_stars(draw, x, y, w, h):
    """EU circle of stars on blue."""
    draw.rectangle([x, y, x + w, y + h], fill=(30, 60, 140))
    cx, cy, r = x + w / 2, y + 26, min(w, h) / 2 - 18
    for i in range(12):
        a = math.pi * 2 * i / 12 - math.pi / 2
        sx, sy = cx + r * math.cos(a), cy + r * math.sin(a)
        draw.ellipse([sx - 4, sy - 4, sx + 4, sy + 4], fill=(255, 210, 60))
    draw.text((x + 8, y + h - 20), "EU BUDGET ROW", font=SANS_B(11),
              fill=(255, 255, 255))


def scene_mine(draw, x, y, w, h):
    """Bogor gold-mine pit: shaft, ropes, helmet."""
    draw.rectangle([x, y, x + w, y + h], fill=(226, 214, 186))
    draw.polygon([(x + 8, y + 8), (x + w - 8, y + 8), (x + w - 30, y + h - 8),
                  (x + 30, y + h - 8)], fill=(120, 90, 60))
    draw.polygon([(x + 30, y + 30), (x + w - 30, y + 30), (x + w - 40, y + h - 8),
                  (x + 40, y + h - 8)], fill=(70, 52, 36))
    draw.line([(x + w / 2, y + 6), (x + w / 2, y + h - 30)], fill=(240, 240, 240),
              width=2)
    draw.ellipse([x + w / 2 - 14, y + h - 52, x + w / 2 + 14, y + h - 24],
                 fill=(240, 200, 40))
    draw.rectangle([x + w / 2 - 16, y + h - 30, x + w / 2 + 16, y + h - 24],
                   fill=(200, 160, 20))
    draw.text((x + 8, y + h - 18), "BOGOR PIT, 100 m DEEP", font=SANS_B(10),
              fill=(255, 255, 255))


def scene_virus(draw, x, y, w, h):
    """Ebola virion: spiked ball on dark red.
    Drawn for a 312x64 scene; spikes stay inside it."""
    draw.rectangle([x, y, x + w, y + h], fill=(120, 30, 30))
    cx, cy = x + w / 2, y + 30
    for i in range(10):
        a = math.pi * 2 * i / 10
        x1, y1 = cx + 18 * math.cos(a), cy + 18 * math.sin(a)
        x2, y2 = cx + 28 * math.cos(a), cy + 28 * math.sin(a)
        draw.line([(x1, y1), (x2, y2)], fill=(255, 220, 220), width=3)
        draw.ellipse([x2 - 4, y2 - 4, x2 + 4, y2 + 4], fill=(255, 220, 220))
    draw.ellipse([cx - 18, cy - 18, cx + 18, cy + 18], fill=(200, 60, 60))
    draw.text((x + 8, y + h - 18), "12,021 CASES", font=SANS_B(11),
              fill=(255, 255, 255))


def scene_flame(draw, x, y, w, h):
    """Cairo tanker fire: tanker truck, flame, smoke."""
    draw.rectangle([x, y, x + w, y + h], fill=(40, 40, 46))
    draw.rectangle([x, y + h - 26, x + w, y + h], fill=(90, 90, 90))
    draw.rounded_rectangle([x + 14, y + h - 62, x + w - 34, y + h - 30],
                           radius=12, fill=(200, 200, 200))
    draw.rectangle([x + w - 34, y + h - 58, x + w - 10, y + h - 30],
                   fill=(176, 42, 32))
    draw.ellipse([x + 30, y + h - 30, x + 46, y + h - 14], fill=(20, 20, 20))
    draw.ellipse([x + w - 34, y + h - 30, x + w - 18, y + h - 14],
                 fill=(20, 20, 20))
    draw.polygon([(x + 30, y + h - 62), (x + 70, y + h - 62), (x + 50, y + 12)],
                 fill=(240, 120, 30))
    draw.polygon([(x + 40, y + h - 62), (x + 60, y + h - 62), (x + 50, y + 34)],
                 fill=(255, 220, 80))
    for cx, cy, r in [(70, 22, 12), (88, 14, 14), (108, 24, 10)]:
        draw.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r],
                     fill=(150, 150, 150))
    draw.text((x + 8, y + h - 18), "RING ROAD, CAIRO", font=SANS_B(10),
              fill=(255, 255, 255))


# ---------------------------------------------------------------- world map
CONTINENTS = {
    "NA": [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 66),
           (-75, 62), (-60, 52), (-55, 47), (-70, 42), (-75, 35), (-80, 26),
           (-90, 21), (-97, 16), (-105, 20), (-115, 28), (-125, 40),
           (-125, 49), (-140, 60), (-155, 58), (-165, 60)],
    "SA": [(-80, 10), (-75, 11), (-62, 10), (-52, 5), (-50, 0), (-44, -3),
           (-35, -8), (-40, -20), (-48, -28), (-58, -35), (-65, -41),
           (-70, -50), (-73, -53), (-70, -45), (-73, -37), (-70, -20),
           (-77, -12), (-80, -5), (-81, 0)],
    "EU": [(-10, 36), (-9, 43), (-2, 48), (0, 50), (3, 53), (8, 57), (10, 59),
           (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (25, 65),
           (20, 70), (15, 70), (10, 64), (5, 60), (5, 58), (-2, 57),
           (-5, 50), (-10, 43)],
    "AF": [(-6, 35), (0, 36), (10, 37), (20, 32), (30, 31), (32, 31), (35, 28),
           (38, 22), (43, 12), (48, 11), (51, 10), (44, 0), (40, -10),
           (35, -18), (32, -26), (28, -33), (20, -35), (16, -28), (12, -18),
           (13, -10), (9, 4), (-8, 5), (-15, 11), (-17, 15), (-16, 20),
           (-15, 27), (-10, 31)],
    "AS": [(30, 62), (40, 68), (55, 68), (70, 72), (90, 75), (110, 76),
           (130, 72), (150, 70), (170, 66), (178, 65), (170, 60), (162, 56),
           (158, 52), (142, 50), (140, 45), (135, 43), (130, 38), (127, 35),
           (122, 32), (120, 28), (115, 22), (110, 20), (108, 12), (105, 8),
           (100, 8), (98, 12), (95, 16), (92, 20), (88, 22), (85, 20),
           (80, 15), (77, 8), (75, 12), (72, 20), (68, 23), (62, 25),
           (58, 26), (55, 27), (52, 28), (50, 29), (48, 30), (44, 30),
           (40, 32), (36, 36), (33, 36), (30, 36), (28, 38), (30, 42),
           (28, 45), (30, 48), (32, 52), (35, 55), (38, 58), (35, 60)],
    "OC": [(113, -22), (114, -30), (115, -35), (120, -34), (124, -33),
           (130, -32), (135, -35), (140, -38), (145, -38), (150, -37),
           (153, -32), (153, -27), (150, -23), (146, -19), (142, -15),
           (142, -11), (137, -12), (135, -15), (132, -12), (130, -13),
           (126, -14), (122, -17), (118, -20)],
}
# (number, label, lon, lat)
PINS = [
    (1, "Kuwait: drone strike kills 2", 47.5, 29.4),
    (2, "Jazan: refinery hit, 1 killed", 42.5, 16.9),
    (3, "Kyiv: Neptune hits airbase", 30.5, 50.4),
    (4, "London: Tube strike, day 2", -0.1, 51.5),
    (5, "Brussels: EU budget row", 4.4, 50.8),
    (6, "Cairo: tanker fire toll 31", 31.2, 30.0),
    (7, "Bogor: mine flood, 13 + 13", 106.8, -6.6),
    (8, "DR Congo: Ebola 12,021", 23.0, -2.9),
    (9, "Wellington: coalition short", 174.8, -41.3),
    (10, "Costa Rica bars UN envoy", -84.1, 9.9),
    (11, "Bangkok: oil plant blast", 100.5, 13.8),
    (12, "Hong Kong fire anniversary", 114.2, 22.3),
]


def draw_map(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(232, 238, 240))
    def px(lon, lat):
        mx = x + (lon + 170) / 360.0 * w
        my = y + (75 - lat) / 130.0 * h
        return (mx, my)
    for pts in CONTINENTS.values():
        draw.polygon([px(lon, lat) for lon, lat in pts],
                     fill=(198, 192, 172), outline=(138, 131, 113))
    for num, _label, lon, lat in PINS:
        cx, cy = px(lon, lat)
        draw.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED,
                     outline=(255, 255, 255), width=1)
        tw = draw.textlength(str(num), font=SANS_B(10))
        draw.text((cx - tw / 2, cy - 6), str(num), font=SANS_B(10),
                  fill=(255, 255, 255))


# ---------------------------------------------------------------- briefs
def brief_block(draw, x, y, w, head, items, scene=None, scene_h=0):
    """A region group: header, then bold-lead one-line briefs.
    Returns the y just below the block."""
    draw.text((x, y), head, font=SANS_B(13), fill=RED)
    rule(draw, x, y + 17, x + w, width=1, fill=LIGHT_LINE)
    y += 24
    if scene is not None:
        scene(draw, x, y, w, scene_h)
        y += scene_h + 6
    for lead, body in items:
        y = para(draw, (x, y), lead + " " + body, SANS(11.5), w, leading=13)
        y += 2
    return y


# ---------------------------------------------------------------- page
def build():
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)
    d.rectangle([7, 7, W - 8, H - 8], outline=INK, width=3)

    # ---- masthead (14-96)
    d.text((18, 16), "THE WORLD", font=SERIF_B(46), fill=INK)
    d.text((18, 66), "IN ONE PAGE  —  THE DAY'S NEWS, DRAWN",
           font=SANS_B(13), fill=GREY)
    d.text((W - 18 - d.textlength("FRIDAY", font=SERIF_B(30)), 14),
           "FRIDAY", font=SERIF_B(30), fill=RED)
    d.text((W - 18 - d.textlength("27 NOVEMBER 2026", font=SERIF_B(22)), 48),
           "27 NOVEMBER 2026", font=SERIF_B(22), fill=INK)
    d.text((W - 18 - d.textlength("make.fun daily news image",
                                  font=SANS(11)), 76),
           "make.fun daily news image", font=SANS(11), fill=GREY)
    rule(d, 18, 96, W - 18, width=3, fill=RED)

    # ---- lead: the Gulf (104-280)
    y0 = 104
    d.rectangle([16, y0, W - 16, y0 + 176], fill=PANEL, outline=INK, width=1)
    kicker(d, (26, y0 + 10), "LEAD  •  MIDDLE EAST  •  THE GULF, DAY TWO")
    d.text((26, y0 + 28), "DRONES OVER THE GULF", font=SERIF_B(30), fill=INK)
    para(d, (26, y0 + 66),
         "A Houthi projectile hit Aramco's Jazan refinery: one Nepali "
         "worker killed, several hurt, some operations halted. In Kuwait "
         "a drone strike on an air-defence station killed two Italian "
         "technicians.",
         SANS(14), 560, leading=18)
    para(d, (26, y0 + 126),
         "Kuwait and Italy blame Iran; Tehran denies it. The coalition "
         "hit 50 Houthi targets; the Houthis claim Jeddah port strikes. "
         "Brent past $91.",
         SANS(13), 560, leading=17)
    scene_gulf(d, W - 16 - 372, y0 + 8, 364, 168)

    # ---- row 2: Ukraine + London (288-436)
    y1 = 288
    d.rectangle([16, y1, 508, y1 + 148], fill=PANEL, outline=INK, width=1)
    kicker(d, (26, y1 + 8), "UKRAINE  •  REPORTED")
    d.text((26, y1 + 26), "NEPTUNE STRIKES DEEP", font=SERIF_B(20), fill=INK)
    para(d, (26, y1 + 54),
         "Ukrainian Neptune missiles hit a Russian Su-34 airbase deep "
         "inside Russia, Kyiv says. Zelensky warns Moscow is readying "
         "another mass attack on the power grid. The US approves a "
         "$622m deal to keep Ukraine's F-16s flying.",
         SANS(12.5), 300, leading=16)
    scene_missile(d, 336, y1 + 40, 164, 96)

    d.rectangle([516, y1, W - 16, y1 + 148], fill=PANEL, outline=INK, width=1)
    kicker(d, (526, y1 + 8), "BRITAIN  •  DAY TWO OF THE STRIKE")
    d.text((526, y1 + 26), "LONDON STOPS, THEN STARTS", font=SERIF_B(20),
           fill=INK)
    para(d, (526, y1 + 54),
         "RMT Tube drivers' 24-hour walkout runs to midday Friday: no "
         "Circle or Piccadilly service, trains resume from 7am, normal "
         "by 6pm. The row is over a voluntary four-day week; seven more "
         "strike days are planned to February.",
         SANS(12.5), 300, leading=16)
    scene_tube(d, 836, y1 + 40, 164, 96)

    # ---- mini-scenes row (444-508) + captions (512-538)
    sy2 = 444
    mini = [
        (scene_stars, "EU budget: Sweden walks out of talks; Hernandez "
         "de Cos picked as next ECB chief."),
        (scene_mine, "Bogor mine: toll confirmed 13 dead, 13 missing; "
         "the search goes on."),
        (scene_virus, "DR Congo: responders evacuate some areas as "
         "Ebola cases pass 12,000."),
        (scene_flame, "Cairo: tanker-fire toll confirmed at 31; the "
         "driver is held."),
    ]
    for i, (scene, cap) in enumerate(mini):
        mx = 16 + i * 248
        scene(d, mx, sy2, 236, 64)
        para(d, (mx, sy2 + 68), cap, SANS(10.5), 236, leading=13)

    # ---- briefs (544-798)
    y2 = 544
    d.text((18, y2), "THE DAY IN BRIEF", font=SERIF_B(18), fill=INK)
    d.text((W - 18 - d.textlength("Every item happened, or was first reported, "
                                  "on Friday 27 November 2026.",
                                  font=SANS(11)), y2 + 4),
           "Every item happened, or was first reported, on Friday "
           "27 November 2026.", font=SANS(11), fill=GREY)
    rule(d, 18, y2 + 24, W - 18, width=2, fill=INK)
    by = y2 + 34
    colw = 312
    x1, x2, x3 = 18, 356, 694

    brief_block(d, x1, by, colw, "MIDDLE EAST & AFRICA", [
        ("GAZA.", "Israel starts a settlement road south-east of "
         "Bethlehem."),
        ("GAZA.", "Israel threatens to displace a million Palestinians "
         "if Hamas disarms."),
        ("YEMEN.", "Army clashes 80 km from Sanaa; 13,000+ killed "
         "since August."),
        ("IRAQ.", "Eight French citizens jailed for life for joining "
         "Islamic State."),
        ("KENYA.", "A court halts a US-backed Ebola facility over a "
         "lack of consultation."),
        ("KENYA.", "A cult leader facing 200 years is convicted of "
         "terrorism charges."),
        ("NIGERIA.", "30+ killed in a reprisal attack in Wawa; $1bn "
         "ports rebuild starts."),
    ])
    brief_block(d, x2, by, colw, "EUROPE & ASIA-PACIFIC", [
        ("GEORGIA.", "Pro-EU protests, two years after membership "
         "talks were suspended."),
        ("LANDMINES.", "Russia's neighbours quit the global landmine "
         "ban treaty."),
        ("ISRAEL TRIAL.", "Judges urge dropping key charges in "
         "Netanyahu's trial."),
        ("HONG KONG.", "A year since the tower fire that killed 168; "
         "police warn of unrest."),
        ("THAILAND.", "Several hurt in a blast at a Bangkok oil "
         "facility."),
        ("JAPAN.", "No range at home for its 1,000 km missiles, so "
         "Japan will test them in India."),
        ("NEW ZEALAND.", "The coalition falls just short of a "
         "majority; it needs the Opportunity party."),
    ])
    y = brief_block(d, x3, by, colw, "AMERICAS & GLOBAL", [
        ("COSTA RICA.", "Denies entry to the UN's Albanese, citing an "
         "alert over alleged terror links."),
        ("MEXICO.", "Protests as the US refuses to extradite a former "
         "TV host."),
        ("BRAZIL.", "Bradesco chief Trabuco agrees to become finance "
         "minister."),
        ("SPAIN.", "Immigration may decide the election; the far right "
         "has not governed since Franco."),
        ("COLOMBIA.", "New aid for Villavicencio after a car bombing."),
        ("USA.", "900,000 lost power in Thursday's Thanksgiving storm; "
         "clean-up on Friday."),
        ("TRUMP.", "Trump and NATO chief Rutte tell Putin to halt "
         "'any' aggression in Europe."),
    ])
    assert y <= 798, f"briefs overflow: {y}"

    # ---- stat strip (806-852)
    sy = 806
    stats = [
        ("2", "Italians killed\nin Kuwait strike"),
        ("1", "worker killed\nat Jazan refinery"),
        ("31", "confirmed dead\nCairo tanker fire"),
        ("13 + 13", "dead & missing\nBogor mine flood"),
        ("12,021", "Ebola cases\nin DR Congo"),
        ("$91+", "Brent crude after\nthe Gulf attacks"),
    ]
    sw = (W - 32) / 6
    for i, (num, lab) in enumerate(stats):
        bx = 16 + i * sw
        d.rectangle([bx, sy, bx + sw - 6, sy + 46], fill=NAVY)
        d.text((bx + 8, sy + 3), num, font=SANS_B(19), fill=(255, 255, 255))
        for j, ln in enumerate(lab.split("\n")):
            d.text((bx + 8, sy + 25 + j * 11), ln, font=SANS(10),
                   fill=(220, 225, 235))

    # ---- map + legend (858-974)
    my = 858
    d.text((18, my), "WHERE IT HAPPENED", font=SANS_B(13), fill=RED)
    draw_map(d, 16, my + 20, 620, 96)
    d.text((656, my + 20), "MAP KEY", font=SANS_B(12), fill=INK)
    for i, (num, label, _lon, _lat) in enumerate(PINS):
        col = 0 if i < 6 else 1
        lx = 656 + col * 180
        yy = my + 38 + (i % 6) * 13
        d.text((lx, yy), f"{num}. {label}", font=SANS(10), fill=INK)

    # ---- date check (974-996)
    dy = 974
    d.rectangle([16, dy, W - 16, dy + 22], fill=(232, 226, 200), outline=GREY)
    d.text((24, dy + 5),
           "DATE CHECK — NOT 27 Nov news: Korea rate hike Thu 26 Nov  •  "
           "Kim nuclear tour Wed 25 Nov  •  Macy's parade postponed "
           "Thu 26 Nov  •  Cairo tanker fire Wed 25 Nov.",
           font=SANS_B(10), fill=INK)

    out = os.path.join(HERE, "entry.png")
    im.save(out, format="PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    build()
