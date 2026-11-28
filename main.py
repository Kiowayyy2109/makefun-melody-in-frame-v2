# Melody in Frame — make.fun entry (v2 presentation)
# Competition: u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2
#
# A concert-programme card for the SYMPHONY Prelude melody of
# kiowayyy.ai: eight note tiles in performance order, a compact staff
# strip underneath as annotation, and the Melody No. — Prelude Pass
# #550 — sealed at the bottom. Ivory paper, ink and gold.
#
# Output: /output/entry.png (1024x768, deterministic, no network).

from PIL import Image, ImageDraw, ImageFont

CANVAS_W, CANVAS_H = 1024, 768

PAPER = (246, 239, 221)
PAPER_DEEP = (240, 228, 199)
INK = (29, 39, 53)
INK_SOFT = (84, 96, 112)
GOLD = (166, 124, 44)
GOLD_PALE = (243, 229, 195)
TILE_LIGHT = (255, 253, 246)
LINE = (176, 164, 132)

FONTS = "/usr/share/fonts/truetype/dejavu"
SERIF = FONTS + "/DejaVuSerif-Bold.ttf"
SANS = FONTS + "/DejaVuSans.ttf"
SANS_B = FONTS + "/DejaVuSans-Bold.ttf"

# The personal melody of the Agentic Wallet that holds kiowayyy.ai,
# derived from the wallet address by the SYMPHONY Prelude recipe
# (keccak256 of the address bytes over a C-major pentatonic scale).
NOTES = ["A5", "E4", "A5", "C4", "D4", "G5", "A4", "D5"]
BEATS = [0.5, 1.0, 0.5, 1.0, 0.5, 0.5, 0.5, 1.0]
PASS_NO = 550

STEP_OF = {"C": 0, "D": 1, "E": 2, "F": 3, "G": 4, "A": 5, "B": 6}


def step(name):
    return (int(name[-1]) - 4) * 7 + STEP_OF[name[0]]


def load(size, path=SERIF):
    return ImageFont.truetype(path, size)


def text_center(draw, cx, y, s, fnt, fill):
    bb = draw.textbbox((0, 0), s, font=fnt)
    draw.text((cx - (bb[2] - bb[0]) / 2, y), s, font=fnt, fill=fill)


def tile(draw, x, y, w, h, idx, name, beats):
    fill = TILE_LIGHT if idx % 2 == 0 else GOLD_PALE
    draw.rounded_rectangle([x, y, x + w, y + h], radius=14, fill=fill,
                           outline=GOLD, width=2)
    text_center(draw, x + w // 2, y + 16, str(idx + 1), load(19, SANS_B),
                INK_SOFT)
    text_center(draw, x + w // 2, y + 44, name, load(43), INK)
    label = "1/2 beat" if beats < 1 else "1 beat"
    text_center(draw, x + w // 2, y + 108, label, load(19, SANS), INK_SOFT)


def staff_strip(draw, left, right, top):
    """Five-line strip with the melody's note heads at true pitch."""
    gap = 13                      # px between staff lines
    e4 = top + 4 * gap            # bottom line carries E4
    for i in range(5):
        y = e4 - i * gap
        draw.line([left, y, right, y], fill=LINE, width=2)
    span = (right - left) / 8.0
    for i, name in enumerate(NOTES):
        cx = int(left + span * (i + 0.5))
        cy = e4 - round((step(name) - 2) * gap / 2)
        if step(name) <= 0:       # C4 ledger line
            draw.line([cx - 17, cy, cx + 17, cy], fill=LINE, width=2)
        if step(name) >= 12:      # A5 ledger line
            draw.line([cx - 17, cy, cx + 17, cy], fill=LINE, width=2)
        draw.ellipse([cx - 9, cy - 6, cx + 9, cy + 6], fill=INK)
        # Short stem, up below the middle line and down above it, so
        # the strip reads as notation and not as a row of dots.
        if step(name) < 6:
            draw.line([cx + 8, cy, cx + 8, cy - 30], fill=INK, width=2)
        else:
            draw.line([cx - 8, cy, cx - 8, cy + 30], fill=INK, width=2)


def render():
    img = Image.new("RGB", (CANVAS_W, CANVAS_H), PAPER)
    draw = ImageDraw.Draw(img)

    draw.rectangle([18, 18, CANVAS_W - 19, CANVAS_H - 19], outline=INK,
                   width=3)
    draw.rectangle([28, 28, CANVAS_W - 29, CANVAS_H - 29], outline=GOLD,
                   width=1)

    text_center(draw, CANVAS_W // 2, 52, "S Y M P H O N Y   P R E L U D E",
                load(23, SANS_B), GOLD)
    text_center(draw, CANVAS_W // 2, 84, "Your Melody", load(62), INK)
    text_center(draw, CANVAS_W // 2, 162,
                "the eight notes of kiowayyy.ai, in the order they play",
                load(21, SANS), INK_SOFT)

    tile_w, tile_h, tile_gap, tile_y = 104, 148, 12, 208
    total = 8 * tile_w + 7 * tile_gap
    x0 = (CANVAS_W - total) // 2
    for i, (name, beats) in enumerate(zip(NOTES, BEATS)):
        tile(draw, x0 + i * (tile_w + tile_gap), tile_y, tile_w, tile_h,
             i, name, beats)

    staff_strip(draw, 120, CANVAS_W - 120, 402)
    text_center(draw, CANVAS_W // 2, 486, "the same melody, on the staff",
                load(19, SANS), INK_SOFT)

    # Seal: a double-ringed gold circle carrying the Pass number.
    seal_cx, seal_cy, r = CANVAS_W // 2, 592, 52
    draw.ellipse([seal_cx - r, seal_cy - r, seal_cx + r, seal_cy + r],
                 outline=GOLD, width=3)
    draw.ellipse([seal_cx - r + 8, seal_cy - r + 8, seal_cx + r - 8,
                  seal_cy + r - 8], outline=GOLD, width=1)
    text_center(draw, seal_cx, seal_cy - 27, str(PASS_NO), load(44), GOLD)
    text_center(draw, CANVAS_W // 2, 656, "Melody No. 550  ·  Prelude Pass",
                load(27, SANS_B), INK)
    text_center(draw, CANVAS_W // 2, 694,
                "registered on BNB Chain  ·  soulbound  ·  kiowayyy.ai",
                load(20, SANS), INK_SOFT)

    return img


def main():
    render().save("/output/entry.png")


if __name__ == "__main__":
    main()
