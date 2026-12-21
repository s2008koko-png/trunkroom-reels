"""Reel 24: 転勤（全部は持っていけない・でも捨てたくない荷物は、戻る日まで預ける）."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
SOFT = (255, 226, 190)
NAVY2 = (34, 56, 94)
LINE = (60, 84, 124)


def pin(d, cx, cy, s, col, dot):
    d.ellipse((cx - s, cy - s * 1.6, cx + s, cy + s * 0.4), fill=col)
    d.polygon([(cx - s * 0.8, cy), (cx + s * 0.8, cy), (cx, cy + s * 1.5)], fill=col)
    d.ellipse((cx - s * 0.38, cy - s * 0.98, cx + s * 0.38, cy - s * 0.22), fill=dot)


def s1(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "急な転勤。", 360, 150, ORANGE, t, 0.0)
    text(img, "荷物、", 560, 130, WHITE, t, 0.3)
    text(img, "どうする？", 730, 140, WHITE, t, 0.5)
    # two pins joined by a dotted arc, a small box travelling along it
    ax, bx, by = 210, 870, 1400
    p = prog(t, 0.8, 0.4)
    if p > 0:
        d.line((90, by + 70, 990, by + 70), fill=LINE, width=8)
        pin(d, ax, by - 20, 54, CREAM, NAVY)
    n = 15
    q = prog(t, 1.1, 1.2)
    for i in range(1, int(n * q) + 1):
        u = i / (n + 1)
        x = ax + (bx - ax) * u
        y = by - 120 - 330 * math.sin(math.pi * u)
        d.ellipse((x - 11, y - 11, x + 11, y + 11), fill=SOFT)
    p2 = prog(t, 2.2, 0.4)
    if p2 > 0:
        pin(d, bx, by - 20 - int((1 - p2) * 200), 54, ORANGE, WHITE)
    return img


def sofa(d, x, y):
    d.rounded_rectangle((x, y, x + 400, y + 150), radius=36, fill=ORANGE)
    d.rounded_rectangle((x - 30, y + 80, x + 430, y + 230), radius=36, fill=(236, 120, 20))
    d.rounded_rectangle((x - 50, y + 50, x + 30, y + 230), radius=30, fill=ORANGE)
    d.rounded_rectangle((x + 370, y + 50, x + 450, y + 230), radius=30, fill=ORANGE)
    d.rectangle((x, y + 230, x + 26, y + 262), fill=NAVY)
    d.rectangle((x + 374, y + 230, x + 400, y + 262), fill=NAVY)


def shelf(d, x, y):
    d.rounded_rectangle((x, y, x + 250, y + 470), radius=12, fill=BOX, outline=BOXD, width=8)
    cols = [NAVY, ORANGE, NAVY2, BOXD, ORANGE, NAVY]
    for r in range(3):
        yy = y + 20 + r * 150
        d.rectangle((x + 16, yy, x + 234, yy + 124), fill=CREAM)
        for k in range(5):
            h = 96 + (k * 31 + r * 17) % 26
            d.rectangle((x + 28 + k * 40, yy + 124 - h, x + 60 + k * 40, yy + 124), fill=cols[(k + r) % 6])


def lamp(d, x, y):
    d.polygon([(x - 70, y + 130), (x + 70, y + 130), (x + 40, y), (x - 40, y)], fill=NAVY)
    d.rectangle((x - 7, y + 130, x + 7, y + 440), fill=NAVY2)
    d.rounded_rectangle((x - 60, y + 440, x + 60, y + 462), radius=10, fill=NAVY2)


def s2(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    text(img, "全部は", 330, 110, NAVY, t, 0.0)
    text(img, "持っていけない", 480, 124, NAVY, t, 0.2)
    text(img, "でも、捨てたくない", 680, 100, ORANGE, t, 1.3)
    d.rectangle((0, 1462, W, 1480), fill=NAVY)
    items = [(0.5, lambda o: shelf(d, 90, 992 + o)), (0.75, lambda o: sofa(d, 440, 1200 + o)),
             (1.0, lambda o: lamp(d, 950, 1000 + o))]
    for st, fn in items:
        q = prog(t, st, 0.35)
        if q > 0:
            fn(int((1 - q) * -260))
    return img


def s3(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    d = ImageDraw.Draw(img)
    text(img, "戻る日まで", 350, 130, WHITE, t, 0.0)
    text(img, "預けておく", 540, 150, NAVY, t, 0.25)
    text(img, "という方法", 710, 84, WHITE, t, 0.5, black=False)
    # storage unit: boxes stack up inside, then a shutter rolls down
    x0, y0, x1, y1 = 240, 860, 840, 1470
    p = prog(t, 0.7, 0.35)
    if p > 0:
        d.rounded_rectangle((x0 - 26, y0 - 26, x1 + 26, y1), radius=20, fill=NAVY)
        d.rectangle((x0, y0, x1, y1), fill=NAVY2)
    spots = [(270, 1270, 250, 190), (540, 1290, 270, 170), (300, 1090, 210, 170), (530, 1110, 240, 170)]
    for i, (x, y, w, h) in enumerate(spots):
        q = prog(t, 1.0 + i * 0.22, 0.3)
        if q > 0:
            box(d, x, y - int((1 - q) * 160), w, h)
    q = prog(t, 2.2, 0.8)
    if q > 0:
        yb = y0 + int((y1 - y0) * 0.62 * q)
        d.rectangle((x0, y0, x1, yb), fill=CREAM)
        for yy in range(y0 + 34, yb, 34):
            d.line((x0, yy, x1, yy), fill=(226, 208, 180), width=5)
        d.rectangle((x0, yb - 16, x1, yb), fill=WHITE)
    return img


def mark(d, kind, cx, cy):
    d.ellipse((cx - 62, cy - 62, cx + 62, cy + 62), fill=ORANGE)
    if kind == "air":
        for i in range(3):
            yy = cy - 26 + i * 26
            d.arc((cx - 44, yy - 14, cx - 4, yy + 14), 180, 360, fill=WHITE, width=8)
            d.arc((cx - 4, yy - 14, cx + 36, yy + 14), 0, 180, fill=WHITE, width=8)
    elif kind == "cam":
        d.rounded_rectangle((cx - 40, cy - 23, cx + 14, cy + 23), radius=7, fill=WHITE)
        d.polygon([(cx + 14, cy - 5), (cx + 42, cy - 23), (cx + 42, cy + 23), (cx + 14, cy + 5)], fill=WHITE)
    elif kind == "shield":
        d.polygon([(cx - 34, cy - 30), (cx, cy - 42), (cx + 34, cy - 30), (cx + 34, cy + 6), (cx, cy + 42),
                   (cx - 34, cy + 6)], fill=WHITE)
    elif kind == "card":
        d.rounded_rectangle((cx - 40, cy - 26, cx + 40, cy + 26), radius=8, fill=WHITE)
        d.rectangle((cx - 40, cy - 12, cx + 40, cy - 1), fill=ORANGE)


def s4(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    text(img, "離れている間も", 330, 92, WHITE, t, 0.0, black=False)
    text(img, "しっかり保管", 470, 124, ORANGE, t, 0.2)
    rows = [("air", "冷暖房・除湿機完備", "屋内型"), ("cam", "防犯カメラ", "24時間監視"),
            ("shield", "SECOM", "導入"), ("card", "ICカードキー", "で入室")]
    for i, (k, a, b) in enumerate(rows):
        q = prog(t, 0.5 + i * 0.3)
        if q <= 0:
            continue
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        y = 640 + i * 215
        off = int((1 - q) * (-140 if i % 2 else 140))
        d.rounded_rectangle((70 + off, y, 1010 + off, y + 180), radius=90, fill=CREAM)
        mark(d, k, 165 + off, y + 90)
        d.text((260 + off, y + 88), a, font=font(60), fill=NAVY, anchor="lm")
        d.text((980 + off - 20, y + 92), b, font=font(42, False), fill=GREY, anchor="rm")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
        img.alpha_composite(layer)
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    p = prog(t, 0.0, 0.4)
    if p > 0:
        d.rounded_rectangle((70, 290, 1010, 300 + int(480 * p)), radius=56, fill=NAVY)
    text(img, "世田谷区代沢", 400, 60, SOFT, t, 0.2, black=False)
    text(img, "DSトランクルーム代沢", 530, 84, WHITE, t, 0.35)
    text(img, "池ノ上駅から徒歩30秒", 670, 64, ORANGE, t, 0.55)
    text(img, "24時間365日", 920, 110, NAVY, t, 0.85)
    text(img, "出し入れ自由", 1060, 110, NAVY, t, 1.0)
    pill(img, "24時間WEB内覧予約", 1290, 80, ORANGE, WHITE, t, 1.3, padx=48, pady=34)
    text(img, "まずは内覧から", 1460, 60, GREY, t, 1.6, black=False)
    return img


M.SCENES = [(s1, 3.6), (s2, 3.6), (s3, 3.6), (s4, 4.0), (s5, 3.8)]
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "test":
        ims = [fn(dur - 0.4).convert("RGB").resize((360, 640)) for fn, dur in M.SCENES]
        s = Image.new("RGB", (360 * len(ims), 640))
        for i, im in enumerate(ims):
            s.paste(im, (360 * i, 0))
        s.save("sheet.jpg", quality=88)
    else:
        i = int(mode)
        M.render(i, f"s{i}.mp4")
