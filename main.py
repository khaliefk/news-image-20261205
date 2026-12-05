#!/usr/bin/env python3
"""World news of Saturday 5 December 2026 in one 1024x1024 image.

Draws the editorial image with Pillow when it is available (supersampled
2x, then downscaled for clean text). In a standard-library-only sandbox
it copies the bundled entry.png byte for byte, so two runs always write
identical bytes.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.png")

# --- palette -------------------------------------------------------------
NAVY = (10, 17, 32)
NAVY2 = (16, 27, 48)
PANEL = (19, 32, 56)
PANEL_LINE = (52, 74, 110)
WHITE = (245, 247, 250)
GREY = (186, 200, 222)
SUBTXT = (224, 233, 246)
FACTTXT = (210, 222, 242)
RED = (228, 48, 52)
RED_DARK = (150, 24, 32)
ORANGE = (247, 147, 26)
GOLD = (245, 197, 66)
TEAL = (45, 196, 182)
SKY = (86, 156, 214)
GREEN = (88, 204, 120)

S = 2  # supersample factor
W = 1024 * S
H = 1024 * S

FONT_CANDIDATES = {
    "black": [
        "/usr/share/fonts/truetype/noto/NotoSans-Black.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ],
    "xbold": [
        "/usr/share/fonts/truetype/noto/NotoSans-ExtraBold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ],
    "bold": [
        "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ],
    "semi": [
        "/usr/share/fonts/truetype/noto/NotoSans-SemiBold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ],
    "reg": [
        "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ],
}


def _font(kind, size_px):
    from PIL import ImageFont

    for path in FONT_CANDIDATES[kind]:
        if os.path.exists(path):
            return ImageFont.truetype(path, int(size_px * S))
    return ImageFont.load_default()


def _text(draw, xy, text, kind, size, fill, anchor="la", spacing=4):
    draw.multiline_text(
        (xy[0] * S, xy[1] * S),
        text,
        font=_font(kind, size),
        fill=fill,
        anchor=anchor,
        spacing=spacing * S,
    )


def _rect(draw, box, fill=None, outline=None, width=1, radius=0):
    x0, y0, x1, y1 = [v * S for v in box]
    if radius:
        draw.rounded_rectangle(
            [x0, y0, x1, y1], radius=radius * S, fill=fill,
            outline=outline, width=width * S,
        )
    else:
        draw.rectangle([x0, y0, x1, y1], fill=fill, outline=outline,
                       width=width * S)


def _line(draw, pts, fill, width=3):
    draw.line([(x * S, y * S) for x, y in pts], fill=fill,
              width=width * S, joint="curve")


def _circle(draw, cx, cy, r, fill=None, outline=None, width=2):
    draw.ellipse(
        [(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S],
        fill=fill, outline=outline, width=width * S,
    )


def _poly(draw, pts, fill):
    draw.polygon([(x * S, y * S) for x, y in pts], fill=fill)


def _wrap(draw, text, kind, size, max_w):
    font = _font(kind, size)
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=font) <= max_w * S or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# --- icons (simple code-drawn shapes, one per panel) ---------------------

def icon_scales(draw, cx, cy, color):
    _line(draw, [(cx, cy - 26), (cx, cy + 20)], color, 5)
    _line(draw, [(cx - 30, cy - 18), (cx + 30, cy - 18)], color, 5)
    _circle(draw, cx, cy - 26, 5, fill=color)
    for sx in (-30, 30):
        _line(draw, [(cx + sx, cy - 18), (cx + sx - 12, cy + 4)], color, 3)
        _line(draw, [(cx + sx, cy - 18), (cx + sx + 12, cy + 4)], color, 3)
        draw.arc(
            [(cx + sx - 14) * S, (cy - 2) * S, (cx + sx + 14) * S,
             (cy + 14) * S], start=0, end=180, fill=color, width=4 * S)
    _line(draw, [(cx - 18, cy + 24), (cx + 18, cy + 24)], color, 6)


def icon_mountain(draw, cx, cy, color):
    _poly(draw, [(cx - 34, cy + 22), (cx - 8, cy - 24), (cx + 10, cy + 4),
                 (cx + 20, cy - 12), (cx + 36, cy + 22)], color)
    _poly(draw, [(cx - 14, cy - 13), (cx - 8, cy - 24), (cx - 2, cy - 13)],
          WHITE)


def icon_bubbles(draw, cx, cy, color):
    _rect(draw, (cx - 34, cy - 24, cx + 8, cy + 6), fill=color, radius=8)
    _poly(draw, [(cx - 20, cy + 6), (cx - 24, cy + 20), (cx - 4, cy + 6)],
          color)
    _rect(draw, (cx - 4, cy - 4, cx + 34, cy + 24), outline=color,
          width=4, radius=8)
    _poly(draw, [(cx + 12, cy + 24), (cx + 18, cy + 34), (cx + 26, cy + 24)],
          color)


def icon_peaks(draw, cx, cy, color):
    _poly(draw, [(cx - 36, cy + 24), (cx - 14, cy - 22), (cx + 4, cy + 24)],
          color)
    _poly(draw, [(cx - 4, cy + 24), (cx + 16, cy - 14), (cx + 36, cy + 24)],
          SKY)
    _poly(draw, [(cx - 20, cy - 9), (cx - 14, cy - 22), (cx - 8, cy - 9)],
          WHITE)


def icon_sun(draw, cx, cy, color):
    _circle(draw, cx, cy, 15, fill=color)
    for dx, dy in [(0, -26), (0, 26), (-26, 0), (26, 0), (-19, -19),
                   (19, -19), (-19, 19), (19, 19)]:
        _line(draw, [(cx + dx * 0.72, cy + dy * 0.72), (cx + dx, cy + dy)],
              color, 5)
    _rect(draw, (cx + 18, cy - 28, cx + 26, cy + 16), outline=RED, width=3,
          radius=4)
    _circle(draw, cx + 22, cy + 22, 7, fill=RED)


def draw_lead_chart(draw, x0, y0, x1, y1):
    """Crashing market chart with a bitcoin coin."""
    _rect(draw, (x0, y0, x1, y1), fill=(8, 13, 24), outline=PANEL_LINE,
          width=2, radius=10)
    # gridlines
    for i in range(1, 4):
        gy = y0 + (y1 - y0) * i / 4
        _line(draw, [(x0 + 14, gy), (x1 - 14, gy)], (30, 44, 70), 1)
    # price path: long slide, then the break below 50k
    pts = [
        (x0 + 22, y0 + 46), (x0 + 62, y0 + 58), (x0 + 96, y0 + 44),
        (x0 + 132, y0 + 74), (x0 + 166, y0 + 68), (x0 + 200, y0 + 96),
        (x0 + 236, y0 + 90), (x0 + 272, y0 + 124), (x0 + 308, y0 + 150),
        (x0 + 344, y0 + 196),
    ]
    area = pts + [(x0 + 344, y1 - 44), (x0 + 22, y1 - 44)]
    _poly(draw, area, (66, 20, 26))
    _line(draw, pts, RED, 7)
    # 50k threshold
    ty = y0 + 138
    for gx in range(int(x0 + 16), int(x1 - 20), 16):
        _line(draw, [(gx, ty), (gx + 9, ty)], GOLD, 3)
    _text(draw, (x1 - 18, ty - 26), "$50K LINE", "bold", 17, GOLD,
          anchor="ra")
    # coin
    cx, cy, r = x0 + 66, y0 + 150, 40
    _circle(draw, cx, cy, r, fill=ORANGE)
    _circle(draw, cx, cy, r - 7, outline=(255, 214, 150), width=3)
    _text(draw, (cx, cy - 26), "B", "black", 52, WHITE, anchor="ma")
    # labels
    _text(draw, (x1 - 18, y1 - 78), "$48,239", "black", 44, WHITE,
          anchor="ra")
    _text(draw, (x1 - 18, y1 - 30), "BITCOIN FRI EVENING", "semi", 17,
          GREY, anchor="ra")
    _text(draw, (x0 + 22, y0 + 12), "BTC / USD", "bold", 16, GREY)


PANELS = [
    {
        "tag": "AMERICAS", "color": SKY, "icon": icon_scales,
        "head": "BOLTON JAILED",
        "sub": "Ex-Trump adviser gets 6 months in prison",
        "fact": "$2.25M fine for classified notes",
    },
    {
        "tag": "ASIA", "color": ORANGE, "icon": icon_mountain,
        "head": "MINE HOSTAGES",
        "sub": "Militants seize Reko Diq mine camp, Pakistan",
        "fact": "Foreign workers among hostages",
    },
    {
        "tag": "MIDDLE EAST", "color": TEAL, "icon": icon_bubbles,
        "head": "IRAN OPENS UP",
        "sub": "Tehran says it is ready for dialogue with the US",
        "fact": "Pakistan offers Islamabad talks",
    },
    {
        "tag": "EUROPE", "color": GOLD, "icon": icon_peaks,
        "head": "LAGARDE LEADS DAVOS",
        "sub": "ECB chief Christine Lagarde elected World Economic Forum chair",
        "fact": "Starts in March, succeeding founder Klaus Schwab",
    },
    {
        "tag": "CLIMATE", "color": RED, "icon": icon_sun,
        "head": "HEATWAVE EASES",
        "sub": "Sydney cools to 28°C Saturday after Friday's 41.7°C peak",
        "fact": "West still 35°C · Thu records: 41.38 GW demand, 30.28 GW renewables",
    },
]


def draw_panel(draw, x, y, w, h, panel):
    _rect(draw, (x, y, x + w, y + h), fill=PANEL, outline=PANEL_LINE,
          width=2, radius=10)
    _rect(draw, (x, y, x + w, y + 8), fill=panel["color"], radius=4)
    _text(draw, (x + 16, y + 14), panel["tag"], "black", 18,
          panel["color"])
    panel["icon"](draw, x + w - 40, y + 30, panel["color"])
    head_lines = _wrap(draw, panel["head"], "black", 31, w - 32)
    hy = y + 54
    for ln in head_lines[:2]:
        _text(draw, (x + 16, hy), ln, "black", 31, WHITE)
        hy += 35
    sub_lines = _wrap(draw, panel["sub"], "semi", 21, w - 32)
    sy = hy + 6
    for ln in sub_lines[:2]:
        _text(draw, (x + 16, sy), ln, "semi", 21, SUBTXT)
        sy += 25
    fact_lines = _wrap(draw, panel["fact"], "semi", 20, w - 32)
    fy = sy + 6
    for ln in fact_lines[:2]:
        _text(draw, (x + 16, fy), ln, "semi", 20, FACTTXT)
        fy += 24


def render():
    from PIL import Image, ImageDraw

    img = Image.new("RGB", (W, H), NAVY)
    draw = ImageDraw.Draw(img)

    # faint world-dot backdrop in the lead band
    for gx in range(24, 1024, 36):
        for gy in range(128, 500, 36):
            _circle(draw, gx, gy, 1.6, fill=(22, 35, 58))

    # masthead
    _text(draw, (36, 26), "SATURDAY 5 DECEMBER 2026", "black", 56, WHITE)
    _rect(draw, (36, 96, 988, 104), fill=RED)
    _text(draw, (36, 112), "THE WORLD'S NEWS IN ONE IMAGE", "bold", 19,
          GREY)
    _text(draw, (988, 112), "7 STORIES · WORLDWIDE", "bold", 19, GREY,
          anchor="ra")

    # lead story
    _rect(draw, (36, 148, 216, 182), fill=RED, radius=6)
    _text(draw, (126, 154), "GLOBAL MARKETS", "black", 19, WHITE,
          anchor="ma")
    _text(draw, (34, 184), "MARKETS", "black", 72, WHITE)
    _text(draw, (34, 260), "SLIDE ON", "black", 72, WHITE)
    _text(draw, (34, 336), "AI FEAR", "black", 72, WHITE)
    _text(draw, (36, 418),
          "Bitcoin below $50,000, first time since 2024", "semi",
          23, SUBTXT)
    draw_lead_chart(draw, 576, 148, 988, 402)
    chips = [("NVIDIA -7.8%", RED), ("NASDAQ -2.4%", RED),
             ("US JOBS -6,000", GOLD)]
    chip_font = _font("black", 15)
    widths = [draw.textlength(lbl, font=chip_font) / S + 22
              for lbl, _ in chips]
    gapc = (412 - sum(widths)) / 2
    cx = 576
    for (label, color), wch in zip(chips, widths):
        _rect(draw, (cx, 408, cx + wch, 452), fill=(8, 13, 24),
              outline=color, width=2, radius=8)
        _text(draw, (cx + wch / 2, 422), label, "black", 15, color,
              anchor="ma")
        cx += wch + gapc
    _text(draw, (36, 460),
          "Crypto fell after NSA encryption warning · AI stocks fell "
          "on OpenAI revenue miss", "semi", 20, SUBTXT)
    _text(draw, (36, 483),
          "Nvidia slid on delayed 10-Q filing · Weak US jobs · Fed "
          "decides Dec 9", "semi", 20, SUBTXT)

    # panels: 3 + 2 grid
    grid_y, ph, gap = 514, 200, 14
    pw3 = (988 - 36 - 2 * gap) / 3
    for i in range(3):
        draw_panel(draw, 36 + i * (pw3 + gap), grid_y, pw3, ph, PANELS[i])
    pw2 = (988 - 36 - gap) / 2
    for i in range(2):
        draw_panel(draw, 36 + i * (pw2 + gap), grid_y + ph + gap, pw2, ph,
                   PANELS[3 + i])

    # ticker
    ty = grid_y + 2 * ph + gap + 12
    _rect(draw, (36, ty, 988, ty + 46), fill=RED_DARK, radius=8)
    _text(draw, (52, ty + 10),
          "CHESS: SINDAROV LEADS GUKESH 5.5-3.5, TWO POINTS FROM THE "
          "WORLD TITLE", "black", 21, WHITE)
    _text(draw, (36, ty + 56),
          "Sources: Reuters · WSJ · CNN · XTB · RenewEconomy · "
          "Weather.com · Chess.com", "semi", 18, SUBTXT)
    _text(draw, (988, ty + 56), "5 DEC 2026", "bold", 18, SUBTXT,
          anchor="ra")

    img = img.resize((1024, 1024), Image.LANCZOS)
    os.makedirs(OUT_DIR, exist_ok=True)
    img.save(OUT_PATH, format="PNG", compress_level=9)


def main():
    try:
        import PIL  # noqa: F401
    except ImportError:
        os.makedirs(OUT_DIR, exist_ok=True)
        shutil.copyfile(os.path.join(HERE, "entry.png"), OUT_PATH)
        return 0
    render()
    return 0


if __name__ == "__main__":
    sys.exit(main())
