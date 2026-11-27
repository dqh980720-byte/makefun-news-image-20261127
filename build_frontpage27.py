#!/usr/bin/env python3
"""Paint the front page for Friday 27 November 2026.

One 1024x1024 broadsheet for the make.fun news-image-20261127
bounty. Six stories, all first reported on 27 November 2026:
a tanker mined in the Strait of Hormuz; the Thanksgiving storm
on the US East Coast; Russian drones on Ukraine's grid; the
Guinea-Bissau junta delaying elections; hackers breaching the
US Air Force's Cloud One platform; and the Cairo tanker-fire
death toll reaching 31.

Fixed palette, fonts read from disk, no randomness and no
network, so the output is identical on every run.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 245, 238)
INK = (20, 20, 20)
RED = (176, 32, 26)
NAVY = (18, 44, 82)
SEA = (24, 68, 110)
GREY = (58, 58, 58)
PALE = (96, 96, 96)
FLAME = (238, 118, 22)
AMBER = (235, 188, 88)
CLOUD = (120, 130, 145)
FONTS = "/usr/share/fonts/truetype/noto"
FACES = {
    "serif_bold": os.path.join(FONTS, "NotoSerif-Bold.ttf"),
    "serif": os.path.join(FONTS, "NotoSerif-Regular.ttf"),
    "sans_bold": os.path.join(FONTS, "NotoSans-Bold.ttf"),
    "sans": os.path.join(FONTS, "NotoSans-Regular.ttf"),
}

_cache = {}


def face(name, size):
    if (name, size) not in _cache:
        _cache[(name, size)] = ImageFont.truetype(FACES[name], size)
    return _cache[(name, size)]


canvas = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(canvas)


def rule(y, x0=28, x1=996, thick=2, colour=INK):
    d.line([(x0, y), (x1, y)], fill=colour, width=thick)


def centre(cx, y, text, name, size, colour=INK):
    d.text((cx, y), text, font=face(name, size), fill=colour, anchor="ma")


def wrap(text, name, size, width):
    f = face(name, size)
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=f) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(x, y, text, name, size, width, colour, gap=None):
    step = gap if gap is not None else int(size * 1.18)
    for line in wrap(text, name, size, width):
        d.text((x, y), line, font=face(name, size), fill=colour)
        y += step
    return y


def kicker(x, y, text, size=18):
    d.text((x, y), text, font=face("sans_bold", size), fill=RED)


def headline(x, y, text, size, width, gap=None):
    return para(x, y, text, "sans_bold", size, width, INK, gap)


# ---- Masthead -------------------------------------------------------
centre(512, 22, "THE WORLD", "serif_bold", 92)
rule(136, thick=4)
centre(512, 144, "FRIDAY  27  NOVEMBER  2026  \u2022  WORLD NEWS IN ONE PAGE",
       "sans_bold", 22)
rule(180, thick=2)

# ---- Lead scene: tanker burning at sea ------------------------------
sx, sy, sw, sh = 28, 194, 612, 168
d.rectangle([sx, sy, sx + sw, sy + sh], fill=SEA)
d.rectangle([sx, sy + 118, sx + sw, sy + sh], fill=(16, 52, 88))
# sky glow and smoke
d.ellipse([sx + 430, sy + 8, sx + 500, sy + 78], fill=AMBER)
for i, r in enumerate((34, 26, 18)):
    d.ellipse([sx + 250 + i * 34, sy + 6 + i * 8,
               sx + 250 + i * 34 + r * 2, sy + 6 + i * 8 + r * 2],
              fill=(70, 70, 70))
# tanker hull and deck
d.rectangle([sx + 70, sy + 96, sx + 420, sy + 128], fill=(30, 30, 30))
d.rectangle([sx + 330, sy + 66, sx + 400, sy + 96], fill=(200, 200, 200))
d.rectangle([sx + 96, sy + 82, sx + 180, sy + 96], fill=(200, 200, 200))
# flames rising from the deck
d.polygon([(sx + 200, sy + 96), (sx + 224, sy + 34), (sx + 248, sy + 96)],
          fill=FLAME)
d.polygon([(sx + 240, sy + 96), (sx + 262, sy + 52), (sx + 284, sy + 96)],
          fill=AMBER)
d.polygon([(sx + 300, sy + 96), (sx + 318, sy + 60), (sx + 336, sy + 96)],
          fill=FLAME)
# waves
for wx in range(sx + 20, sx + sw - 20, 64):
    d.arc([wx, sy + 132, wx + 56, sy + 158], 0, 180, fill=PAPER, width=4)
# a second tanker turning away, small, at right
d.rectangle([sx + 470, sy + 104, sx + 580, sy + 124], fill=(90, 90, 90))
d.polygon([(sx + 540, sy + 104), (sx + 556, sy + 84), (sx + 572, sy + 104)],
          fill=PAPER)

# ---- Lead story -----------------------------------------------------
kicker(28, 376, "STRAIT OF HORMUZ  \u2022  ENERGY", 20)
y = headline(28, 404, "TANKER HIT BY MINE IN STRAIT OF HORMUZ", 40, 612, gap=44)
y = para(28, y + 10,
         "Iran's Revolutionary Guard says another tanker struck a naval "
         "mine and exploded on Friday; a second tanker turned back.",
         "sans", 21, 612, GREY, gap=25)
para(28, y + 4,
     "17 struck since 1 Nov, monitors say; Brent crude nears $97.",
     "sans", 21, 612, GREY, gap=25)
rule(610, thick=3)

# ---- Right column: Thanksgiving storm -------------------------------
# storm scene strip
bx, by, bw, bh = 660, 194, 336, 80
d.rectangle([bx, by, bx + bw, by + bh], fill=(52, 62, 78))
for cx, cy, r in ((700, 238, 28), (742, 226, 34), (800, 238, 30),
                  (858, 228, 32), (918, 240, 26)):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=CLOUD)
d.polygon([(790, 228), (774, 258), (790, 258), (778, 274), (810, 240),
           (794, 240), (808, 228)], fill=AMBER)
d.text((bx + 14, by + 6), "THANKSGIVING DAY",
       font=face("sans_bold", 18), fill=PAPER)
kicker(660, 282, "UNITED STATES  \u2022  STORM", 18)
y = headline(660, 306, "THANKSGIVING STORM HITS U.S. EAST COAST", 29, 336,
             gap=32)
para(660, y + 8,
     "1 million lose power; 1,200+ flights cancelled; Macy's parade "
     "postponed — a first in 100 years.",
     "sans", 19, 336, GREY, gap=23)

# ---- Right column: Ukraine ------------------------------------------
kicker(660, 458, "UKRAINE WAR", 18)
y = headline(660, 482, "155 DRONES HIT UKRAINE POWER GRID", 29, 336, gap=32)
para(660, y + 8,
     "Crimea blacked out; EU fails to agree a \u20ac45bn loan.",
     "sans", 19, 336, GREY, gap=23)

# ---- Bottom row: three stories --------------------------------------
def bottom(x, width, band, motif, section, head, deck):
    d.rectangle([x, 622, x + width, 722], fill=band)
    motif(x, 622, width)
    kicker(x, 738, section, 18)
    y = headline(x, 766, head, 28, width, gap=33)
    para(x, y + 8, deck, "sans", 19, width, GREY, gap=24)


def motif_ballot(x, y, width):
    d.text((x + 16, y + 34), "2028", font=face("sans_bold", 28), fill=PAPER)
    d.rectangle([x + 120, y + 22, x + 232, y + 82], fill=PAPER)
    d.rectangle([x + 120, y + 22, x + 232, y + 82], outline=INK, width=3)
    d.line([(x + 140, y + 52), (x + 164, y + 68), (x + 212, y + 32)],
           fill=RED, width=6)


def motif_cloud(x, y, width):
    d.ellipse([x + 90, y + 26, x + 150, y + 86], fill=PAPER)
    d.ellipse([x + 140, y + 14, x + 210, y + 84], fill=PAPER)
    d.ellipse([x + 190, y + 30, x + 240, y + 80], fill=(200, 205, 215))
    d.polygon([(x + 150, y + 62), (x + 138, y + 92), (x + 156, y + 92),
               (x + 142, y + 118), (x + 176, y + 78), (x + 158, y + 78),
               (x + 172, y + 62)], fill=AMBER)


def motif_fire(x, y, width):
    d.rectangle([x + 120, y + 58, x + 184, y + 86], fill=(40, 40, 40))
    d.polygon([(x + 128, y + 58), (x + 144, y + 18), (x + 160, y + 58)],
              fill=FLAME)
    d.polygon([(x + 158, y + 58), (x + 174, y + 28), (x + 190, y + 58)],
              fill=AMBER)
    d.text((x + 30, y + 30), "31", font=face("sans_bold", 44), fill=PAPER)


bottom(28, 304, NAVY, motif_ballot,
       "GUINEA-BISSAU",
       "JUNTA DELAYS VOTE BY TWO YEARS",
       "Elections pushed to 2028, a year after the coup, delaying the "
       "return to civilian rule.")
bottom(360, 304, (44, 66, 92), motif_cloud,
       "UNITED STATES  \u2022  CYBER",
       "HACKERS BREACH U.S. AIR FORCE CLOUD ONE",
       "Intruders break into the Air Force's flagship computing platform.")
bottom(692, 304, (96, 26, 22), motif_fire,
       "EGYPT",
       "CAIRO TANKER FIRE TOLL RISES TO 31",
       "Fuel-tanker blaze on a highway near Cairo, at Al-Warraq, kills 31.")

# ---- Footer ---------------------------------------------------------
rule(984, thick=2)
centre(512, 992,
       "Sources: Reuters  \u2022  AP  \u2022  Al Jazeera  \u2022  27 November 2026",
       "sans", 16, PALE)

canvas.save("frontpage.png")
print("saved frontpage.png", canvas.size)
