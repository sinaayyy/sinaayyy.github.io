"""Render a region of a PDF page, trim the white margins, save as PNG or JPEG.

usage: python tools/crop_figure.py <pdf> <page> <x0> <y0> <x1> <y1> <dpi> <out> [max_width]
Coordinates are PDF points on the page.
"""
import io
import sys

import pymupdf
from PIL import Image, ImageChops

pdf, page_no = sys.argv[1], int(sys.argv[2])
x0, y0, x1, y1 = [float(v) for v in sys.argv[3:7]]
dpi, out = int(sys.argv[7]), sys.argv[8]
max_width = int(sys.argv[9]) if len(sys.argv) > 9 else 1400

page = pymupdf.open(pdf)[page_no - 1]
pix = page.get_pixmap(dpi=dpi, clip=pymupdf.Rect(x0, y0, x1, y1), alpha=False)
image = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")

white = Image.new("RGB", image.size, (255, 255, 255))
diff = ImageChops.difference(image, white).convert("L").point(lambda v: 255 if v > 3 else 0)
box = diff.getbbox()
if box:
    pad = 6
    box = (max(box[0] - pad, 0), max(box[1] - pad, 0), min(box[2] + pad, image.width), min(box[3] + pad, image.height))
    image = image.crop(box)
if image.width > max_width:
    image = image.resize((max_width, round(image.height * max_width / image.width)), Image.LANCZOS)

if out.lower().endswith((".jpg", ".jpeg")):
    image.save(out, quality=86, optimize=True, progressive=True)
else:
    image.save(out, optimize=True)
print(out.split("\\")[-1], image.width, "x", image.height)
