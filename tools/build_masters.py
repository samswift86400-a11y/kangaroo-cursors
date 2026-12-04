"""
把袋鼠角色层与各光标符号合成为 1024px 透明底母版 PNG，输出到 cursor_assets/masters/。
符号为 Pillow 矢量绘制；角色层来自 _kangaroo.png（原创黄色胖袋鼠）。
布局：角色贴右下，符号集中在左半区，互不遮挡脸部。
"""
import os
import math
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MASTER_DIR = os.path.join(ROOT, "cursor_assets", "masters")
CANVAS = 1024

GREY = (43, 47, 54, 255)
WHITE = (255, 255, 255, 255)
BLUE = (41, 182, 246, 255)
RED = (229, 57, 53, 255)
DARK = (35, 38, 45, 255)


def load_roo():
    return Image.open(os.path.join(MASTER_DIR, "_kangaroo.png")).convert("RGBA")


def new_canvas():
    return Image.new("RGBA", (CANVAS, CANVAS), (0, 0, 0, 0))


def paste_roo(canvas, scale=0.50, dx=-6, dy=12):
    roo = load_roo()
    w = int(roo.width * scale)
    h = int(roo.height * scale)
    roo = roo.resize((w, h), Image.LANCZOS)
    x = CANVAS - w + dx
    y = CANVAS - h + dy
    canvas.alpha_composite(roo, (x, y))


def font(size):
    for p in [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


# ---------- 图元 ----------

def arrow_poly(d, box, fill=GREY, outline=WHITE, ow=14):
    x0, y0, x1, y1 = box
    pts = [
        (x0, y0), (x1, y1 - (y1 - y0) * 0.28),
        (x1 - (x1 - x0) * 0.22, y1 - (y1 - y0) * 0.22),
        (x1 - (x1 - x0) * 0.10, y1),
        (x1 - (x1 - x0) * 0.34, y1 - (y1 - y0) * 0.10),
        (x0, y0 + (y1 - y0) * 0.30),
    ]
    d.polygon(pts, fill=fill)
    d.line(pts + [pts[0]], fill=outline, width=ow, joint="curve")


def ibeam(d, cx, cy, w=64, h=400):
    d.rectangle([cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2], fill=GREY)
    d.rectangle([cx - w, cy - h // 2, cx + w, cy - h // 2 + 24], fill=GREY)
    d.rectangle([cx - w, cy + h // 2 - 24, cx + w, cy + h // 2], fill=GREY)


def double_arrow_v(d, cx, cy, h=340, w=110):
    d.line([cx, cy - h // 2, cx, cy + h // 2], fill=GREY, width=24)
    d.polygon([(cx, cy - h // 2 - 28), (cx - w // 2, cy - h // 2 + 18), (cx + w // 2, cy - h // 2 + 18)], fill=GREY)
    d.polygon([(cx, cy + h // 2 + 28), (cx - w // 2, cy + h // 2 - 18), (cx + w // 2, cy + h // 2 - 18)], fill=GREY)


def double_arrow_h(d, cx, cy, w=340, h=110):
    d.line([cx - w // 2, cy, cx + w // 2, cy], fill=GREY, width=24)
    d.polygon([(cx - w // 2 - 28, cy), (cx - w // 2 + 18, cy - h // 2), (cx - w // 2 + 18, cy + h // 2)], fill=GREY)
    d.polygon([(cx + w // 2 + 28, cy), (cx + w // 2 - 18, cy - h // 2), (cx + w // 2 - 18, cy + h // 2)], fill=GREY)


def double_arrow_diag(d, cx, cy, length=340, flip=False):
    ang = math.pi / 4
    dx = math.cos(ang) * length / 2
    dy = math.sin(ang) * length / 2
    if flip:
        dy = -dy
    d.line([cx - dx, cy - dy, cx + dx, cy + dy], fill=GREY, width=24)
    for sx, sy in [(cx - dx, cy - dy), (cx + dx, cy + dy)]:
        d.polygon([(sx, sy), (sx + 38, sy - 28), (sx + 28, sy + 38)], fill=GREY)


def question(d, cx, cy):
    d.text((cx, cy), "?", font=font(190), fill=GREY, anchor="mm")


def no_sign(d, cx, cy, r=140):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=RED, width=32)
    d.line([cx - r * 0.62, cy - r * 0.62, cx + r * 0.62, cy + r * 0.62], fill=RED, width=32)


def crosshair(d, cx, cy, r=140):
    d.line([cx - r, cy, cx + r, cy], fill=GREY, width=16)
    d.line([cx, cy - r, cx, cy + r], fill=GREY, width=16)
    d.ellipse([cx - 24, cy - 24, cx + 24, cy + 24], outline=GREY, width=14)


def pencil(d, x, y, length=340):
    d.polygon([(x, y), (x + 56, y), (x + 56, y + length), (x, y + length)], fill=(255, 193, 7, 255))
    d.polygon([(x, y + length), (x + 56, y + length), (x + 28, y + length + 64)], fill=(230, 180, 150, 255))
    d.polygon([(x + 16, y + length + 64), (x + 40, y + length + 64), (x + 28, y + length + 86)], fill=DARK)


def pin(d, cx, cy, r=110):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=WHITE, width=10)
    d.polygon([(cx, cy + r), (cx - r * 0.5, cy + r * 0.4), (cx + r * 0.5, cy + r * 0.4)], fill=RED)
    d.ellipse([cx - r * 0.35, cy - r * 0.35, cx + r * 0.35, cy + r * 0.35], fill=WHITE)


def person(d, cx, cy, s=1.0):
    head = int(46 * s)
    d.ellipse([cx - head, cy - head * 2, cx + head, cy], fill=GREY)
    d.rounded_rectangle([cx - 64 * s, cy, cx + 64 * s, cy + 140 * s], radius=36, fill=GREY)


def ring_clock(d, cx, cy, r=170, hands=True):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=BLUE, width=40)
    if hands:
        d.line([cx, cy, cx + r * 0.5, cy - r * 0.45], fill=DARK, width=16)
        d.line([cx, cy, cx + r * 0.55, cy], fill=DARK, width=16)
        d.ellipse([cx - 24, cy - 24, cx + 24, cy + 24], fill=DARK)


# ---------- 状态合成 ----------

def save(master, name):
    master.save(os.path.join(MASTER_DIR, f"{name}.png"))


def _blank():
    c = new_canvas()
    paste_roo(c)
    return c, ImageDraw.Draw(c)


def build_normal():
    c, d = _blank()
    arrow_poly(d, (50, 70, 450, 470))
    save(c, "normal_select")


def build_text():
    c, d = _blank()
    ibeam(d, 260, 500)
    save(c, "text_select")


def build_link():
    c, d = _blank()
    arrow_poly(d, (50, 70, 400, 400))
    save(c, "link_select")


def build_working():
    c, d = _blank()
    ring_clock(d, 260, 490, r=160, hands=False)
    save(c, "working_in_background")


def build_vertical():
    c, d = _blank()
    double_arrow_v(d, 260, 500)
    save(c, "vertical_resize")


def build_horizontal():
    c, d = _blank()
    double_arrow_h(d, 260, 500)
    save(c, "horizontal_resize")


def build_diag_nwse():
    c, d = _blank()
    double_arrow_diag(d, 260, 500, flip=False)
    save(c, "diagonal_resize_nwse")


def build_diag_nesw():
    c, d = _blank()
    double_arrow_diag(d, 260, 500, flip=True)
    save(c, "diagonal_resize_nesw")


def build_move():
    c, d = _blank()
    d.ellipse([200, 430, 320, 550], outline=GREY, width=20)
    double_arrow_h(d, 260, 500, w=280, h=90)
    double_arrow_v(d, 260, 500, h=280, w=90)
    save(c, "move")


def build_help():
    c, d = _blank()
    arrow_poly(d, (50, 70, 380, 380))
    question(d, 260, 630)
    save(c, "help_select")


def build_unavailable():
    c, d = _blank()
    no_sign(d, 260, 500)
    save(c, "unavailable")


def build_busy():
    c, d = _blank()
    ring_clock(d, 260, 490, r=170, hands=True)
    save(c, "busy")


def build_alternate():
    c, d = _blank()
    d.polygon([(260, 90), (170, 240), (235, 240), (235, 350), (285, 350), (285, 240), (350, 240)], fill=GREY)
    save(c, "alternate_select")


def build_precision():
    c, d = _blank()
    crosshair(d, 260, 500)
    save(c, "precision_select")


def build_handwriting():
    c, d = _blank()
    pencil(d, 220, 180, length=320)
    save(c, "handwriting")


def build_location():
    c, d = _blank()
    pin(d, 260, 410)
    save(c, "location_select")


def build_person():
    c, d = _blank()
    person(d, 260, 450, s=1.05)
    save(c, "person_select")


BUILDERS = [
    build_normal, build_text, build_link, build_working, build_vertical,
    build_horizontal, build_diag_nwse, build_diag_nesw, build_move, build_help,
    build_unavailable, build_busy, build_alternate, build_precision,
    build_handwriting, build_location, build_person,
]

if __name__ == "__main__":
    for b in BUILDERS:
        b()
    print("masters built:", len(BUILDERS))
