"""Snap Store banner (2160x720, 3:1) for bobrossquotes: real bobrossquotes output in a terminal window.

Regenerate (in devbox; needs Pillow, rsvg-convert, Ubuntu Sans/Mono fonts):
    python3 banner.py term.txt banner.png
term.txt is plain text: a line starting with "$ " is drawn as a prompt + command,
everything else as command output. Keep it to ~16 lines of <= 52 columns.
"""
import subprocess, sys, io
from PIL import Image, ImageDraw, ImageFont

W, H = 2160, 720
SANS = "/usr/share/fonts/truetype/ubuntu/UbuntuSans[wdth,wght].ttf"
MONO = "/usr/share/fonts/truetype/ubuntu/UbuntuMono[wght].ttf"
HERE = __file__.rsplit("/", 1)[0] if "/" in __file__ else "."
term = open(sys.argv[1]).read().rstrip("\n").split("\n")

def sans(size, weight):
    f = ImageFont.truetype(SANS, size); f.set_variation_by_name(weight); return f

def mono(size, weight="Regular"):
    f = ImageFont.truetype(MONO, size); f.set_variation_by_name(weight); return f

im = Image.new("RGB", (W, H))
d = ImageDraw.Draw(im)
# Van Dyke brown, like the icon
top, bot = (30, 20, 14), (74, 52, 38)
for y in range(H):
    t = y / (H - 1)
    d.line([(0, y), (W, y)], fill=tuple(round(a + (b - a) * t) for a, b in zip(top, bot)))

# icon, rendered from the same SVG as the store icon
png = subprocess.run(["rsvg-convert", "-w", "150", f"{HERE}/icon.svg"], capture_output=True, check=True).stdout
icon = Image.open(io.BytesIO(png)).convert("RGBA")
im.paste(icon, (140, 118), icon)

d.text((318, 218), "Bob Ross", font=sans(96, "Bold"), fill=(244, 235, 221), anchor="ls")
d.text((322, 262), "quotes", font=sans(46, "Medium"), fill=(126, 178, 214), anchor="ls")
d.text((146, 370), "Happy little thoughts, in your terminal.", font=sans(50, "Medium"), fill=(244, 235, 221), anchor="ls")
d.text((146, 445), "73 quotes from The Joy of Painting.", font=sans(44, "Regular"), fill=(214, 186, 150), anchor="ls")
d.text((148, 560), "snap install bobrossquotes", font=mono(42), fill=(126, 178, 214), anchor="ls")

# terminal window
tx0, ty0, tx1, ty1 = 1250, 60, 2060, 660
d.rounded_rectangle([tx0 + 10, ty0 + 14, tx1 + 10, ty1 + 14], 22, fill=(16, 10, 7))
d.rounded_rectangle([tx0, ty0, tx1, ty1], 22, fill=(21, 29, 41), outline=(120, 92, 70), width=2)
d.rounded_rectangle([tx0, ty0, tx1, ty0 + 52], 22, fill=(40, 52, 70))
d.rectangle([tx0, ty0 + 30, tx1, ty0 + 52], fill=(40, 52, 70))
for i, c in enumerate([(237, 106, 94), (245, 191, 79), (98, 197, 84)]):
    cx = tx0 + 34 + i * 34; d.ellipse([cx - 10, ty0 + 16, cx + 10, ty0 + 36], fill=c)
d.text(((tx0 + tx1) / 2, ty0 + 26), "bobrossquotes", font=sans(26, "Medium"), fill=(200, 210, 226), anchor="mm")

cols = max(len(l) for l in term)
size = 30
while mono(size).getlength("M") * cols > (tx1 - tx0) - 68:
    size -= 1
f, fb = mono(size), mono(size, "Bold")
lh = round(size * 1.32)
x, y = tx0 + 34, ty0 + 84
for line in term:
    if line.startswith("$ "):
        d.text((x, y), "$", font=fb, fill=(130, 220, 140))
        d.text((x + 2 * f.getlength("M"), y), line[2:], font=fb, fill=(230, 236, 244))
    else:
        d.text((x, y), line, font=f, fill=(244, 222, 170))
    y += lh
im.save(sys.argv[2], optimize=True)
