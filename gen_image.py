#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news summary image (1024x1024 PNG).

Runs locally only (needs Pillow + DejaVu); the entry itself is the PNG this
script produces, which main.py copies into the grader output. Every story
below was checked against public reporting on 5 Dec 2026 (see README).
Deterministic: fixed layout, fixed text, no clock, no network, no random.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

PAPER = (247, 243, 232)
INK = (20, 20, 20)
NAVY = (18, 40, 75)
NAVY_LT = (31, 58, 95)
RED = (176, 30, 36)
GOLD = (201, 162, 39)
GOLD_LT = (232, 205, 110)
GREY = (90, 88, 80)
CARD = (255, 255, 255)
LINE = (200, 192, 172)
WHITE = (255, 255, 255)

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning lines that fit max_w pixels."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# ------------------------------------------------------------------- stories
# (tag, tag colour, icon key, headline, summary) — 1 lead + 8 cards.
LEAD = (
    "LEAD  •  UNITED STATES",
    "FIRING SQUAD AT FORT HOOD",
    "Supreme Court clears the way: first U.S. military execution in "
    "65 years. Nidal Hasan, who killed 13 in the 2009 attack, is set "
    "to die at 1 p.m. CT.",
)

STORIES = [
    ("MARKETS", (15, 118, 110), "coin",
     "BITCOIN BELOW $50,000",
     "Slide deepens on encryption-security fears; crypto fear hits a record low."),
    ("UKRAINE", (37, 99, 235), "burst",
     "KYIV UNDER FIRE",
     "Russian strikes kill 25 and damage the German embassy; Berlin summons envoy."),
    ("RUSSIA", (176, 30, 36), "flame",
     "BLAST AT SAROV",
     "Five dead in explosion at nuclear research centre; officials say no radiation risk."),
    ("INDONESIA", (21, 128, 61), "pin",
     "PAPUA UNREST: 62 DEAD",
     "Death toll rises after independence-anniversary violence, police say."),
    ("UNITED STATES", (31, 58, 95), "bars",
     "BOLTON JAILED",
     "Ex-Trump adviser sentenced to six months for mishandling classified files."),
    ("INDIA", (194, 65, 12), "chart",
     "RBI LIFTS RATE TO 6%",
     "Central bank raises repo rate 50 points to tame inflation."),
    ("INDIA", (194, 65, 12), "paw",
     "FOUR CHEETAH CUBS",
     "Born at Kuno National Park; India's cheetah total now stands at 66."),
    ("SPORT", (109, 40, 217), "knight",
     "CHESS: GAME 9 DRAWN",
     "Gukesh holds Sindarov to a draw; Uzbek leads the title match by two points."),
]

TICKER = ("ALSO TODAY:  LEBANON ATTACK WOUNDS 3  •  GAZA CAMPS FLOODED  •  "
          "KIM ENDS CHINA VISIT  •  WORLD SOIL DAY")


def draw_icon(d, kind, cx, cy, r, colour):
    """Small pictogram drawn from primitives, centred on (cx, cy)."""
    if kind == "coin":
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=colour)
        d.ellipse([cx - r + 7, cy - r + 7, cx + r - 7, cy + r - 7],
                  outline=WHITE, width=3)
        d.text((cx, cy), "$", font=font(FONTB, r + 6), fill=WHITE, anchor="mm")
    elif kind == "burst":
        pts = []
        import math
        for i in range(16):
            ang = math.pi * i / 8
            rr = r if i % 2 == 0 else r * 0.45
            pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
        d.polygon(pts, fill=colour)
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=WHITE)
    elif kind == "flame":
        d.polygon([(cx, cy - r), (cx + r * 0.7, cy), (cx + r * 0.45, cy + r * 0.8),
                   (cx - r * 0.45, cy + r * 0.8), (cx - r * 0.7, cy)],
                  fill=colour)
        d.ellipse([cx - r * 0.28, cy - r * 0.1, cx + r * 0.28, cy + r * 0.5],
                  fill=GOLD_LT)
    elif kind == "pin":
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=colour)
        d.ellipse([cx - r * 0.38, cy - r * 0.38, cx + r * 0.38, cy + r * 0.38],
                  fill=WHITE)
        d.polygon([(cx - r * 0.5, cy + r * 0.7), (cx + r * 0.5, cy + r * 0.7),
                   (cx, cy + r * 1.35)], fill=colour)
    elif kind == "bars":
        d.rectangle([cx - r, cy - r, cx + r, cy + r], fill=colour)
        for dx in (-r * 0.5, 0, r * 0.5):
            d.rectangle([cx + dx - 3, cy - r + 6, cx + dx + 3, cy + r - 6],
                        fill=WHITE)
    elif kind == "chart":
        d.rectangle([cx - r, cy - r, cx + r, cy + r], fill=colour)
        d.line([(cx - r + 8, cy + r * 0.45), (cx - r * 0.25, cy),
                (cx + r * 0.15, cy + r * 0.2), (cx + r - 8, cy - r * 0.55)],
               fill=WHITE, width=5)
        d.polygon([(cx + r - 8, cy - r * 0.55), (cx + r - 20, cy - r * 0.55),
                   (cx + r - 8, cy - r * 0.2)], fill=WHITE)
    elif kind == "paw":
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=colour)
        d.ellipse([cx - 9, cy + 2, cx + 9, cy + 18], fill=WHITE)
        for dx, dy in ((-16, -12), (-5, -18), (7, -18), (17, -11)):
            d.ellipse([cx + dx - 5, cy + dy - 5, cx + dx + 5, cy + dy + 5],
                      fill=WHITE)
    elif kind == "knight":
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=colour)
        d.text((cx, cy + 1), "\u265e", font=font(FONTB, r + 14), fill=WHITE,
               anchor="mm")


def target_graphic(d, cx, cy, r):
    """Concentric target for the lead panel (Fort Hood firing squad)."""
    for i, col in enumerate((RED, WHITE, NAVY, WHITE, RED)):
        rr = r - i * r // 5
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=col)
    d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=RED)
    d.line([cx - r - 14, cy, cx - r + 8, cy], fill=INK, width=4)
    d.line([cx + r - 8, cy, cx + r + 14, cy], fill=INK, width=4)
    d.line([cx, cy - r - 14, cx, cy - r + 8], fill=INK, width=4)
    d.line([cx, cy + r - 8, cx, cy + r + 14], fill=INK, width=4)


# ------------------------------------------------------------------- layout
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Outer frame.
    d.rectangle([0, 0, W - 1, H - 1], outline=NAVY, width=10)

    # Masthead.
    d.rectangle([10, 10, W - 10, 148], fill=NAVY)
    d.text((W // 2, 52), "THE WORLD IN ONE DAY",
           font=font(FONTB, 62), fill=WHITE, anchor="mm")
    d.text((W // 2, 108), "SATURDAY  •  5 DECEMBER 2026",
           font=font(FONTB, 28), fill=GOLD_LT, anchor="mm")
    d.text((W // 2, 136), "9 STORIES  •  12 HEADLINES  •  6 REGIONS",
           font=font(FONT, 17), fill=(200, 210, 225), anchor="mm")

    # Lead story panel.
    ly0, ly1 = 158, 416
    d.rectangle([16, ly0, W - 16, ly1], fill=CARD, outline=LINE, width=2)
    d.rectangle([16, ly0, 30, ly1], fill=RED)
    d.rectangle([44, ly0 + 16, 44 + 268, ly0 + 46], fill=RED)
    d.text((44 + 134, ly0 + 31), LEAD[0], font=font(FONTB, 17),
           fill=WHITE, anchor="mm")
    hx = 48
    for i, line in enumerate(wrap(d, LEAD[1], font(FONTB, 52), 620)):
        d.text((hx, ly0 + 62 + i * 58), line, font=font(FONTB, 52), fill=INK)
    sy = ly0 + 62 + 2 * 58 + 8
    for i, line in enumerate(wrap(d, LEAD[2], font(FONT, 21), 620)):
        d.text((hx, sy + i * 27), line, font=font(FONT, 21), fill=(45, 45, 45))
    target_graphic(d, 872, (ly0 + ly1) // 2 + 6, 82)
    d.text((872, ly1 - 24), "1 P.M. CT  •  FORT HOOD, TEXAS",
           font=font(FONTB, 15), fill=GREY, anchor="mm")

    # Gold rule under the lead.
    d.rectangle([16, ly1 + 10, W - 16, ly1 + 14], fill=GOLD)

    # Story grid: 2 columns x 4 rows.
    gx, gy = 16, 440
    cw, chh, gap = 484, 112, 12
    for i, (tag, colour, icon, head, summ) in enumerate(STORIES):
        x = gx + (i % 2) * (cw + gap)
        y = gy + (i // 2) * (chh + gap)
        d.rectangle([x, y, x + cw, y + chh], fill=CARD, outline=LINE, width=2)
        d.rectangle([x, y, x + 6, y + chh], fill=colour)
        draw_icon(d, icon, x + 46, y + 40, 26, colour)
        tx = x + 84
        d.text((tx, y + 14), tag, font=font(FONTB, 14), fill=colour)
        hl = wrap(d, head, font(FONTB, 23), cw - 100)
        for j, line in enumerate(hl[:1]):
            d.text((tx, y + 32 + j * 27), line, font=font(FONTB, 23), fill=INK)
        sl = wrap(d, summ, font(FONT, 17), cw - 100)
        for j, line in enumerate(sl[:2]):
            d.text((tx, y + 62 + j * 22), line, font=font(FONT, 17),
                   fill=(60, 60, 60))

    # Ticker strip.
    ty0, ty1 = 924, 978
    d.rectangle([10, ty0, W - 10, ty1], fill=NAVY)
    d.text((W // 2, (ty0 + ty1) // 2), TICKER, font=font(FONTB, 15),
           fill=WHITE, anchor="mm")

    # Footer.
    d.text((W // 2, 1000),
           "SOURCES: REUTERS  •  BBC  •  USA TODAY  •  WSJ  •  AL JAZEERA  •  THE HINDU",
           font=font(FONT, 15), fill=GREY, anchor="mm")
    return img


if __name__ == "__main__":
    pic = build()
    pic.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", pic.size)
