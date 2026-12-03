#!/usr/bin/env python3
"""Prepare the cover plates and the legibility scrims.

Both plates are 6 x 9 in at 300 DPI (1800 x 2700 px), saved as JPEG so that
LaTeX embeds them as DCTDecode rather than as raw RGB. The front keeps the
dark upper area clear for the title and carries a scrim at the foot for the
credits; the back uses a different crop of the same artwork and a scrim
across the whole plate.

Run from the repository root:  python3 build/make_cover_art.py
"""
import pathlib

from PIL import Image
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
FIG = HERE.parent / 'figures'
SRC = FIG / 'cover_art.jpg'
DPI = 300
W, H = 6 * DPI, 9 * DPI

FIG.mkdir(parents=True, exist_ok=True)

if not SRC.exists():
    raise SystemExit('missing ' + str(SRC))

im = Image.open(SRC).convert('RGB')

# The generator lays its attribution in the bottom strip of the plate. It is
# removed before anything else happens, so that the crop is never visible in
# the resized plate.
WATERMARK = 110
w, h = im.size
if h > WATERMARK:
    im = im.crop((0, 0, w, h - WATERMARK))

im = im.resize((W, H), Image.LANCZOS)

INK = (0x0B, 0x0E, 0x14)


def ramp(stops, y):
    if y <= stops[0][0]:
        return stops[0][1]
    if y >= stops[-1][0]:
        return stops[-1][1]
    for (y0, a0), (y1, a1) in zip(stops[:-1], stops[1:]):
        if y0 <= y <= y1:
            return a0 + (a1 - a0) * (y - y0) / (y1 - y0)
    return stops[-1][1]


def scrim(plate, stops):
    a = np.asarray(plate).astype('float32')
    hh = a.shape[0]
    ys = (1.0 - np.arange(hh) / hh) * 9.0
    alphas = np.array([ramp(stops, float(y)) for y in ys], dtype='float32')
    alphas = alphas[:, None, None]
    ink = np.array(INK, dtype='float32')[None, None, :]
    out = a * (1.0 - alphas) + ink * alphas
    return Image.fromarray(out.clip(0, 255).astype('uint8'))


# Front: the title sits in the upper half of the plate, so the scrim is at
# the foot where the credits and the imprint are set.
FRONT_STOPS = [(0.00, 0.92), (1.20, 0.88), (2.40, 0.72), (3.20, 0.55),
               (3.90, 0.26), (4.60, 0.00), (9.00, 0.00)]

# Back: the whole plate carries a scrim, heaviest where the blurb runs.
BACK_STOPS = [(0.00, 0.92), (2.60, 0.90), (5.40, 0.88), (7.40, 0.90),
              (8.10, 0.93), (9.00, 0.95)]


front = scrim(im, FRONT_STOPS)
front.save(FIG / 'cover_front_art.jpg', quality=94)

# The back uses the same artwork shifted and darkened a little further.
back_src = im.crop((0, 0, W, H)).transpose(Image.FLIP_LEFT_RIGHT)
back = scrim(back_src, BACK_STOPS)
back.save(FIG / 'cover_back_art.jpg', quality=94)

print('cover plates written: ' + str(FIG / 'cover_front_art.jpg') + ' and ' + str(FIG / 'cover_back_art.jpg'))