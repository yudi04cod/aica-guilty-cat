#!/usr/bin/env python3
"""Render entry.png: a very guilty cat beside the coffee mug it just knocked over."""
import math
from PIL import Image, ImageDraw, ImageFont

S = 2                      # supersample, then downscale for smooth edges
W = H = 1024
img = Image.new("RGB", (W * S, H * S), (250, 238, 214))
d = ImageDraw.Draw(img, "RGBA")

INK = (74, 44, 32)
ORANGE = (243, 149, 58)
ORANGE_D = (203, 105, 34)
CREAM = (255, 238, 205)
COFFEE = (92, 52, 28)
COFFEE_L = (140, 88, 48)


def sc(v):
    return tuple(int(round(x * S)) for x in v)


def ell(box, fill, outline=None, width=1):
    d.ellipse(sc(box), fill=fill, outline=outline, width=int(width * S))


def poly(points, fill, outline=None, width=1):
    pts = [sc(p) for p in points]
    d.polygon(pts, fill=fill)
    if outline:
        d.line(pts + [pts[0]], fill=outline, width=int(width * S), joint="curve")


def line(points, fill, width=1):
    d.line([sc(p) for p in points], fill=fill, width=int(width * S), joint="curve")


def rrect(box, radius, fill, outline=None, width=1):
    d.rounded_rectangle(sc(box), radius=int(radius * S), fill=fill,
                        outline=outline, width=int(width * S))


def arc(box, start, end, fill, width=1):
    d.arc(sc(box), start, end, fill=fill, width=int(width * S))


def font(size, bold=True):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}", int(size * S))


def text(xy, s, size, fill=INK, anchor="mm"):
    d.text(sc(xy), s, font=font(size), fill=fill, anchor=anchor)


# ---------- room ----------
for y in range(0, 700, 4):  # warm wall gradient
    t = y / 700
    c = tuple(int(a + (b - a) * t) for a, b in zip((252, 240, 216), (243, 214, 172)))
    d.rectangle([0, y * S, W * S, (y + 4) * S], fill=c)
d.rectangle(sc((0, 690, W, H)), fill=(176, 118, 74))          # floor
for i, y in enumerate(range(690, H, 56)):                      # planks
    line([(0, y), (W, y)], (146, 94, 56), 3)
    for x in range((i * 173) % 340, W, 340):
        line([(x, y), (x, min(y + 56, H))], (146, 94, 56), 3)
line([(0, 690), (W, 690)], (120, 74, 44), 6)
# skirting + a small framed picture, deliberately crooked from the commotion
d.rectangle(sc((0, 648, W, 692)), fill=(255, 248, 232))
line([(0, 648), (W, 648)], (206, 176, 140), 3)
pic = Image.new("RGBA", (190 * S, 150 * S), (0, 0, 0, 0))
pd = ImageDraw.Draw(pic)
pd.rounded_rectangle([0, 0, 190 * S - 1, 150 * S - 1], radius=8 * S,
                     fill=(186, 220, 224), outline=(120, 80, 50), width=10 * S)
pd.ellipse([118 * S, 22 * S, 162 * S, 66 * S], fill=(250, 205, 84))
pd.polygon([(14 * S, 132 * S), (74 * S, 66 * S), (120 * S, 132 * S)], fill=(110, 168, 120))
pd.polygon([(84 * S, 132 * S), (136 * S, 82 * S), (178 * S, 132 * S)], fill=(84, 144, 102))
img.paste(pic.rotate(-7, expand=True, resample=Image.BICUBIC), sc((58, 66)), pic.rotate(-7, expand=True, resample=Image.BICUBIC))

# rug
ell((96, 742, 928, 972), (64, 140, 142), (44, 104, 108), 5)
ell((140, 768, 884, 946), (84, 162, 160))
ell((196, 792, 828, 922), (104, 182, 176))

# ---------- coffee spill (under everything that matters) ----------
spill = [(560, 852), (640, 812), (760, 806), (872, 838), (920, 884),
         (862, 928), (716, 940), (596, 922), (528, 890)]
poly(spill, COFFEE)
ell((596, 830, 812, 906), COFFEE_L)
ell((626, 842, 748, 880), (168, 112, 66))                      # glossy highlight
for cx, cy, r in [(512, 842, 13), (486, 878, 9), (946, 852, 12), (966, 900, 8),
                  (700, 772, 10), (812, 778, 7), (604, 952, 9), (884, 950, 7)]:
    ell((cx - r, cy - r * 0.7, cx + r, cy + r * 0.7), COFFEE)
# pawprints fleeing the scene, toward bottom-left
def pawprint(cx, cy, ang, scale=1.0, alpha=235):
    layer = Image.new("RGBA", (90 * S, 90 * S), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    col = COFFEE + (alpha,)
    ld.ellipse([28 * S, 42 * S, 62 * S, 74 * S], fill=col)
    for tx, ty in [(16, 30), (34, 16), (54, 16), (70, 32)]:
        ld.ellipse([(tx - 8) * S, (ty - 10) * S, (tx + 8) * S, (ty + 10) * S], fill=col)
    layer = layer.resize((int(90 * S * scale), int(90 * S * scale)), Image.LANCZOS)
    layer = layer.rotate(ang, expand=True, resample=Image.BICUBIC)
    img.paste(layer, sc((cx - layer.width / (2 * S), cy - layer.height / (2 * S))), layer)

pawprint(418, 958, 30, 0.8)
pawprint(312, 934, 44, 0.75)
pawprint(214, 972, 34, 0.7)

# ---------- cat tail (coffee-dipped tip) ----------
tail = [(238 + 150 * math.sin(t * 2.2), 806 - 128 * t) for t in
        [i / 40 for i in range(41)]]
for i in range(len(tail) - 1):
    wdt = 52 - 18 * i / len(tail)
    line([tail[i], tail[i + 1]], INK, wdt + 9)
for i in range(len(tail) - 1):
    wdt = 52 - 18 * i / len(tail)
    line([tail[i], tail[i + 1]], ORANGE, wdt)
for t in (0.25, 0.48, 0.7):                                     # tail stripes
    i = int(t * 40)
    line([(tail[i][0] - 20, tail[i][1]), (tail[i][0] + 20, tail[i][1] - 8)], ORANGE_D, 13)
ell((tail[-1][0] - 24, tail[-1][1] - 24, tail[-1][0] + 24, tail[-1][1] + 24), COFFEE, INK, 4)

# ---------- cat body, sitting very, very still ----------
ell((252, 528, 612, 892), ORANGE, INK, 7)                      # body
ell((330, 620, 534, 876), CREAM)                               # belly
for x, y, ln in [(286, 612, 52), (282, 682, 58), (578, 612, 52), (582, 682, 58)]:
    line([(x, y), (x + (ln if x < 432 else -ln), y + 16)], ORANGE_D, 15)
# haunches + hind paws
ell((222, 748, 392, 902), ORANGE, INK, 7)
ell((472, 748, 642, 902), ORANGE, INK, 7)
for cx in (300, 564):
    ell((cx - 74, 848, cx + 74, 908), CREAM, INK, 6)
    for dx in (-30, 0, 30):
        line([(cx + dx, 866), (cx + dx, 892)], INK, 4)
# planted front leg (the innocent one)
line([(398, 716), (384, 856)], INK, 88)
line([(398, 716), (384, 856)], ORANGE, 74)
line([(366, 786), (414, 780)], ORANGE_D, 12)
ell((318, 842, 442, 902), CREAM, INK, 6)
for dx in (-34, 0, 34):
    line([(380 + dx, 862), (380 + dx, 888)], INK, 4)

# ---------- head: flattened ears, maximum guilt ----------
# ears pressed flat sideways
poly([(300, 300), (150, 352), (262, 424)], ORANGE, INK, 7)
poly([(564, 300), (714, 352), (602, 424)], ORANGE, INK, 7)
poly([(282, 330), (196, 362), (262, 398)], (246, 168, 168))
poly([(582, 330), (668, 362), (602, 398)], (246, 168, 168))
ell((238, 252, 626, 610), ORANGE, INK, 8)                      # head
ell((318, 452, 546, 596), CREAM)                               # muzzle patch
for dx, ln in [(-64, 52), (0, 64), (64, 52)]:                  # forehead stripes
    line([(432 + dx, 272), (432 + dx, 272 + ln)], ORANGE_D, 16)
for side in (-1, 1):                                           # cheek stripes
    for dy in (0, 34):
        x0 = 432 + side * 168
        line([(x0, 448 + dy), (x0 - side * 54, 460 + dy)], ORANGE_D, 12)
# raised, worried brows
arc((300, 322, 412, 392), 195, 335, INK, 10)
arc((452, 322, 564, 392), 205, 345, INK, 10)
# huge eyes, pupils slid hard toward the mug (right) while face stays "innocent"
for cx in (356, 508):
    ell((cx - 58, 356, cx + 58, 478), (255, 255, 250), INK, 6)
    ell((cx + 8, 388, cx + 52, 450), (52, 96, 60))             # iris, off to the side
    ell((cx + 20, 398, cx + 44, 440), (24, 18, 16))            # pupil
    ell((cx + 24, 402, cx + 34, 414), (255, 255, 255))         # glint
    arc((cx - 58, 348, cx + 58, 430), 180, 360, INK, 7)        # upper lid line
# nose + tiny wobbly "who, me?" mouth
poly([(412, 492), (452, 492), (432, 516)], (232, 110, 128), INK, 4)
wob = [(384 + i * 8, 544 + (7 if i % 2 else -7)) for i in range(13)]
line(wob, INK, 6)
# drooping whiskers
for side in (-1, 1):
    for dy, droop in [(-16, 6), (4, 22), (24, 40)]:
        x0 = 432 + side * 66
        line([(x0, 508 + dy), (x0 + side * 128, 508 + dy + droop)], (120, 88, 66), 4)
# one nervous sweat drop
poly([(646, 300), (624, 348), (668, 348)], (126, 196, 232), (70, 140, 190), 4)
ell((624, 330, 668, 372), (126, 196, 232), (70, 140, 190), 4)
ell((634, 338, 646, 356), (220, 242, 252))

# ---------- the offending paw, frozen mid-air over the spill ----------
line([(548, 648), (664, 584)], INK, 76)
line([(548, 648), (664, 584)], ORANGE, 62)
line([(592, 622), (612, 656)], ORANGE_D, 13)
ell((640, 532, 736, 624), CREAM, INK, 7)                       # paw
for dx in (-26, 2, 30):                                        # toe beans
    ell((688 + dx - 13, 548, 688 + dx + 13, 578), (246, 168, 168), INK, 3)
ell((664, 584, 712, 622), COFFEE)                              # coffee on the paw: caught!
for cx, cy in [(688, 648), (700, 684)]:                        # drips falling from it
    poly([(cx, cy - 16), (cx - 9, cy + 8), (cx + 9, cy + 8)], COFFEE)
    ell((cx - 9, cy - 2, cx + 9, cy + 16), COFFEE)

# ---------- knocked-over mug, still steaming ----------
# handle first (behind body), sticking up
_hl = Image.new("RGBA", (170 * S, 120 * S), (0, 0, 0, 0))
_hd = ImageDraw.Draw(_hl)
_hd.ellipse([14 * S, 14 * S, 156 * S, 106 * S], outline=INK, width=24 * S)
_hd.ellipse([14 * S, 14 * S, 156 * S, 106 * S], outline=(196, 48, 52), width=13 * S)
_hl = _hl.rotate(38, expand=True, resample=Image.BICUBIC)
img.paste(_hl, sc((776, 548)), _hl)
# body lying on its side, mouth toward the spill
poly([(742, 682), (900, 664), (912, 812), (742, 826)], (220, 62, 62), INK, 7)
ell((868, 664, 944, 812), (196, 48, 52), INK, 7)               # base
ell((892, 700, 928, 776), (168, 36, 42))
ell((700, 678, 784, 830), (255, 246, 230), INK, 7)             # rim / opening
ell((716, 694, 770, 814), COFFEE)                              # coffee still inside
ell((726, 712, 752, 780), COFFEE_L)
# stream from mouth to puddle
poly([(724, 792), (756, 806), (700, 856), (652, 848)], COFFEE)
# white paw-print logo on the mug
ell((800, 736, 848, 776), (255, 240, 224))
for tx, ty in [(798, 724), (820, 712), (844, 724)]:
    ell((tx - 10, ty - 12, tx + 10, ty + 12), (255, 240, 224))
# steam curls
for x0 in (736, 788):
    pts = [(x0 + 15 * math.sin(i / 2.1), 640 - i * 8) for i in range(15)]
    line(pts, (196, 178, 160, 200), 8)

# ---------- caption: the alibi ----------
ell((300, 34, 900, 176), (255, 255, 252), INK, 6)
poly([(468, 158), (524, 158), (492, 240)], (255, 255, 252))
line([(468, 160), (492, 240)], INK, 6)
line([(524, 158), (492, 240)], INK, 6)
text((600, 82), "\u201cIt was like that", 47)
text((600, 134), "when I got here.\u201d", 47)

img = img.resize((W, H), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("entry.png written")
