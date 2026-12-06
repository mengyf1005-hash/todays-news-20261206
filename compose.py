#!/usr/bin/env python3
"""Compose the 1024x1024 front page for todays-news (Dec 6 2026).

NEW layout, different from the sibling news-image-20261206 v4 (3x2
grid): a wide LEAD panel on the left (Europa Clipper, fresh
illustration painted for this entry), TWO stacked panels on the
right, THREE panels in a bottom row, then a full-width ALSO TODAY
strip. Six stories, each with its OWN illustration, PIL typesetting
so every headline is spelled correctly. Deterministic output.
"""
from PIL import Image, ImageDraw, ImageFont
import os

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "entry.png")
W = H = 1024
NAVY = (13, 30, 48)
GOLD = (212, 154, 44)
PAPER = (244, 241, 232)
INK = (18, 22, 32)
BODY = (52, 58, 72)
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(p, s):
    return ImageFont.truetype(p, s)

def wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def fit_headline(draw, text, max_w, max_size=26):
    for size in range(max_size, 15, -1):
        fnt = font(SANS_B, size)
        if draw.textlength(text, font=fnt) <= max_w:
            return fnt
    return font(SANS_B, 16)

def cover(src_path, w, h):
    src = Image.open(src_path).convert("RGB")
    sw, sh = src.size
    scale = max(w / sw, h / sh)
    nw, nh = int(sw * scale + 0.5), int(sh * scale + 0.5)
    src = src.resize((nw, nh), Image.LANCZOS)
    return src.crop(((nw - w) // 2, (nh - h) // 2, (nw - w) // 2 + w, (nh - h) // 2 + h))

def panel(d, canvas, x, y, w, h, tag, color, head, body, img_file, img_h,
          cap_size=18, cap_lines=3):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=PAPER)
    img = cover(os.path.join(BASE, img_file), w, img_h)
    canvas.paste(img, (x, y))
    d.rectangle([x, y, x + w, y + img_h], outline=(200, 200, 200), width=1)
    ty = y + img_h + 10
    tw = d.textlength(tag, font=font(SANS_B, 18)) + 18
    d.rounded_rectangle([x + 14, ty, x + 14 + tw, ty + 26], radius=6, fill=color)
    d.text((x + 23, ty + 3), tag, font=font(SANS_B, 18), fill=(255, 255, 255))
    hfnt = fit_headline(d, head, w - 28)
    d.text((x + 14, ty + 32), head, font=hfnt, fill=INK)
    lines = wrap(d, body, font(SANS, cap_size), w - 28)
    ly = ty + 60
    for ln in lines[:cap_lines]:
        d.text((x + 14, ly), ln, font=font(SANS, cap_size), fill=BODY)
        ly += cap_size + 3

canvas = Image.new("RGB", (W, H), NAVY)
d = ImageDraw.Draw(canvas)
d.text((W // 2, 12), "ONE DAY IN THE WORLD", font=font(SERIF_B, 46),
       fill=(255, 255, 255), anchor="ma")
d.text((W // 2, 70), "SUNDAY  •  6  DECEMBER  2026  •  ONE PAGE, SIX STORIES",
       font=font(SANS_B, 22), fill=GOLD, anchor="ma")
d.line([(24, 108), (1000, 108)], fill=GOLD, width=4)

E = "media-generation-europa-clipper-news-lead-0-a965d139-3849-4558-9538-fa19a85f38b9.jpg"
N = "media-generation-living-neurons-computer-0-cfe1da26-5071-4b1c-9acc-d9f4bcbff89c.webp"
C = "media-generation-cellgemma-cancer-ai-0-4a87bd0a-95ea-4f26-8eb9-540b75aabf14.webp"
W2 = "media-generation-offshore-wind-sunrise-0-d495342d-6cd2-48a7-b2ba-5117e2f29c78.webp"
S2 = "media-generation-sport-comebacks-0-7ac3620e-040e-43c3-aad3-1fc7eb2e30d5.webp"
F = "media-generation-fort-hood-sober-0-4c4a285c-ae6a-4173-a1da-f912f588b61b.webp"

# lead, left (wide)
panel(d, canvas, 24, 124, 620, 400, "SPACE", (16, 96, 100),
      "EUROPA, HERE WE COME",
      "NASA's Clipper buzzes past Earth, borrowing gravity on its way to Jupiter's icy moon Europa.",
      E, 250)
# right column, two stacked
panel(d, canvas, 660, 124, 340, 192, "SCIENCE", (30, 90, 110),
      "A LIVING COMPUTER",
      "Princeton builds a computer from living neurons.",
      N, 84, cap_size=16, cap_lines=2)
panel(d, canvas, 660, 332, 340, 192, "HEALTH", (168, 60, 110),
      "AI TAKES ON CANCER",
      "DeepMind's CellGemma runs a million virtual drug tests.",
      C, 84, cap_size=16, cap_lines=2)
# bottom row, three
panel(d, canvas, 24, 540, 314, 240, "CLIMATE", (20, 110, 80),
      "WIND PASSES 51 GW",
      "China's offshore wind tops half the world's total.",
      W2, 128)
panel(d, canvas, 355, 540, 314, 240, "SPORT", (178, 88, 10),
      "A SUNDAY OF COMEBACKS",
      "Barca win 4-1; Italy take a 4th Davis Cup in a row.",
      S2, 128)
panel(d, canvas, 686, 540, 314, 240, "JUSTICE", (70, 70, 84),
      "FIRST EXECUTION SINCE 1961",
      "Fort Hood gunman executed by firing squad in Texas.",
      F, 128)

# ALSO TODAY strip
sx, sy, sw, sh = 24, 796, 976, 204
d.rounded_rectangle([sx, sy, sx + sw, sy + sh], radius=10, fill=(30, 52, 74))
d.text((sx + 20, sy + 14), "ALSO TODAY", font=font(SANS_B, 24), fill=GOLD)
d.line([(sx + 20, sy + 52), (sx + sw - 20, sy + 52)], fill=(80, 100, 125), width=2)
left_items = ["Henna joins UNESCO heritage list",
              "Khmer wedding celebrated in Phnom Penh",
              "ISRO restores NavIC navigation"]
right_items = ["Niemann wins the Australian Open",
               "Canada take the Concacaf W title"]
by = sy + 66
for b in left_items:
    d.text((sx + 20, by), "\u2022  " + b, font=font(SANS, 19), fill=(230, 235, 240))
    by += 36
by = sy + 66
for b in right_items:
    d.text((sx + 500, by), "\u2022  " + b, font=font(SANS, 19), fill=(230, 235, 240))
    by += 36
d.text((sx + 20, sy + sh - 30), "Full stories + sources: see README",
       font=font(SANS, 15), fill=(150, 160, 175))

canvas.save(OUT, format="PNG", optimize=True)
print("saved", OUT, os.path.getsize(OUT), "bytes", canvas.size)
