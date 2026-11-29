#!/usr/bin/env python3
"""Draw the front page of 'The World Today' for Sunday 29 November 2026.

Every letter, panel, pictogram and the world map is drawn programmatically
with Pillow. No photos, no external assets, no network, no randomness and no
timestamps, so running this twice writes byte-identical output.

Usage:  python3 generate_image.py [output-path]
Default output is entry.png next to this file.
"""

import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
RED = (163, 22, 33)
BLUE = (31, 78, 121)
GREY = (110, 108, 100)
LINE = (180, 172, 150)
LAND = (216, 208, 186)
LAND_LINE = (150, 142, 118)
SEA = (233, 238, 240)
PANEL_BG = (255, 252, 245)
HERO_BG = (255, 250, 238)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit in width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill=INK, leading=None, spacing=0):
    """Draw lines starting at (x, y); returns the y after the last line."""
    lh = leading if leading else int(fnt.size * 1.22)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh + spacing
    return y


def rule(draw, x0, y, x1, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- masthead
def draw_masthead(draw):
    # small globe mark left of the title
    cx, cy, r = 66, 62, 26
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=BLUE, width=3)
    draw.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r], outline=BLUE, width=2)
    draw.line([(cx - r, cy), (cx + r, cy)], fill=BLUE, width=2)
    draw.line([(cx - r + 6, cy - 15), (cx + r - 6, cy - 15)], fill=BLUE, width=2)
    draw.line([(cx - r + 6, cy + 15), (cx + r - 6, cy + 15)], fill=BLUE, width=2)

    title = "THE WORLD TODAY"
    f_title = SERIF_B(56)
    tw = draw.textlength(title, font=f_title)
    draw.text(((W - tw) / 2 + 14, 26), title, font=f_title, fill=INK)
    rule(draw, 24, 100, 1000, width=3)
    rule(draw, 24, 105, 1000, width=1)

    f_date = SANS_B(19)
    date = "SUNDAY  29  NOVEMBER  2026"
    dw = draw.textlength(date, font=f_date)
    draw.text(((W - dw) / 2, 112), date, font=f_date, fill=RED)

    f_tag = SANS(12)
    tag = "One day. One page. Every story first reported on 29 November 2026."
    tgw = draw.textlength(tag, font=f_tag)
    draw.text(((W - tgw) / 2, 138), tag, font=f_tag, fill=GREY)


# ---------------------------------------------------------------- pictograms
def icon_ballot(draw, x, y, s, ink=RED):
    # ballot box with a paper going in and a tick
    draw.rectangle([x, y + s * 0.42, x + s, y + s * 0.95], outline=ink, width=3)
    draw.line([(x + s * 0.08, y + s * 0.42), (x + s * 0.92, y + s * 0.42)],
              fill=ink, width=3)
    draw.line([(x + s * 0.38, y + s * 0.10), (x + s * 0.62, y + s * 0.42)],
              fill=ink, width=3)
    draw.line([(x + s * 0.62, y + s * 0.10), (x + s * 0.62, y + s * 0.42)],
              fill=ink, width=3)
    draw.line([(x + s * 0.22, y + s * 0.68), (x + s * 0.42, y + s * 0.86),
               (x + s * 0.78, y + s * 0.52)], fill=ink, width=3)


def icon_rotation(draw, x, y, s, ink=BLUE):
    # two rostrums with flags and a curved rotation arrow between them
    for bx in (x, x + s * 0.62):
        draw.line([(bx + s * 0.10, y + s * 0.05), (bx + s * 0.10, y + s * 0.55)],
                  fill=ink, width=3)
        draw.polygon([(bx + s * 0.10, y + s * 0.05), (bx + s * 0.38, y + s * 0.14),
                      (bx + s * 0.10, y + s * 0.23)], fill=ink)
        draw.rectangle([bx, y + s * 0.55, bx + s * 0.38, y + s * 0.95],
                       outline=ink, width=3)
    draw.arc([x + s * 0.28, y + s * 0.55, x + s * 0.85, y + s * 1.0],
             start=200, end=340, fill=RED, width=3)
    draw.polygon([(x + s * 0.82, y + s * 0.62), (x + s * 0.95, y + s * 0.72),
                  (x + s * 0.78, y + s * 0.78)], fill=RED)


def icon_tanker(draw, x, y, s, ink=INK):
    # tanker hull, containers, a flame and waves
    draw.polygon([(x, y + s * 0.55), (x + s * 0.95, y + s * 0.55),
                  (x + s * 0.82, y + s * 0.85), (x + s * 0.10, y + s * 0.85)],
                 outline=ink, width=3)
    draw.rectangle([x + s * 0.12, y + s * 0.30, x + s * 0.30, y + s * 0.55],
                   outline=ink, width=2)
    draw.rectangle([x + s * 0.34, y + s * 0.30, x + s * 0.52, y + s * 0.55],
                   outline=ink, width=2)
    draw.rectangle([x + s * 0.56, y + s * 0.30, x + s * 0.74, y + s * 0.55],
                   outline=ink, width=2)
    draw.polygon([(x + s * 0.80, y + s * 0.02), (x + s * 0.70, y + s * 0.30),
                  (x + s * 0.92, y + s * 0.30)], fill=RED)
    draw.arc([x, y + s * 0.86, x + s * 0.30, y + s * 1.05], start=180, end=360,
             fill=BLUE, width=3)
    draw.arc([x + s * 0.35, y + s * 0.86, x + s * 0.65, y + s * 1.05],
             start=180, end=360, fill=BLUE, width=3)
    draw.arc([x + s * 0.70, y + s * 0.86, x + s, y + s * 1.05], start=180,
             end=360, fill=BLUE, width=3)


def icon_missile(draw, x, y, s, ink=INK):
    draw.line([(x + s * 0.15, y + s * 0.85), (x + s * 0.75, y + s * 0.25)],
              fill=ink, width=4)
    draw.polygon([(x + s * 0.75, y + s * 0.25), (x + s * 0.95, y + s * 0.05),
                  (x + s * 0.95, y + s * 0.35)], fill=RED)
    draw.polygon([(x + s * 0.30, y + s * 0.70), (x + s * 0.15, y + s * 0.95),
                  (x + s * 0.50, y + s * 0.80)], fill=ink)
    draw.arc([x + s * 0.55, y + s * 0.55, x + s * 0.95, y + s * 0.95],
             start=300, end=60, fill=BLUE, width=3)


def icon_parliament(draw, x, y, s, ink=INK):
    draw.polygon([(x + s * 0.05, y + s * 0.35), (x + s * 0.50, y + s * 0.05),
                  (x + s * 0.95, y + s * 0.35)], outline=ink, width=3)
    for cx in (0.18, 0.38, 0.58, 0.78):
        draw.line([(x + s * cx, y + s * 0.42), (x + s * cx, y + s * 0.82)],
                  fill=ink, width=3)
    draw.line([(x + s * 0.05, y + s * 0.88), (x + s * 0.95, y + s * 0.88)],
              fill=ink, width=3)


def icon_plane(draw, x, y, s, ink=INK):
    draw.polygon([(x + s * 0.05, y + s * 0.55), (x + s * 0.90, y + s * 0.30),
                  (x + s * 0.98, y + s * 0.42), (x + s * 0.45, y + s * 0.62)],
                 fill=ink)
    draw.polygon([(x + s * 0.42, y + s * 0.48), (x + s * 0.55, y + s * 0.20),
                  (x + s * 0.68, y + s * 0.48)], fill=ink)
    draw.polygon([(x + s * 0.55, y + s * 0.60), (x + s * 0.70, y + s * 0.82),
                  (x + s * 0.78, y + s * 0.58)], fill=ink)


def icon_shield(draw, x, y, s, ink=INK):
    draw.polygon([(x + s * 0.10, y + s * 0.05), (x + s * 0.90, y + s * 0.05),
                  (x + s * 0.90, y + s * 0.50), (x + s * 0.50, y + s * 0.95),
                  (x + s * 0.10, y + s * 0.50)], outline=ink, width=3)
    draw.line([(x + s * 0.50, y + s * 0.25), (x + s * 0.50, y + s * 0.55)],
              fill=RED, width=4)
    draw.ellipse([x + s * 0.44, y + s * 0.66, x + s * 0.56, y + s * 0.78],
                 fill=RED)


def icon_chess(draw, x, y, s, ink=INK):
    n, cell = 4, s / 4
    for r in range(n):
        for c in range(n):
            if (r + c) % 2 == 0:
                draw.rectangle([x + c * cell, y + r * cell,
                                x + (c + 1) * cell, y + (r + 1) * cell],
                               fill=ink)
    draw.rectangle([x, y, x + s, y + s], outline=ink, width=2)
    draw.ellipse([x + s * 0.62, y + s * 0.02, x + s * 0.88, y + s * 0.28],
                 fill=RED, outline=(255, 255, 255), width=2)


def icon_tennis(draw, x, y, s, ink=INK):
    draw.ellipse([x, y, x + s, y + s], outline=ink, width=3)
    draw.arc([x - s * 0.25, y + s * 0.10, x + s * 0.45, y + s * 0.90],
             start=300, end=60, fill=ink, width=3)
    draw.arc([x + s * 0.55, y + s * 0.10, x + s * 1.25, y + s * 0.90],
             start=120, end=240, fill=ink, width=3)


def icon_car(draw, x, y, s, ink=INK):
    draw.rectangle([x + s * 0.05, y + s * 0.45, x + s * 0.95, y + s * 0.72],
                   outline=ink, width=3)
    draw.polygon([(x + s * 0.25, y + s * 0.45), (x + s * 0.38, y + s * 0.22),
                  (x + s * 0.65, y + s * 0.22), (x + s * 0.78, y + s * 0.45)],
                 outline=ink, width=3)
    draw.ellipse([x + s * 0.16, y + s * 0.66, x + s * 0.36, y + s * 0.86],
                 fill=ink)
    draw.ellipse([x + s * 0.64, y + s * 0.66, x + s * 0.84, y + s * 0.86],
                 fill=ink)
    draw.line([(x + s * 0.80, y + s * 0.30), (x + s * 0.95, y + s * 0.30)],
              fill=RED, width=3)


def icon_lock(draw, x, y, s, ink=INK):
    draw.arc([x + s * 0.25, y + s * 0.05, x + s * 0.75, y + s * 0.55],
             start=180, end=360, fill=ink, width=4)
    draw.rectangle([x + s * 0.12, y + s * 0.45, x + s * 0.88, y + s * 0.95],
                   outline=ink, width=3)
    draw.ellipse([x + s * 0.44, y + s * 0.58, x + s * 0.56, y + s * 0.70],
                 fill=RED)
    draw.line([(x + s * 0.50, y + s * 0.70), (x + s * 0.50, y + s * 0.82)],
              fill=RED, width=3)


def icon_document(draw, x, y, s, ink=INK):
    draw.rectangle([x + s * 0.15, y + s * 0.05, x + s * 0.85, y + s * 0.95],
                   outline=ink, width=3)
    for i, yy in enumerate((0.28, 0.45, 0.62)):
        draw.line([(x + s * 0.28, y + s * yy), (x + s * 0.72, y + s * yy)],
                  fill=ink, width=3)
    draw.line([(x + s * 0.30, y + s * 0.86), (x + s * 0.45, y + s * 0.72),
               (x + s * 0.72, y + s * 0.86)], fill=RED, width=3)


# ---------------------------------------------------------------- stories
# (number, kicker, headline, body, icon, key figure, lon, lat)
HEROES = [
    (1, "SPAIN  ·  ELECTION DAY",
     "Spain votes — and the far right stands at the door",
     "Spaniards vote in a snap election that could end eight years of Pedro "
     "Sánchez and put the far right in government for the first time since "
     "Franco. Polls put the PP on ~31.5%, the Socialists on ~29% and Vox on "
     "~18%; 176 of 350 seats are needed to govern.",
     icon_ballot, "38.7m voters · results from 21:00 CET", -3.7, 40.4),
    (2, "ISRAEL  ·  UNITY TALKS",
     "Netanyahu offers his rival the top job — first",
     "Netanyahu offers to let Gadi Eisenkot serve first as prime minister in "
     "a rotating unity government, after October's inconclusive election "
     "left neither man with a majority. The two meet for talks on Sunday; "
     "Eisenkot has until 6 December to form a government.",
     icon_rotation, "Likud 53 seats · Eisenkot bloc 48", 35.2, 31.8),
    (3, "HORMUZ  ·  GULF CRISIS",
     "Mines in the strait — tankers burn, oil jumps",
     "Iran's Revolutionary Guards say two tankers hit mines in the Strait of "
     "Hormuz and caught fire — a claim the US calls a fabrication and no one "
     "has independently verified. The US says it has disabled six "
     "blockade-runners; Brent crude is near $95 a barrel.",
     icon_tanker, "Brent $95.44 · OPEC+ meets today", 56.5, 26.5),
]

PANELS = [
    (4, "RIYADH", "Missile at Riyadh stopped",
     "Saudi defences intercept a Houthi cruise missile aimed at Riyadh "
     "overnight; the Houthis claim hits on the airport and energy sites — "
     "unconfirmed.", icon_missile, 46.7, 24.7),
    (5, "NEW DELHI", "India: 816 seats, frozen till 2051",
     "India shares its redrawn electoral map: Lok Sabha seats would rise "
     "543 → 816, up 50% in every state, with shares frozen until 2051 and a "
     "women's quota.", icon_parliament, 77.2, 28.6),
    (6, "KYIV", "Ukraine's long-range war grows",
     "Ukraine's deep strikes inside Russia are growing in scale and scope, "
     "the NYT reports — a widening campaign far beyond the front line.",
     icon_plane, 30.5, 50.5),
    (7, "PARIS", "France: vigilantes fuel unrest",
     "French officials say far-right vigilantes have inflamed the "
     "country's unrest, the NYT reports.", icon_shield, 2.35, 48.85),
    (8, "GENEVA", "Chess: four draws, still 2–2",
     "Gukesh and Sindarov draw game 4 of the world chess championship — "
     "2–2 after four games. Game 5 is today.", icon_chess, 6.14, 46.2),
    (9, "BOLOGNA", "Davis Cup final: Spain v Italy",
     "Spain face Italy in today's Davis Cup final after Alcaraz sealed a "
     "2–0 semi-final win over Britain.", icon_tennis, 11.34, 44.5),
    (10, "LUSAIL", "Russell on pole in Qatar",
     "Russell takes Qatar GP pole (1:21.695), 0.128s ahead of champion "
     "Antonelli. The race is today, 16:00 GMT.", icon_car, 51.5, 25.4),
    (11, "LONDON", "The AI code-breaking scare",
     "AI labs may hold unreleased maths that could threaten encryption, a "
     "leading scientist warns — but no break has been shown and the labs "
     "say nothing.", icon_lock, -0.1, 51.5),
    (12, "BRASÍLIA", "Duped into Putin's war",
     "Brazilians lured by high salaries were duped into fighting for "
     "Russia, the NYT reports.", icon_document, -47.9, -15.8),
]

TIMELINE = [
    ("09:00 CET", "Spain polls open"),
    ("13:00 GMT", "OPEC+ meets"),
    ("15:00 CET", "Chess game 5"),
    ("16:00 GMT", "Qatar GP race"),
    ("Evening", "Davis Cup final"),
    ("20:00 CET", "Spain polls close"),
    ("21:00 CET", "First results"),
]


def draw_hero(draw, x, y, w, h, story):
    num, kicker, headline, body, icon, key, _, _ = story
    draw.rectangle([x, y, x + w, y + h], fill=HERO_BG, outline=INK, width=2)
    draw.rectangle([x, y, x + w, y + 26], fill=RED)
    f_kick = SANS_B(11)
    draw.text((x + 10, y + 6), f"{num}  ·  {kicker}", font=f_kick,
              fill=(255, 255, 255))
    f_date = SANS_B(11)
    date_txt = "29 NOV 2026"
    dtw = draw.textlength(date_txt, font=f_date)
    draw.text((x + w - 10 - dtw, y + 6), date_txt, font=f_date,
              fill=(255, 255, 255))
    ty = y + 36
    f_head = SERIF_B(19)
    ty = text_block(draw, x + 12, ty, wrap(draw, headline, f_head, w - 24),
                    f_head, leading=23)
    ty += 4
    f_body = SANS(12)
    ty = text_block(draw, x + 12, ty, wrap(draw, body, f_body, w - 24),
                    f_body, leading=16)
    # pictogram band at the bottom
    band_y = y + h - 54
    rule(draw, x + 12, band_y - 6, x + w - 12, width=1, fill=LINE)
    icon(draw, x + 14, band_y + 2, 46)
    f_key = SANS_B(11)
    key_lines = wrap(draw, key, f_key, w - 76)
    text_block(draw, x + 70, band_y + 8, key_lines, f_key, fill=BLUE,
               leading=14)


def draw_panel(draw, x, y, w, h, story):
    num, kicker, headline, body, icon, _, _ = story
    draw.rectangle([x, y, x + w, y + h], fill=PANEL_BG, outline=INK, width=1)
    f_kick = SANS_B(11)
    draw.text((x + 10, y + 6), f"{num} · {kicker}", font=f_kick, fill=RED)
    draw.text((x + w - 62, y + 6), "29 NOV", font=SANS_B(10), fill=GREY)
    icon(draw, x + w - 34, y + 22, 26)
    ty = y + 24
    f_head = SANS_B(14)
    ty = text_block(draw, x + 10, ty,
                    wrap(draw, headline, f_head, w - 52), f_head, leading=17)
    f_body = SANS(11)
    text_block(draw, x + 10, ty + 2,
               wrap(draw, body, f_body, w - 20), f_body, leading=14)


# ---------------------------------------------------------------- world map
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 80),
     (-80, 73), (-65, 60), (-55, 52), (-60, 47), (-70, 44), (-75, 35),
     (-80, 26), (-84, 30), (-90, 21), (-97, 16), (-105, 20), (-115, 28),
     (-125, 40), (-125, 49), (-140, 60), (-155, 58), (-165, 60)],
    # South America
    [(-80, 10), (-72, 12), (-62, 10), (-52, 5), (-50, 0), (-44, -3),
     (-35, -8), (-40, -20), (-48, -28), (-57, -38), (-65, -41), (-70, -52),
     (-73, -44), (-72, -30), (-70, -18), (-77, -12), (-80, -5), (-81, 2)],
    # Africa
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28),
     (43, 12), (51, 11), (48, 0), (40, -10), (35, -18), (32, -26),
     (26, -34), (19, -35), (15, -27), (12, -18), (9, 4), (-8, 5),
     (-13, 8)],
    # Europe
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (3, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (32, 68), (40, 68),
     (44, 68), (48, 66), (40, 60), (38, 55), (35, 50), (30, 46), (28, 44),
     (23, 40), (22, 37), (19, 40), (15, 38), (12, 44), (8, 44), (3, 42),
     (0, 38), (-2, 37), (-6, 36), (-9, 37)],
    # Asia
    [(30, 36), (42, 41), (48, 40), (52, 37), (58, 38), (62, 40), (68, 42),
     (75, 45), (80, 50), (90, 55), (100, 60), (110, 65), (120, 68),
     (130, 70), (140, 72), (160, 70), (170, 67), (178, 65), (170, 60),
     (160, 58), (150, 60), (140, 55), (135, 45), (130, 40), (127, 35),
     (122, 32), (118, 25), (110, 20), (105, 10), (100, 8), (95, 15),
     (90, 22), (85, 20), (80, 15), (76, 10), (72, 20), (66, 25), (60, 25),
     (56, 26), (52, 28), (48, 30), (44, 30), (40, 36), (36, 36), (33, 36)],
    # Australia
    [(114, -22), (114, -30), (115, -35), (120, -34), (129, -32), (132, -32),
     (137, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
     (150, -23), (146, -19), (142, -15), (142, -11), (136, -12), (132, -12),
     (126, -14), (122, -17), (118, -20)],
    # Britain
    [(-5, 50), (-3, 53), (-5, 56), (-2, 58), (0, 53), (1, 51), (-3, 50)],
    # Japan
    [(130, 31), (132, 33), (135, 34), (138, 35), (140, 38), (141, 41),
     (143, 43), (145, 44), (142, 42), (140, 39), (137, 36), (133, 34),
     (130, 32)],
]


def draw_map(draw, x, y, w, h, stories):
    draw.rectangle([x, y, x + w, y + h], fill=SEA, outline=INK, width=1)
    f_title = SANS_B(12)
    draw.text((x + 10, y + 5), "WHERE THE DAY HAPPENED — 12 STORIES, ONE MAP",
              font=f_title, fill=INK)
    mx0, my0, mx1, my1 = x + 8, y + 24, x + w - 8, y + h - 6
    lat_top, lat_bot = 80.0, -60.0

    def proj(lon, lat):
        px = mx0 + (lon + 180.0) / 360.0 * (mx1 - mx0)
        py = my0 + (lat_top - lat) / (lat_top - lat_bot) * (my1 - my0)
        return (px, py)

    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        draw.polygon(pts, fill=LAND, outline=LAND_LINE)
    for story in stories:
        num = story[0]
        lon, lat = story[-2], story[-1]
        px, py = proj(lon, lat)
        # nudge clustered markers apart so no two overlap; a thin leader
        # line joins a nudged marker back to its true position
        placed = getattr(draw_map, "_placed", None)
        if placed is None:
            placed = draw_map._placed = []
        cx, cy = px, py
        for dy in (0, -16, 16, -30, 30):
            cand = (px, py + dy)
            if all((cand[0] - qx) ** 2 + (cand[1] - qy) ** 2 >= 20 ** 2
                   for qx, qy in placed):
                cx, cy = cand
                break
        placed.append((cx, cy))
        if (cx, cy) != (px, py):
            draw.line([(px, py), (cx, cy)], fill=RED, width=1)
        r = 9
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED,
                     outline=(255, 255, 255), width=2)
        f_num = SANS_B(9)
        label = str(num)
        tw = draw.textlength(label, font=f_num)
        draw.text((cx - tw / 2, cy - 6), label, font=f_num,
                  fill=(255, 255, 255))


# ---------------------------------------------------------------- page
def draw_page():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)

    # hero row
    hx, hy, hw, hh = 24, 164, 320, 238
    for i, story in enumerate(HEROES):
        draw_hero(draw, hx + i * (hw + 8), hy, hw, hh, story)

    # panels grid: 3 x 3
    px, py, pw, ph = 24, 410, 320, 102
    for i, story in enumerate(PANELS):
        r, c = divmod(i, 3)
        draw_panel(draw, px + c * (pw + 8), py + r * (ph + 8), pw, ph, story)

    # world map
    draw_map(draw, 24, 740, 976, 132, HEROES + PANELS)

    # markets strip
    my = 880
    rule(draw, 24, my, 1000, width=1, fill=LINE)
    f_m = SANS_B(12)
    draw.text((24, my + 6),
              "MARKETS — Brent $95.44, first weekly gain in November (+~3%); "
              "WTI $83.08; OPEC+ meets today to set Q1 2027 targets.",
              font=f_m, fill=INK)

    # timeline
    ty = 906
    rule(draw, 24, ty, 1000, width=1, fill=LINE)
    draw.text((24, ty + 5), "THE DAY, HOUR BY HOUR", font=SANS_B(12), fill=INK)
    tl_y = 940
    draw.line([(60, tl_y), (984, tl_y)], fill=BLUE, width=2)
    n = len(TIMELINE)
    for i, (when, what) in enumerate(TIMELINE):
        cx = 90 + i * (860 // (n - 1))
        draw.ellipse([cx - 5, tl_y - 5, cx + 5, tl_y + 5], fill=RED,
                     outline=(255, 255, 255), width=1)
        f_t = SANS_B(10)
        f_w = SANS(10)
        tw = draw.textlength(when, font=f_t)
        draw.text((cx - tw / 2, tl_y - 17), when, font=f_t, fill=BLUE)
        ww = draw.textlength(what, font=f_w)
        draw.text((cx - ww / 2, tl_y + 8), what, font=f_w, fill=INK)

    # footer date check
    fy = 972
    rule(draw, 24, fy, 1000, width=2)
    f_f = SANS(11)
    foot = ("DATE CHECK — Every story on this page was first reported on "
            "Sunday 29 November 2026, in at least one time zone. Figures are "
            "as reported; claims are labelled as claims. Sources: SOURCES.md")
    text_block(draw, 24, fy + 6, wrap(draw, foot, f_f, 976), f_f, leading=14)
    return img


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img = draw_page()
    img.save(out, format="PNG")
    print(f"wrote {out} {img.size[0]}x{img.size[1]}")


if __name__ == "__main__":
    main()
