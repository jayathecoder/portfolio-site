#!/usr/bin/env python3
"""Generate a 1200x630 Open Graph social-preview image."""
from PIL import Image, ImageDraw, ImageFont
import math

W, H = 1200, 630
img = Image.new("RGB", (W, H), "#070a14")
px = img.load()

# Diagonal gradient background
c1 = (10, 14, 28); c2 = (18, 14, 44)
for y in range(H):
    for x in range(0, W, 2):
        t = (x / W + y / H) / 2
        r = int(c1[0] + (c2[0]-c1[0]) * t)
        g = int(c1[1] + (c2[1]-c1[1]) * t)
        b = int(c1[2] + (c2[2]-c1[2]) * t)
        px[x, y] = (r, g, b)
        if x + 1 < W: px[x+1, y] = (r, g, b)

draw = ImageDraw.Draw(img, "RGBA")

# Neon glow blobs (soft, subtle)
def blob(cx, cy, rad, color, peak=38):
    for r in range(rad, 0, -3):
        a = int(peak * (1 - r / rad) ** 2.2)
        draw.ellipse([cx-r, cy-r, cx+r, cy+r], fill=color + (a,))
blob(60, 40, 300, (0, 229, 255), 34)
blob(1150, 600, 340, (124, 92, 255), 40)
blob(1080, 60, 200, (255, 77, 138), 26)

# Grid lines
for x in range(0, W, 54):
    draw.line([(x, 0), (x, H)], fill=(255, 255, 255, 9))
for y in range(0, H, 54):
    draw.line([(0, y), (W, y)], fill=(255, 255, 255, 9))

# Left-side vignette to keep text crisp
for x in range(0, 760):
    a = int(150 * (1 - x / 760))
    draw.line([(x, 0), (x, H)], fill=(7, 10, 20, a))

def load(size, bold=True):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for p in paths:
        try: return ImageFont.truetype(p, size)
        except Exception: pass
    return ImageFont.load_default()

f_name = load(82, True)
f_role = load(40, True)
f_sub  = load(26, False)
f_mono = load(24, True)
f_tag  = load(22, True)

# Monogram chip
draw.rounded_rectangle([80, 70, 176, 166], radius=22, fill=(124, 92, 255))
draw.text((128, 118), "JV", font=load(56, True), fill="white", anchor="mm")

# Text
draw.text((80, 250), "Jaya Vishwakarma", font=f_name, fill="#eef2fb")
draw.text((80, 350), "Backend Software Engineer", font=f_role, fill="#00e5ff")
draw.text((80, 410), "3 yrs · Java · Spring Boot · C++ · TypeScript · PostgreSQL", font=f_sub, fill="#9aa6c2")

# Tag pills
tags = ["IBM Software Labs", "Microservices", "System Design", "REST APIs"]
x = 80; y = 480
for tg in tags:
    bbox = draw.textbbox((0, 0), tg, font=f_tag)
    w = bbox[2] - bbox[0]
    draw.rounded_rectangle([x, y, x + w + 40, y + 48], radius=24,
                           outline=(124, 92, 255), width=2, fill=(124, 92, 255, 30))
    draw.text((x + 20, y + 24), tg, font=f_tag, fill="#e8ecf6", anchor="lm")
    x += w + 40 + 16

# bottom accent line
draw.rectangle([0, H-6, W, H], fill=(124, 92, 255))
draw.text((80, 565), "jaya-vishwakarma.dev", font=f_mono, fill="#6b7794")

img.save("assets/og-image.png", "PNG")
print("Wrote assets/og-image.png")
