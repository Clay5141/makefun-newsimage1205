"""Draw the 5 December 2026 world-news front page (1024x1024 PNG).

All seven stories were verified against news reports dated 5 December 2026:
Fort Hood execution set for today; Doha Forum opens; Trump renames a
California forest for John Wayne; Abu Dhabi GP qualifying; England Women
v Ukraine at Wembley; Lyon Festival of Lights opens; CONCACAF W final.
Run: python3 draw.py  ->  writes entry.png next to this file.
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")

W, H = 1024, 1024
PAPER = (246, 241, 231)
NAVY = (22, 35, 63)
GOLD = (217, 164, 65)
RED = (179, 39, 30)
INK = (26, 26, 26)
MUTED = (74, 74, 68)
CARD = (255, 255, 255)
BORDER = (216, 210, 196)
WHITE = (255, 255, 255)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def centered(draw, cx, y, text, fnt, fill):
    draw.text((cx - draw.textlength(text, font=fnt) / 2, y), text,
              font=fnt, fill=fill)


def draw_scales(d, cx, cy, r, color):
    """Simple scales-of-justice pictogram."""
    d.line([(cx, cy - r), (cx, cy + r)], fill=color, width=5)
    d.line([(cx - r, cy - r + 12), (cx + r, cy - r + 12)], fill=color, width=5)
    d.ellipse([cx - 6, cy - r - 6, cx + 6, cy - r + 6], fill=color)
    for sx in (cx - r, cx + r):
        d.line([(sx, cy - r + 12), (sx - 16, cy + r - 10)], fill=color, width=4)
        d.line([(sx, cy - r + 12), (sx + 16, cy + r - 10)], fill=color, width=4)
        d.line([(sx - 16, cy + r - 10), (sx + 16, cy + r - 10)], fill=color, width=4)
    d.line([(cx - 22, cy + r), (cx + 22, cy + r)], fill=color, width=5)


def draw_globe(d, cx, cy, r, color):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=5)
    d.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r], outline=color, width=4)
    d.line([(cx - r, cy), (cx + r, cy)], fill=color, width=4)
    d.arc([cx - r, cy - r // 2, cx + r, cy + r // 2], 0, 360, fill=color, width=4)


def draw_mountain(d, cx, cy, r, color):
    d.polygon([(cx - r, cy + r - 6), (cx - r // 3, cy - r + 4),
               (cx + r // 4, cy + r // 4), (cx + r // 2, cy - r // 3),
               (cx + r, cy + r - 6)], fill=color)
    d.polygon([(cx - 8, cy - r - 10), (cx + 8, cy - r - 10),
               (cx + 2, cy - r + 8), (cx - 2, cy - r + 8)], fill=GOLD)


def draw_flag(d, cx, cy, r, color):
    """Checkered racing flag."""
    d.line([(cx - r + 6, cy - r - 4), (cx - r + 6, cy + r)], fill=color, width=5)
    x0, y0 = cx - r + 10, cy - r
    cw, chh = (r * 2 - 14) // 4, (r - 6) // 2
    for i in range(4):
        for j in range(2):
            if (i + j) % 2 == 0:
                d.rectangle([x0 + i * cw, y0 + j * chh,
                             x0 + (i + 1) * cw, y0 + (j + 1) * chh], fill=INK)
    d.rectangle([x0, y0, x0 + 4 * cw, y0 + 2 * chh], outline=INK, width=3)


def draw_ball(d, cx, cy, r, color):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=5)
    d.polygon([(cx, cy - 12), (cx + 12, cy - 4), (cx + 7, cy + 11),
               (cx - 7, cy + 11), (cx - 12, cy - 4)], fill=color)
    for ang in (200, 340, 60):
        import math
        x = cx + int(0.85 * r * math.cos(math.radians(ang)))
        y = cy + int(0.85 * r * math.sin(math.radians(ang)))
        d.line([(cx, cy), (x, y)], fill=color, width=3)


def draw_bulb(d, cx, cy, r, color):
    d.ellipse([cx - r + 6, cy - r, cx + r - 6, cy + r - 14], outline=color, width=5)
    d.rectangle([cx - 10, cy + r - 16, cx + 10, cy + r - 4], fill=color)
    d.rectangle([cx - 7, cy + r - 2, cx + 7, cy + r + 8], fill=color)
    for dx, dy in ((-r - 2, -r + 8), (r + 2, -r + 8), (-r - 2, 6), (r + 2, 6),
                   (0, -r - 8)):
        d.line([(cx + dx * 0.7, cy + dy * 0.7), (cx + dx, cy + dy)],
               fill=GOLD, width=4)


def draw_medal(d, cx, cy, r, color):
    """Winner's medal on a ribbon."""
    d.polygon([(cx - 16, cy - r), (cx - 4, cy - r), (cx - 10, cy - r + 22),
               (cx - 22, cy - r + 22)], fill=RED)
    d.polygon([(cx + 4, cy - r), (cx + 16, cy - r), (cx + 22, cy - r + 22),
               (cx + 10, cy - r + 22)], fill=RED)
    d.ellipse([cx - r + 8, cy - r + 16, cx + r - 8, cy + r], outline=color, width=5)
    d.ellipse([cx - r + 8, cy - r + 16, cx + r - 8, cy + r], fill=GOLD)
    d.text((cx - 9, cy - 2), "1", font=font(SANS_B, 30), fill=INK)


ICONS = {
    "scales": draw_scales,
    "globe": draw_globe,
    "mountain": draw_mountain,
    "flag": draw_flag,
    "ball": draw_ball,
    "bulb": draw_bulb,
    "medal": draw_medal,
}

# (kicker, headline, sub, icon, accent)
CARDS = [
    ("DIPLOMACY", "DOHA FORUM OPENS",
     "6,750 delegates from 126 nations meet in Qatar",
     "globe", (14, 124, 123)),
    ("UNITED STATES", "FOREST RENAMED FOR JOHN WAYNE",
     "Trump renames a California forest and peak",
     "mountain", (198, 93, 33)),
    ("SPORT", "ABU DHABI DECIDER",
     "Qualifying today in the season finale at Yas Marina",
     "flag", (31, 95, 168)),
    ("SPORT", "LIONESSES AT WEMBLEY",
     "England host Ukraine, 4-0 up; Bronze wins 150th cap",
     "ball", (46, 125, 50)),
    ("CULTURE", "LYON LIGHTS UP",
     "Festival of Lights opens: 27 works, four nights",
     "bulb", (106, 63, 160)),
    ("SPORT", "JAMAICA v CANADA FINAL",
     "USA face Mexico for third place today",
     "medal", (163, 29, 45)),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.rectangle([0, 148, W, 154], fill=GOLD)
    centered(d, W // 2, 18, "THE WORLD TODAY", font(SERIF_B, 62), WHITE)
    centered(d, W // 2, 96, "SATURDAY  5  DECEMBER  2026",
             font(SANS_B, 30), GOLD)

    # ---- Lead story ----
    d.rounded_rectangle([24, 168, 1000, 396], radius=10, fill=CARD,
                        outline=BORDER, width=2)
    d.rectangle([24, 168, 36, 396], fill=RED)
    d.text((58, 188), "LEAD  •  UNITED STATES", font=font(SANS_B, 20), fill=RED)
    d.text((58, 218), "FIRING SQUAD", font=font(SERIF_B, 52), fill=INK)
    d.text((58, 276), "AT FORT HOOD TODAY", font=font(SERIF_B, 52), fill=INK)
    d.text((58, 344), "First US military execution since 1961, set for 1 p.m.",
           font=font(SANS, 22), fill=MUTED)
    d.text((58, 370), "The Supreme Court cleared the way on Friday.",
           font=font(SANS, 22), fill=MUTED)
    d.ellipse([838, 196, 962, 320], outline=NAVY, width=4)
    draw_scales(d, 900, 258, 44, NAVY)

    # ---- Card grid: 3 x 2 ----
    cw, ch, gap = 314, 258, 16
    x0, y0 = 24, 412
    f_kick = font(SANS_B, 17)
    f_head = font(SANS_B, 25)
    f_sub = font(SANS, 18)
    for i, (kick, head, sub, icon, accent) in enumerate(CARDS):
        col, row = i % 3, i // 3
        x = x0 + col * (cw + gap)
        y = y0 + row * (ch + gap)
        d.rounded_rectangle([x, y, x + cw, y + ch], radius=10, fill=CARD,
                            outline=BORDER, width=2)
        d.rectangle([x + 10, y, x + cw - 10, y + 8], fill=accent)
        cy = y + 58
        d.ellipse([x + cw // 2 - 34, cy - 34, x + cw // 2 + 34, cy + 34],
                  outline=accent, width=3)
        ICONS[icon](d, x + cw // 2, cy, 24, accent)
        centered(d, x + cw // 2, y + 100, kick, f_kick, accent)
        lines = wrap(d, head, f_head, cw - 32)
        ly = y + 126
        for ln in lines[:2]:
            centered(d, x + cw // 2, ly, ln, f_head, INK)
            ly += 29
        slines = wrap(d, sub, f_sub, cw - 32)
        ly = y + 126 + 29 * len(lines[:2]) + 6
        for ln in slines[:2]:
            centered(d, x + cw // 2, ly, ln, f_sub, MUTED)
            ly += 22

    # ---- Footer ----
    d.rectangle([0, 948, W, H], fill=NAVY)
    centered(d, W // 2, 966, "ALL EVENTS OF SATURDAY 5 DECEMBER 2026",
             font(SANS_B, 22), GOLD)
    centered(d, W // 2, 996, "Sources: Reuters  •  AP  •  Formula 1  •  England Football  •  City of Lyon",
             font(SANS, 17), WHITE)

    out = os.path.join(HERE, "entry.png")
    img.save(out, optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
