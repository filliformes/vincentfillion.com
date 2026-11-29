"""Generate a waveform tile for a work without photos (same seeded idea as the site's signal lines).

    python tools/make_wave_tile.py quebecoiseries "québécoiseries · 9:15"

Writes assets/media/<key>-wave.webp and <key>-wave-sm.webp (4:3, black, white waveform overview,
one red playhead, small label). The waveform is seeded by the key, so it is always the same.
"""
import math
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
key = sys.argv[1]
label = sys.argv[2] if len(sys.argv) > 2 else key
rnd = random.Random(key)

W, H = 1600, 1200
im = Image.new("RGB", (W, H), (7, 7, 7))
d = ImageDraw.Draw(im)
mid, left, right = H * 0.5, 90, W - 90

# amplitude envelope: a few seeded "phrases" (swells and silences), like an acousmatic piece overview
phrases = [(rnd.uniform(0.03, 0.97), rnd.uniform(0.015, 0.09), rnd.uniform(0.2, 1.0)) for _ in range(14)]
partials = [(rnd.randint(1, 5), rnd.uniform(0, 6.28)) for _ in range(3)]


def env(u):
    a = 0.01
    for c, w, h in phrases:
        a += h * math.exp(-((u - c) ** 2) / (2 * w * w))
    for f, p in partials:
        a *= 0.85 + 0.15 * math.sin(u * f * 6.283 + p)
    return min(1.0, a * 0.62)


for x in range(left, right, 5):
    u = (x - left) / (right - left)
    a = max(1.5, env(u) * (0.45 + 0.55 * rnd.random()) * H * 0.36)
    d.line([(x, mid - a), (x, mid + a)], fill=(228, 228, 228), width=1)

# thin centre line and one red playhead
d.line([(left, mid), (right, mid)], fill=(70, 70, 70), width=1)
ph = left + (right - left) * 0.382
d.line([(ph, H * 0.12), (ph, H * 0.88)], fill=(226, 64, 28), width=2)

try:
    font = ImageFont.truetype("C:/Windows/Fonts/consola.ttf", 30)
except OSError:
    font = ImageFont.load_default()
d.text((left, H - 90), label, fill=(150, 150, 150), font=font)

out = ROOT / "assets" / "media"
im.save(out / f"{key}-wave.webp", "WEBP", quality=82, method=6)
sm = im.copy()
sm.thumbnail((720, 720), Image.LANCZOS)
sm.save(out / f"{key}-wave-sm.webp", "WEBP", quality=80, method=6)
print("wrote", out / f"{key}-wave.webp")
