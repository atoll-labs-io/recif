# Builds the page header (assets/entete.jpg): a reef in the flat 2D style of the channel thumbnails,
# kept sparse so the title stays readable. Seaweed, rocks and tube coral are cut from the thumbnail
# background (fond-canva-2d.jpg, from atoll-labs-io/atollducrabe); the other corals are drawn here.
# Usage: uv run --with pillow --with numpy --with scipy python outils/entete.py
import math
import random
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps
from scipy import ndimage

HERE = Path(__file__).parent
OUT = HERE.parent / "assets" / "entete.jpg"
FONT = str(Path.home() / ".local/share/fonts/Anton-Regular.ttf")
W, H = 2560, 760
SS = 4  # shapes are drawn this many times larger, then shrunk: PIL draws without anti-aliasing
WATER, SAND, SHADOW, DOT = (4, 154, 206), (241, 227, 188), (204, 186, 143), (98, 81, 56)
OUTLINE, SAND_TEXT = (20, 16, 14), (233, 196, 106)

src = Image.open(HERE / "fond-canva-2d.jpg").convert("RGB")


def cut(box, scale, keep, mirror=False):
    """A piece of the source with water, sand and shadow made transparent, keeping only the shapes `keep` picks."""
    a = np.asarray(src.crop(box)).astype(int)
    background = np.zeros(a.shape[:2], bool)
    for c in (WATER, SAND, SHADOW):
        background |= np.abs(a - c).sum(axis=2) < 40
    shapes, n = ndimage.label(~background)
    alpha = np.isin(shapes, keep(shapes, n)) * 255
    im = Image.fromarray(np.dstack([a, alpha]).astype(np.uint8), "RGBA")
    if mirror:
        im = ImageOps.mirror(im)
    return im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)


def largest(shapes, n):
    sizes = ndimage.sum(np.ones_like(shapes), shapes, range(1, n + 1))
    return [int(np.argmax(sizes)) + 1]


def rooted(shapes, n):
    return [i for i in np.unique(shapes[-1]) if i]


def stones(shapes, n):
    sizes = ndimage.sum(np.ones_like(shapes), shapes, range(1, n + 1))
    cut_off = set(np.unique(shapes[-1]))
    return [i for i in range(1, n + 1) if sizes[i - 1] > 300 and i not in cut_off]


def horizon(x):
    return 600 + 12 * math.sin(x / 260) + 5 * math.sin(x / 97 + 1)


class Smooth:
    def __init__(self, im):
        self.im = im
        self.layer = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.layer)

    def _p(self, pts):
        return [(x * SS, y * SS) for x, y in pts]

    def polygon(self, pts, fill, outline=OUTLINE, width=6):
        self.d.polygon(self._p(pts), fill=fill)
        if outline:
            self.d.line(self._p(pts + pts[:1]), fill=outline, width=round(width * SS), joint="curve")

    def ellipse(self, box, fill, outline=OUTLINE, width=6):
        self.d.ellipse([c * SS for c in box], fill=fill, outline=outline, width=round(width * SS) if outline else 0)

    def line(self, pts, fill, width):
        self.d.line(self._p(pts), fill=fill, width=round(width * SS), joint="curve")
        for x, y in (pts[0], pts[-1]):
            r = width / 2
            self.d.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], fill=fill)

    def flush(self):
        small = self.layer.resize((W, H), Image.LANCZOS)
        self.im.paste(small, (0, 0), small)
        self.__init__(self.im)


def branch_coral(v, x, y, size, colour, seed):
    """A branching coral: an outlined stroke tree, drawn black-then-colour so every branch gets an outline."""
    rng = random.Random(seed)
    segments = []

    def grow(px, py, angle, length, depth):
        nx, ny = px + length * math.cos(angle), py - length * math.sin(angle)
        segments.append(((px, py), (nx, ny), depth))
        if depth < 3:
            for spread in (-0.45, 0.4):
                grow(nx, ny, angle + spread + rng.uniform(-0.15, 0.15), length * 0.72, depth + 1)

    grow(x, y, math.pi / 2, size * 0.42, 0)
    for width, fill in ((size * 0.16 + 10, OUTLINE), (size * 0.16, colour)):
        for a, b, depth in segments:
            v.line([a, b], fill, max(4, width * (0.8 ** depth) - (0 if fill == OUTLINE else 0)))


def brain_coral(v, x, y, r, colour):
    v.polygon([(x + r * math.cos(math.radians(a)), y - r * 0.75 * math.sin(math.radians(a))) for a in range(0, 181, 6)], colour)
    for k in (0.4, 0.7):
        v.line([(x + r * k * math.cos(math.radians(a)), y - r * 0.75 * k * math.sin(math.radians(a)) - 4)
                for a in range(20, 161, 10)], (196, 120, 70), 4)


def sea_fan(v, x, y, r, colour):
    pts = [(x, y)] + [(x + r * math.cos(math.radians(a)), y - r * 1.1 * math.sin(math.radians(a))) for a in range(25, 156, 8)]
    v.polygon(pts, colour)
    for a in range(40, 141, 25):
        v.line([(x, y), (x + r * 0.85 * math.cos(math.radians(a)), y - r * 0.95 * math.sin(math.radians(a)))], (120, 60, 140), 4)


im = Image.new("RGB", (W, H), WATER)
# Seaweed goes in before the sand: its cut-off base then disappears under the sand line.
for mirror in (False, True):
    seaweed = cut((0, 330, 262, 690), 0.6, rooted, mirror)
    edge = W - 260 if mirror else 260
    x_sw = W - 300 - seaweed.width if mirror else 300
    im.paste(seaweed, (x_sw, round(horizon(edge)) - seaweed.height + 40), seaweed)
v = Smooth(im)
v.polygon([(x, horizon(x)) for x in range(0, W + 1, 4)] + [(W, H), (0, H)], SAND, outline=None)
rng = random.Random(7)
for _ in range(60):
    x = rng.uniform(0, W)
    y = rng.uniform(horizon(x) + 20, H)
    rx = rng.uniform(4, 8)
    v.ellipse((x - rx, y - rx * 0.45, x + rx, y + rx * 0.45), DOT, outline=None)
v.flush()

# Back row of corals behind the front pieces, all near the edges so the centre stays clear for the text.
for x, kind, size, colour in [(120, "fan", 150, (176, 110, 196)), (2440, "fan", 140, (176, 110, 196)),
                              (430, "branch", 230, (240, 128, 92)), (2150, "branch", 210, (240, 128, 92)),
                              (700, "brain", 90, (236, 176, 96)), (1880, "brain", 80, (236, 176, 96))]:
    y = horizon(x) + 30
    if kind == "fan":
        sea_fan(v, x, y, size, colour)
    elif kind == "branch":
        branch_coral(v, x, y, size, colour, seed=x)
    else:
        brain_coral(v, x, y, size, colour)
v.flush()

for mirror in (False, True):
    rocks = cut((0, 1270, 330, 1527), 0.6, stones, mirror)
    im.paste(rocks, (W - rocks.width if mirror else 0, round(horizon(80)) - 10), rocks)
tube = cut((850, 1150, 1080, 1440), 0.55, largest)
im.paste(tube, (560, round(horizon(600)) - tube.height + 50), tube)
im.paste(ImageOps.mirror(tube), (1960, round(horizon(2000)) - tube.height + 50), ImageOps.mirror(tube))

draw = ImageDraw.Draw(im)
y = 110
for text, size, fill in (("L'ATOLL DU CRABE", 200, "white"), ("BIENVENUE AU RÉCIF", 110, SAND_TEXT)):
    font = ImageFont.truetype(FONT, size)
    stroke = size // 14
    left, top, right, bottom = draw.textbbox((0, 0), text, font=font, stroke_width=stroke)
    draw.text(((W - (right - left)) / 2 - left, y - top), text, font=font, fill=fill, stroke_width=stroke, stroke_fill="black")
    y += bottom - top + 40

im.save(OUT, quality=92)
print(OUT)
