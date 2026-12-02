"""Draws the kitten for the Cutest Kitten Picture Showdown entry.

Flat kawaii style with Pillow: a tiny cream kitten peeking out of a
woven basket, huge glossy eyes looking up at a butterfly, blush,
whiskers, paws on the basket rim, and a small "meow!" speech bubble.
Rendered once and committed as entry.png; main.py ships it.
Deterministic: fixed shapes, no randomness.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (255, 236, 224)          # warm peach
GLOW = (255, 249, 226)        # soft sun glow behind the kitten
CREAM = (255, 214, 165)       # kitten fur
CREAM_DARK = (242, 178, 112)  # fur shading / stripes
PINK = (255, 150, 168)
PINK_DEEP = (240, 98, 120)
BROWN = (74, 44, 32)
WHITE = (255, 255, 255)
BASKET = (196, 141, 84)
BASKET_DARK = (160, 108, 58)
BASKET_LIGHT = (222, 172, 112)
LEAF = (139, 195, 122)
BUTTERFLY = (255, 183, 77)


def heart(d, cx, cy, s, color):
    """Small heart centred at (cx, cy), size s."""
    d.ellipse([cx - s, cy - s * 0.7, cx, cy + s * 0.35], fill=color)
    d.ellipse([cx, cy - s * 0.7, cx + s, cy + s * 0.35], fill=color)
    d.polygon([(cx - s * 0.95, cy - s * 0.05), (cx + s * 0.95, cy - s * 0.05),
               (cx, cy + s * 1.05)], fill=color)


def flower(d, cx, cy, r, petal, center):
    for ang in range(0, 360, 72):
        import math
        dx = int(1.15 * r * math.cos(math.radians(ang)))
        dy = int(1.15 * r * math.sin(math.radians(ang)))
        d.ellipse([cx + dx - r * 0.62, cy + dy - r * 0.62,
                   cx + dx + r * 0.62, cy + dy + r * 0.62], fill=petal)
    d.ellipse([cx - r * 0.55, cy - r * 0.55, cx + r * 0.55, cy + r * 0.55],
              fill=center)


def main() -> None:
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Soft sun glow behind the kitten
    d.ellipse([212, 120, 812, 720], fill=GLOW)

    # Scattered dots, hearts and flowers in the background
    for x, y, r in [(110, 120, 10), (905, 95, 12), (955, 430, 9), (65, 480, 11),
                    (150, 900, 9), (905, 880, 11), (300, 70, 8), (60, 250, 7),
                    (965, 700, 8), (130, 640, 8), (700, 960, 9), (830, 60, 7)]:
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 214, 222))
    heart(d, 920, 300, 16, PINK)
    heart(d, 95, 780, 13, PINK)
    flower(d, 120, 350, 13, WHITE, (255, 205, 92))
    flower(d, 905, 600, 12, WHITE, (255, 205, 92))

    # ---- Butterfly (top right, what the kitten is looking at) ----
    bx, by = 878, 152
    d.line([bx, by - 18, bx - 8, by - 34], fill=BROWN, width=4)
    d.line([bx, by - 18, bx + 8, by - 34], fill=BROWN, width=4)
    d.ellipse([bx - 22, by - 42, bx + 22, by + 8], fill=BUTTERFLY)   # left wing
    d.ellipse([bx - 22, by + 2, bx + 22, by + 46], fill=(255, 205, 120))
    d.ellipse([bx - 66, by - 30, bx - 14, by + 16], fill=(255, 140, 110))  # right wing
    d.ellipse([bx - 66, by + 10, bx - 14, by + 48], fill=(255, 170, 130))
    d.ellipse([bx - 7, by - 22, bx + 7, by + 30], fill=BROWN)         # body

    # ---- "meow!" speech bubble (top left) ----
    bub_x0, bub_y0, bub_x1, bub_y1 = 60, 95, 270, 180
    d.rounded_rectangle([bub_x0, bub_y0, bub_x1, bub_y1], 32, fill=WHITE,
                        outline=PINK, width=5)
    d.polygon([(195, bub_y1 - 6), (225, bub_y1 + 38), (245, bub_y1 - 6)],
              fill=WHITE, outline=PINK)
    font = ImageFont.truetype(
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 36)
    d.text((92, 121), "meow!", fill=PINK_DEEP, font=font)

    cx, cy = 512, 470  # kitten head centre

    # ---- Basket (behind the kitten's body, in front of the glow) ----
    # Body of the kitten tucked inside: a soft cream mound above the rim
    d.ellipse([cx - 235, cy + 130, cx + 235, cy + 330], fill=CREAM)
    # Basket: trapezoid with rounded bottom
    d.polygon([(cx - 330, cy + 235), (cx + 330, cy + 235),
               (cx + 285, cy + 470), (cx - 285, cy + 470)], fill=BASKET)
    d.rounded_rectangle([cx - 330, cy + 225, cx + 330, cy + 275], 24,
                        fill=BASKET_LIGHT)
    # Weave: horizontal bands + vertical strands
    for y in (cy + 300, cy + 355, cy + 410):
        d.line([cx - 315, y, cx + 315, y], fill=BASKET_DARK, width=7)
    for x in range(cx - 280, cx + 281, 56):
        d.line([x, cy + 278, x, cy + 462], fill=BASKET_DARK, width=6)
    # Little flower tucked on the basket rim
    flower(d, cx + 268, cy + 250, 15, PINK, (255, 205, 92))
    d.line([cx + 268, cy + 262, cx + 268, cy + 292], fill=LEAF, width=6)

    # ---- Ball of yarn at the basket's left foot ----
    yx, yy = 148, 858
    d.ellipse([yx - 58, yy - 58, yx + 58, yy + 58], fill=PINK)
    d.arc([yx - 58, yy - 58, yx + 58, yy + 58], start=200, end=340,
          fill=PINK_DEEP, width=6)
    d.arc([yx - 44, yy - 44, yx + 44, yy + 44], start=20, end=160,
          fill=PINK_DEEP, width=6)
    d.arc([yx - 30, yy - 58, yx + 30, yy + 58], start=250, end=60,
          fill=PINK_DEEP, width=6)
    # loose yarn strand curling up to the basket
    d.arc([yx + 10, yy - 130, yx + 150, yy + 10], start=200, end=330,
          fill=PINK_DEEP, width=6)

    # ---- Ears (slightly floppy kitten ears) ----
    d.polygon([(cx - 285, cy - 180), (cx - 225, cy - 405), (cx - 60, cy - 290)],
              fill=CREAM)
    d.polygon([(cx + 285, cy - 180), (cx + 225, cy - 405), (cx + 60, cy - 290)],
              fill=CREAM)
    d.polygon([(cx - 245, cy - 205), (cx - 218, cy - 345), (cx - 112, cy - 275)],
              fill=PINK)
    d.polygon([(cx + 245, cy - 205), (cx + 218, cy - 345), (cx + 112, cy - 275)],
              fill=PINK)

    # ---- Head ----
    d.ellipse([cx - 300, cy - 280, cx + 300, cy + 280], fill=CREAM)

    # Forehead stripes
    for dx in (-65, 0, 65):
        d.rounded_rectangle([cx + dx - 15, cy - 272, cx + dx + 15, cy - 195],
                            14, fill=CREAM_DARK)

    # Eyes: huge, glossy, gazing up toward the butterfly
    for dx in (-128, 128):
        d.ellipse([cx + dx - 58, cy - 62, cx + dx + 58, cy + 100], fill=BROWN)
        d.ellipse([cx + dx - 26, cy - 34, cx + dx + 14, cy + 8], fill=WHITE)
        d.ellipse([cx + dx + 10, cy + 36, cx + dx + 34, cy + 62], fill=WHITE)
        # tiny upper sparkle
        d.ellipse([cx + dx - 42, cy - 52, cx + dx - 24, cy - 34], fill=WHITE)

    # Blush
    for dx in (-208, 208):
        d.ellipse([cx + dx - 52, cy + 58, cx + dx + 52, cy + 110], fill=PINK)

    # Nose and happy open mouth
    d.polygon([(cx - 24, cy + 72), (cx + 24, cy + 72), (cx, cy + 100)],
              fill=PINK_DEEP)
    d.arc([cx - 48, cy + 88, cx, cy + 140], start=20, end=160, fill=BROWN, width=7)
    d.arc([cx, cy + 88, cx + 48, cy + 140], start=20, end=160, fill=BROWN, width=7)
    d.ellipse([cx - 22, cy + 118, cx + 22, cy + 148], fill=(255, 120, 130))

    # Whiskers
    for dy, tilt in ((-5, -14), (28, 0), (61, 14)):
        d.line([cx - 190, cy + 82 + dy, cx - 350, cy + 82 + dy + tilt],
               fill=BROWN, width=6)
        d.line([cx + 190, cy + 82 + dy, cx + 350, cy + 82 + dy - tilt],
               fill=BROWN, width=6)

    # ---- Paws on the basket rim ----
    for dx in (-140, 140):
        d.ellipse([cx + dx - 76, cy + 218, cx + dx + 76, cy + 300], fill=CREAM)
        d.line([cx + dx - 24, cy + 240, cx + dx - 24, cy + 276],
               fill=CREAM_DARK, width=7)
        d.line([cx + dx + 24, cy + 240, cx + dx + 24, cy + 276],
               fill=CREAM_DARK, width=7)

    # Little heart floating above the kitten's head, between the ears
    heart(d, cx, cy - 325, 22, PINK_DEEP)

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
