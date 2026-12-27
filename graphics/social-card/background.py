"""Draw the social card background.

pixi exec -s pillow -s numpy python graphics/social-card/background.py
"""
import numpy as np
from PIL import Image, ImageDraw

S = 3  # supersampling
W, H = 1200, 630
BG = np.array([30, 30, 32])
FG = np.array([220, 220, 220])
rng = np.random.default_rng(7)

img = Image.new("RGB", (W * S, H * S), tuple(BG))
d = ImageDraw.Draw(img)
x = np.linspace(-10, W + 10, 1200)
N = 17
for i in range(N):
    t = i / (N - 1)
    y = np.zeros_like(x)
    for _ in range(26):
        c = rng.normal(850, 230)
        w = rng.uniform(14, 60)
        y += rng.uniform(0.1, 1) * np.exp(-(((x - c) / w) ** 2))
    envelope = np.exp(-(((x - 850) / 330) ** 2))
    y = 475 + t * 170 - y * envelope * 20 - 1.2 * np.sin(x / 23 + i * 2)
    pts = [(a * S, b * S) for a, b in zip(x, y)]
    d.polygon(pts + [(W * S + 99, H * S + 99), (-99, H * S + 99)], fill=tuple(BG))
    k = 0.22 + 0.5 * t
    d.line(pts, fill=tuple((BG + (FG - BG) * k).astype(int)), width=round(1.7 * S), joint="curve")
img = img.resize((W, H), Image.LANCZOS)

# The logo's letters, without its rounded square (same colour as the background)
logo = Image.open("static/android-chrome-512x512.png").convert("RGBA").crop((40, 90, 472, 422))
base = Image.new("RGBA", logo.size, (*BG.tolist(), 255))
logo = Image.alpha_composite(base, logo).convert("RGB").resize((83, 64), Image.LANCZOS)
img.paste(logo, (70, 62))
img.save("assets/social-card/background.png", optimize=True)
