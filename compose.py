#!/usr/bin/env python3
"""Build the 1024x1024 front page for todays-news (Sunday 6 December 2026).

Layout (deliberately different from the sibling news-image-20261206
entry, which used a 3x2 grid): a wide LEAD panel on the left (Europa
Clipper, with an illustration painted fresh for this entry), two
stacked panels on the right, three panels in a bottom row, then a
full-width ALSO TODAY strip. Six stories, each with its own
illustration, and every headline typeset with PIL so the spelling is
exact and legible at full size. Output is deterministic: same inputs,
same PNG bytes.
"""
import os

from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "entry.png")
W = H = 1024

NAVY = (13, 30, 48)
GOLD = (212, 154, 44)
PAPER = (244, 241, 232)
INK = (18, 22, 32)
BODY = (52, 58, 72)

SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def load_font(path, size):
    return ImageFont.truetype(path, size)


def wrap_text(draw, text, font, max_width):
    """Greedy word wrap of `text` to lines no wider than `max_width`."""
    lines, current = [], ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def headline_font(draw, text, max_width, max_size=26):
    """Largest bold size (down to 16) that fits `text` on one line."""
    for size in range(max_size, 15, -1):
        candidate = load_font(SANS_BOLD, size)
        if draw.textlength(text, font=candidate) <= max_width:
            return candidate
    return load_font(SANS_BOLD, 16)


def cover_crop(source_path, width, height):
    """Resize `source_path` to cover (width, height), centre-cropped."""
    source = Image.open(source_path).convert("RGB")
    src_w, src_h = source.size
    scale = max(width / src_w, height / src_h)
    new_w, new_h = int(src_w * scale + 0.5), int(src_h * scale + 0.5)
    source = source.resize((new_w, new_h), Image.LANCZOS)
    left = (new_w - width) // 2
    top = (new_h - height) // 2
    return source.crop((left, top, left + width, top + height))


def panel(draw, canvas, x, y, w, h, tag, color, head, body,
          img_file, img_h, cap_size=18, cap_lines=3):
    """One story panel: illustration on top, tag pill, headline, caption."""
    draw.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=PAPER)
    image = cover_crop(os.path.join(BASE, img_file), w, img_h)
    canvas.paste(image, (x, y))
    draw.rectangle([x, y, x + w, y + img_h], outline=(200, 200, 200), width=1)
    text_y = y + img_h + 10
    tag_w = draw.textlength(tag, font=load_font(SANS_BOLD, 18)) + 18
    draw.rounded_rectangle([x + 14, text_y, x + 14 + tag_w, text_y + 26],
                           radius=6, fill=color)
    draw.text((x + 23, text_y + 3), tag, font=load_font(SANS_BOLD, 18),
              fill=(255, 255, 255))
    head_font = headline_font(draw, head, w - 28)
    draw.text((x + 14, text_y + 32), head, font=head_font, fill=INK)
    lines = wrap_text(draw, body, load_font(SANS, cap_size), w - 28)
    line_y = text_y + 60
    for line in lines[:cap_lines]:
        draw.text((x + 14, line_y), line, font=load_font(SANS, cap_size),
                  fill=BODY)
        line_y += cap_size + 3


def build():
    canvas = Image.new("RGB", (W, H), NAVY)
    draw = ImageDraw.Draw(canvas)

    # Masthead.
    draw.text((W // 2, 12), "ONE DAY IN THE WORLD",
              font=load_font(SERIF_BOLD, 46), fill=(255, 255, 255),
              anchor="ma")
    draw.text((W // 2, 70), "SUNDAY  •  6  DECEMBER  2026  •  ONE PAGE, SIX STORIES",
              font=load_font(SANS_BOLD, 22), fill=GOLD, anchor="ma")
    draw.line([(24, 108), (1000, 108)], fill=GOLD, width=4)

    europa = "media-generation-europa-clipper-news-lead-0-a965d139-3849-4558-9538-fa19a85f38b9.jpg"
    neurons = "media-generation-living-neurons-computer-0-cfe1da26-5071-4b1c-9acc-d9f4bcbff89c.webp"
    cellgemma = "media-generation-cellgemma-cancer-ai-0-4a87bd0a-95ea-4f26-8eb9-540b75aabf14.webp"
    wind = "media-generation-offshore-wind-sunrise-0-d495342d-6cd2-48a7-b2ba-5117e2f29c78.webp"
    sport = "media-generation-sport-comebacks-0-7ac3620e-040e-43c3-aad3-1fc7eb2e30d5.webp"
    forthood = "media-generation-fort-hood-sober-0-4c4a285c-ae6a-4173-a1da-f912f588b61b.webp"

    # Lead panel, left (wide).
    panel(draw, canvas, 24, 124, 620, 400, "SPACE", (16, 96, 100),
          "EUROPA, HERE WE COME",
          "NASA's Clipper buzzes past Earth, borrowing gravity on its way to Jupiter's icy moon Europa.",
          europa, 250)
    # Right column, two stacked panels.
    panel(draw, canvas, 660, 124, 340, 192, "SCIENCE", (30, 90, 110),
          "A LIVING COMPUTER",
          "Princeton builds a computer from living neurons.",
          neurons, 84, cap_size=16, cap_lines=2)
    panel(draw, canvas, 660, 332, 340, 192, "HEALTH", (168, 60, 110),
          "AI TAKES ON CANCER",
          "DeepMind's CellGemma runs a million virtual drug tests.",
          cellgemma, 84, cap_size=16, cap_lines=2)
    # Bottom row, three panels.
    panel(draw, canvas, 24, 540, 314, 240, "CLIMATE", (20, 110, 80),
          "WIND PASSES 51 GW",
          "China's offshore wind tops half the world's total.",
          wind, 128)
    panel(draw, canvas, 355, 540, 314, 240, "SPORT", (178, 88, 10),
          "A SUNDAY OF COMEBACKS",
          "Barca win 4-1; Italy take a 4th Davis Cup in a row.",
          sport, 128)
    panel(draw, canvas, 686, 540, 314, 240, "JUSTICE", (70, 70, 84),
          "FIRST EXECUTION SINCE 1961",
          "Fort Hood gunman executed by firing squad in Texas.",
          forthood, 128)

    # ALSO TODAY strip.
    strip_x, strip_y, strip_w, strip_h = 24, 796, 976, 204
    draw.rounded_rectangle([strip_x, strip_y, strip_x + strip_w,
                            strip_y + strip_h], radius=10,
                           fill=(30, 52, 74))
    draw.text((strip_x + 20, strip_y + 14), "ALSO TODAY",
              font=load_font(SANS_BOLD, 24), fill=GOLD)
    draw.line([(strip_x + 20, strip_y + 52),
               (strip_x + strip_w - 20, strip_y + 52)],
              fill=(80, 100, 125), width=2)
    left_items = ["Henna joins UNESCO heritage list",
                  "Khmer wedding celebrated in Phnom Penh",
                  "ISRO restores NavIC navigation"]
    right_items = ["Niemann wins the Australian Open",
                   "Canada take the Concacaf W title"]
    item_y = strip_y + 66
    for item in left_items:
        draw.text((strip_x + 20, item_y), "\u2022  " + item,
                  font=load_font(SANS, 19), fill=(230, 235, 240))
        item_y += 36
    item_y = strip_y + 66
    for item in right_items:
        draw.text((strip_x + 500, item_y), "\u2022  " + item,
                  font=load_font(SANS, 19), fill=(230, 235, 240))
        item_y += 36
    draw.text((strip_x + 20, strip_y + strip_h - 30),
              "Full stories + sources: see README",
              font=load_font(SANS, 15), fill=(150, 160, 175))

    canvas.save(OUT, format="PNG", optimize=True)
    print("saved", OUT, os.path.getsize(OUT), "bytes", canvas.size)


if __name__ == "__main__":
    build()
