"""Social preview card (1200x630): name, role and the unit balls of the p-norm. No photo.

usage, from the repository root (Windows fonts, needs Pillow):
    python tools/make_og_card.py images/og-card.png
"""
import math
import sys

from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]
S = 2                                   # supersampling
W, H = 1200 * S, 630 * S
FONTS = "C:/Windows/Fonts/"
INK, MUTED, TEAL, RULE, BG = "#2b2d2c", "#6a6f6c", "#0d6a5d", "#dedbd2", "#fcfbf8"


def font(name, size):
    return ImageFont.truetype(FONTS + name, size * S)


im = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(im)

# Left: the text
x = 84 * S
d.text((x, 150 * S), "Yanis Bardes", font=font("palab.ttf", 96), fill=INK)
d.text((x, 272 * S), "PhD candidate in AI", font=font("segoeui.ttf", 40), fill=INK)
d.text((x, 328 * S), "Université Paris-Saclay and Alten Labs", font=font("segoeui.ttf", 30), fill=MUTED)
d.line([(x, 394 * S), (x + 560 * S, 394 * S)], fill=RULE, width=2 * S)
d.text((x, 418 * S), "semi-supervised learning / federated learning", font=font("consola.ttf", 22), fill=MUTED)
d.text((x, 450 * S), "object detection / on-device training", font=font("consola.ttf", 22), fill=MUTED)
d.text((x, 536 * S), "sinaayyy.github.io", font=font("consolab.ttf", 26), fill=TEAL)

# Right: unit balls of the p-norm, from the diamond (p = 1) to the square (p = infinity)
cx, cy, radius = 930 * S, 300 * S, 196 * S


def ball(p, n=720):
    s = 2.0 / p if p else 0.0           # p = 0 stands for infinity
    pts = []
    for k in range(n + 1):
        t = 2 * math.pi * k / n
        c, w = math.cos(t), math.sin(t)
        px = math.copysign(abs(c) ** s, c) if abs(c) > 1e-12 else 0.0
        py = math.copysign(abs(w) ** s, w) if abs(w) > 1e-12 else 0.0
        pts.append((cx + radius * px, cy + radius * py))
    return pts


for p, colour, width in ((1, "#9cc6bf", 2), (1.5, "#7fb5ad", 2), (4, "#7fb5ad", 2), (0, "#9cc6bf", 2), (2, TEAL, 4)):
    d.line(ball(p), fill=colour, width=width * S, joint="curve")
d.line([(cx - radius - 26 * S, cy), (cx + radius + 26 * S, cy)], fill=RULE, width=1 * S)
d.line([(cx, cy - radius - 26 * S), (cx, cy + radius + 26 * S)], fill=RULE, width=1 * S)
for p, colour, width in ((1, "#9cc6bf", 2), (1.5, "#7fb5ad", 2), (4, "#7fb5ad", 2), (0, "#9cc6bf", 2), (2, TEAL, 4)):
    d.line(ball(p), fill=colour, width=width * S, joint="curve")
label = "p = 1, 1.5, 2, 4, \u221e"
f = font("consola.ttf", 22)
d.text((cx - d.textlength(label, font=f) / 2, cy + radius + 44 * S), label, font=f, fill=MUTED)

im = im.resize((1200, 630), Image.LANCZOS)
im.save(OUT, optimize=True)
print(OUT.split("/")[-1], im.size)
