"""Breite Zuschnitte für die Gestaltungsvarianten. Aufruf: python3 bilder_varianten.py ORDNER_ORIGINALE ZIEL_IMG"""
import sys
from PIL import Image, ImageOps
SRC, OUT = sys.argv[1].rstrip("/") + "/", sys.argv[2].rstrip("/") + "/"
B = {
    "hafen-pano": ("stock-birken-q0V4HKAUdyo-unsplash.jpg", (21, 9), 0.5, 0.5, [800, 1200, 1600, 2000]),
    "yacht-breit": ("michael-held-HvIdCs2aU-k-unsplash.jpg", (16, 9), 0.5, 0.45, [800, 1200, 1600, 2000]),
}
def crop(im, ar, fx, fy):
    w, h = im.size; tr = ar[0] / ar[1]
    if w / h > tr:
        nw = int(h * tr); x = int(min(max(fx * w - nw / 2, 0), w - nw)); return im.crop((x, 0, x + nw, h))
    nh = int(w / tr); y = int(min(max(fy * h - nh / 2, 0), h - nh)); return im.crop((0, y, w, y + nh))
for k, (f, ar, fx, fy, ws) in B.items():
    im = crop(ImageOps.exif_transpose(Image.open(SRC + f)).convert("RGB"), ar, fx, fy)
    for w in ws:
        r = im.resize((w, round(w * ar[1] / ar[0])), Image.LANCZOS)
        r.save(f"{OUT}{k}-{w}.avif", quality=50, speed=6)
        r.save(f"{OUT}{k}-{w}.webp", quality=72, method=6)
    print(k, im.size)
