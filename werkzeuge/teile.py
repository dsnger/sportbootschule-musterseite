import sys
from PIL import Image
f, h = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 1800
im = Image.open(f); W, H = im.size
out = []
for i, y in enumerate(range(0, H, h)):
    t = im.crop((0, y, W, min(H, y + h)))
    if W > 1000: t = t.resize((W * 2 // 3, t.size[1] * 2 // 3))
    n = f.replace('.png', f'-{i}.png'); t.save(n); out.append(n)
print(' '.join(out))
