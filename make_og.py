#!/usr/bin/env python3
"""make_og.py — og.png 1200x630 for MeowMeow Sushi demo host (t_60d9b44e, 2026-12-02).
Design: nori-ink field, maneki-gold paw constellation top-left, big rice-cream display
name, salmon-coral rule, tagline + address lines. Painter asserts: every text line
measured and inside the frame before save; shop identity only (no builder markers)."""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")
W, H = 1200, 630
fails = []

INK_HI = (26, 29, 36)
INK_LO = (14, 16, 21)
CREAM = (247, 241, 227)
CREAM_HI = (255, 250, 240)
GOLD = (217, 164, 65)
GOLD_HI = (232, 189, 109)
CORAL = (217, 91, 63)
CORAL_HI = (229, 118, 92)

def F(size):
    for cand in (
        "/System/Library/Fonts/Supplemental/Impact.ttf",
        "/System/Library/Fonts/Supplemental/Arial Black.ttf",
    ):
        if os.path.exists(cand):
            try:
                return ImageFont.truetype(cand, size, index=0)
            except Exception:
                continue
    return ImageFont.load_default()

def SERIF(size):
    for cand in (
        "/System/Library/Fonts/Supplemental/Georgia.ttf",
        "/System/Library/Fonts/Georgia.ttf",
    ):
        if cand and os.path.exists(cand):
            try:
                return ImageFont.truetype(cand, size, index=0)
            except Exception:
                continue
    return ImageFont.load_default()

img = Image.new("RGB", (W, H))
d = ImageDraw.Draw(img)

# nori-ink vertical gradient
for y in range(H):
    t = y / H
    r = int(INK_HI[0] + (INK_LO[0] - INK_HI[0]) * t)
    g = int(INK_HI[1] + (INK_LO[1] - INK_HI[1]) * t)
    b = int(INK_HI[2] + (INK_LO[2] - INK_HI[2]) * t)
    d.line([(0, y), (W, y)], fill=(r, g, b))

# top gold rule + bottom coral bands
d.rectangle([0, 0, W, 8], fill=GOLD)
d.rectangle([0, H - 52, W, H], fill=(120, 40, 26))
d.rectangle([0, H - 52, W, H - 48], fill=CORAL)

# paw function (matches favicon/site motif proportions)
def paw(cx, cy, s, color):
    def e(dx, dy, rx, ry):
        x, y = cx + dx * s, cy + dy * s
        d.ellipse([x - rx * s, y - ry * s, x + rx * s, y + ry * s], fill=color)
    e(0, 8, 15, 12.5)
    e(-19.5, -8.5, 7, 8.5)
    e(-7, -18, 7, 8.5)
    e(7, -18, 7, 8.5)
    e(19.5, -8.5, 7, 8.5)

# paw constellation, top-right cluster (gold, dimmed like a night sky)
paw(1030, 128, 2.4, GOLD)          # hero paw
paw(916, 74, 0.95, (140, 104, 44))  # dim satellites
paw(1118, 210, 0.7, (112, 84, 38))
paw(958, 208, 0.42, (90, 68, 32))

# left text column
L = 84
y = 130

def line(txt, font, color, dy, tracking=0.0, assert_max=None):
    global y
    # letter spacing via per-char advance
    widths = [d.textbbox((0, 0), ch, font=font)[2] for ch in txt]
    sp = tracking * font.size
    total = sum(widths) + sp * (len(txt) - 1)
    x = L
    for ch, w in zip(txt, widths):
        d.text((x, y), ch, font=font, fill=color)
        x += w + sp
    if assert_max and L + total > assert_max:
        fails.append(f"line too wide: {txt!r} ends at {L + total} > {assert_max}")
    y += dy
    return total

name1 = line("MEOWMEOW", F(108), CREAM_HI, 106, tracking=0.012, assert_max=905)
name2_y = y
line("SUSHI", F(108), GOLD, 118, tracking=0.012, assert_max=905)

# coral rule between name and tagline
d.rectangle([L, y - 4, L + 150, y + 2], fill=CORAL_HI)
y += 26

ser = SERIF(30)
tag = "All sushi, fresh and made to order."
tw = d.textbbox((0, 0), tag, font=ser)[2]
d.text((L, y), tag, font=ser, fill=(216, 210, 192))
if L + tw > 905: fails.append(f"tagline too wide: {tw}")
y += 62

sm = SERIF(24)
addr = "1003 W. Northland Ave, Suite B  ·  Appleton, WI"
aw = d.textbbox((0, 0), addr, font=sm)[2]
d.text((L, y), addr, font=sm, fill=(159, 152, 133))
if L + aw > 1116: fails.append(f"address line too wide: {aw}")

# bottom band label
lab = "First restaurant of the Fox Valley sushi truck"
lf = F(26)
lw = d.textbbox((0, 0), lab, font=lf)[2]
d.text((L, H - 38), lab, font=lf, fill=(244, 226, 214))
if L + lw > 1116: fails.append(f"bottom label too wide: {lw}")

# right-side vertical clearance check: name column must not reach paw hero (1030-2.4*34=~948 left edge)
hero_paw_left = 1030 - 2.4 * 34
if L + name1 > hero_paw_left - 12:
    fails.append(f"name ink reaches paw: name right {L + name1} vs paw left {hero_paw_left}")

if fails:
    print("OG ASSERT FAILS:"); [print(" -", f) for f in fails]; raise SystemExit(1)

img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, img.size, os.path.getsize(OUT), "bytes")
