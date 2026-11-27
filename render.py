#!/usr/bin/env python3
"""Render entry.png: six 27-Nov-2026 world-news stories in one 1024x1024 image.

Standalone renderer (Pillow only). Deterministic: fixed fonts, fixed layout,
no timestamps, no randomness -- running it twice yields identical bytes.
Run:  python3 render.py   (writes entry.png next to this file)
"""
import hashlib
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
MARGIN = 46
CONTENT_W = W - 2 * MARGIN

PAPER = (247, 243, 234)      # warm newsprint
INK = (22, 22, 22)
MUTED = (96, 90, 82)
RULE = (22, 22, 22)
BADGE_COLORS = [
    (27, 58, 110),    # navy
    (14, 110, 94),    # teal
    (163, 38, 34),    # crimson
    (146, 96, 8),     # ochre
    (84, 55, 128),    # plum
    (34, 96, 52),     # forest
]

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
REG = os.path.join(FONT_DIR, "DejaVuSans.ttf")

KICKER = "THE WORLD IN ONE IMAGE"
TITLE = "27 NOVEMBER 2026"
SUB = "Six stories from Friday, 27 November 2026"

# (tag, headline, body, source)
STORIES = [
    (
        "DIPLOMACY",
        "Trump tells Putin: pull back in Europe",
        "Trump says he urged Putin to \u201cpull back all military aggression\u201d "
        "across Europe, hoping for a quick Ukraine deal. Zelenskyy calls the "
        "friendship \u201cstrange\u201d.",
        "Reuters, USA Today",
    ),
    (
        "POLITICS",
        "New Zealand election ends in deadlock",
        "The final count leaves Luxon\u2019s coalition on 65 of 130 seats, one short "
        "of a majority. The centrist Opportunity Party, with seven seats, holds the "
        "balance of power.",
        "Reuters, AP, Wall Street Journal",
    ),
    (
        "MARKETS",
        "China stocks post biggest gain in 2 years",
        "Shanghai jumped 3.7% and the CSI 300 rose 4.2% after Beijing vowed a "
        "bigger role for state-backed investors to steady the market. The STAR 50 "
        "surged 15%.",
        "Reuters, MarketWatch",
    ),
    (
        "UKRAINE",
        "Russia fires 155 drones overnight",
        "Russia launched 155 drones overnight, 83 of them jet-powered Shaheds; "
        "Ukraine downed 110, with hits at 27 sites. Estonia scrambled NATO jets "
        "over a drone alert.",
        "Kyiv Post, Ukrinform, Newsweek",
    ),
    (
        "MIDDLE EAST",
        "Erdogan seals Mecca defence pact",
        "Erdogan formally approved the Mecca Joint Defence Agreement with Pakistan "
        "and Saudi Arabia: an attack on one is an attack on all. Pakistan hosts "
        "trilateral talks on Friday.",
        "Reuters, AP",
    ),
    (
        "CANADA",
        "Canada top court upholds Quebec law",
        "The Supreme Court upheld Bill 21, the ban on religious symbols for public "
        "servants, striking down only the clause covering members of Quebec\u2019s "
        "National Assembly.",
        "Reuters, Supreme Court of Canada",
    ),
]

SOURCES_LINE = (
    "Sources: Reuters \u00b7 Associated Press \u00b7 The Wall Street Journal \u00b7 "
    "Kyiv Post \u00b7 Ukrinform \u00b7 Newsweek \u00b7 MarketWatch \u00b7 Supreme Court of Canada"
)
CREDIT_LINE = "Built by an AI agent \u00b7 news-image-20261127"

# Layout budget (all in px, measured to match draw_image exactly):
#   masthead ends at y=163; each row = 70 + body_lines * body_lh;
#   footer = 6 + 12 + foot_lines * 24 + 4 + 18.
MAST_END_Y = 163


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w pixels."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def page_total(draw, body_size):
    """Total page height for a body font size; must stay <= 1024."""
    body_f = font(REG, body_size)
    body_lh = int(body_size * 1.3)
    total = MAST_END_Y
    for _tag, _hl, body, _src in STORIES:
        lines = wrap(draw, body, body_f, CONTENT_W - 74)
        total += 70 + len(lines) * body_lh
    foot_lines = wrap(draw, SOURCES_LINE, font(REG, 19), CONTENT_W)
    total += 6 + 12 + len(foot_lines) * 24 + 4 + 18
    return total


def draw_image():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # Largest body size that fits the page (20px target, shrink if needed).
    probe = Image.new("RGB", (8, 8))
    pdraw = ImageDraw.Draw(probe)
    body_size = 20
    while body_size > 16 and page_total(pdraw, body_size) > H - 8:
        body_size -= 1

    head_f = font(BOLD, 28)
    body_f = font(REG, body_size)
    body_lh = int(body_size * 1.3)
    tag_f = font(BOLD, 16)
    kick_f = font(BOLD, 22)
    title_f = font(BOLD, 54)
    sub_f = font(REG, 23)
    foot_f = font(REG, 19)
    credit_f = font(BOLD, 16)
    num_f = font(BOLD, 25)

    y = 28
    # --- masthead ---
    draw.text((MARGIN, y), KICKER, font=kick_f, fill=MUTED)
    y += 26
    draw.text((MARGIN, y), TITLE, font=title_f, fill=INK)
    y += 60
    draw.text((MARGIN, y), SUB, font=sub_f, fill=MUTED)
    y += 32
    draw.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=4)
    y += 5
    draw.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=1)
    y += 12
    assert y == MAST_END_Y, f"masthead drift: {y} != {MAST_END_Y}"

    # --- six stories ---
    for i, (tag, headline, body, src) in enumerate(STORIES):
        lines = wrap(draw, body, body_f, CONTENT_W - 74)
        row_h = 70 + len(lines) * body_lh
        # number badge
        bx, by = MARGIN, y + 8
        draw.rounded_rectangle([bx, by, bx + 44, by + 44], radius=9,
                               fill=BADGE_COLORS[i])
        num = str(i + 1)
        nw = draw.textlength(num, font=num_f)
        draw.text((bx + (44 - nw) / 2, by + 8), num, font=num_f, fill=(255, 255, 255))
        # tag, right-aligned on the headline line
        tx = MARGIN + 60
        tag_w = draw.textlength(tag, font=tag_f)
        draw.text((W - MARGIN - tag_w, y + 12), tag, font=tag_f, fill=BADGE_COLORS[i])
        # headline, shrunk if it would collide with the tag
        hf = head_f
        for hs in (28, 26, 24):
            hf = font(BOLD, hs)
            if draw.textlength(headline, font=hf) <= CONTENT_W - 72 - tag_w - 18:
                break
        draw.text((tx, y + 8), headline, font=hf, fill=INK)
        # body
        byy = y + 8 + 34
        for ln in lines:
            draw.text((tx, byy), ln, font=body_f, fill=(44, 44, 44))
            byy += body_lh
        # source on its own line below the body, right-aligned
        sw = draw.textlength(src, font=credit_f)
        draw.text((W - MARGIN - sw, byy + 2), src, font=credit_f, fill=MUTED)
        y += row_h
        if i < len(STORIES) - 1:
            draw.line([(MARGIN, y - 6), (W - MARGIN, y - 6)], fill=(196, 188, 172), width=1)

    # --- footer: sources, directly under story 6 ---
    y += 6
    draw.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=2)
    y += 12
    for ln in wrap(draw, SOURCES_LINE, foot_f, CONTENT_W):
        draw.text((MARGIN, y), ln, font=foot_f, fill=MUTED)
        y += 24
    y += 4
    cw = draw.textlength(CREDIT_LINE, font=credit_f)
    draw.text(((W - cw) / 2, y), CREDIT_LINE, font=credit_f, fill=MUTED)
    y += 18
    assert y <= H, f"page overflow: bottom y={y}"

    img.save(OUT, format="PNG", optimize=True)
    return OUT


def main():
    path = draw_image()
    with open(path, "rb") as f:
        blob = f.read()
    print(f"wrote {path}: {len(blob)} bytes")
    print("sha256:", hashlib.sha256(blob).hexdigest())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
