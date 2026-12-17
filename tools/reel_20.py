"""Reel 20: 引っ越し（新居に入りきらない荷物は、いったん預ける）."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
SOFT = (255, 226, 190)
NAVY2 = (34, 56, 94)


def truck(d, x, y, s=1.0):
    """Simple moving truck; (x, y) = bottom-left of the cargo box."""
    cw, ch = int(430 * s), int(280 * s)
    d.rounded_rectangle((x, y - ch, x + cw, y), radius=int(22 * s), fill=CREAM)
    d.rectangle((x, y - int(110 * s), x + cw, y - int(80 * s)), fill=ORANGE)
    # cab
    kx = x + cw + int(12 * s)
    d.polygon([(kx, y - int(200 * s)), (kx + int(120 * s), y - int(200 * s)), (kx + int(190 * s), y - int(100 * s)),
               (kx + int(190 * s), y), (kx, y)], fill=ORANGE)
    d.polygon([(kx + int(26 * s), y - int(176 * s)), (kx + int(108 * s), y - int(176 * s)),
               (kx + int(156 * s), y - int(104 * s)), (kx + int(26 * s), y - int(104 * s))], fill=WHITE)
    for wx in (x + int(100 * s), x + int(330 * s), kx + int(110 * s)):
        r = int(52 * s)
        d.ellipse((wx - r, y - r + int(20 * s), wx + r, y + r + int(20 * s)), fill=(8, 18, 36))
        d.ellipse((wx - r // 3, y - r // 3 + int(20 * s), wx + r // 3, y + r // 3 + int(20 * s)), fill=CREAM)


def s1(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "引っ越しの荷物、", 340, 112, WHITE, t, 0.0)
    text(img, "新居に", 540, 100, WHITE, t, 0.3, black=False)
    text(img, "入りきらない？", 720, 140, ORANGE, t, 0.55)
    p = prog(t, 0.8, 0.9)
    if p > 0:
        d.rectangle((0, 1392, W, 1404), fill=NAVY2)
        for i in range(6):
            xx = (i * 220 - int(t * 260)) % 1320 - 120
            d.rounded_rectangle((xx, 1440, xx + 110, 1452), radius=6, fill=NAVY2)
        x = int(-700 + p * 900)
        truck(d, x, 1330 + int(4 * math.sin(t * 18)), 1.0)
    return img


def check(d, cx, cy):
    d.ellipse((cx - 62, cy - 62, cx + 62, cy + 62), fill=ORANGE)
    d.line((cx - 30, cy + 2, cx - 8, cy + 26, cx + 32, cy - 24), fill=WHITE, width=14, joint="curve")


def s2(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    text(img, "こんなとき、ありませんか", 330, 80, NAVY, t, 0.0, black=False)
    rows = ["収納が前より少ない", "家具の置き場に迷う", "段ボールが片付かない"]
    for i, lab in enumerate(rows):
        q = prog(t, 0.3 + i * 0.32)
        if q <= 0:
            continue
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        y = 480 + i * 270
        off = int((1 - q) * 120)
        d.rounded_rectangle((70, y + off, 1010, y + 220 + off), radius=36, fill=WHITE, outline=SOFT, width=6)
        d.rectangle((70, y + 40 + off, 86, y + 180 + off), fill=ORANGE)
        check(d, 180, y + 110 + off)
        d.text((280, y + 106 + off), lab, font=font(66), fill=NAVY, anchor="lm")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
        img.alpha_composite(layer)
    text(img, "新生活あるある", 1400, 110, ORANGE, t, 1.4)
    return img


def s3(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    d = ImageDraw.Draw(img)
    text(img, "入りきらない荷物は", 330, 90, WHITE, t, 0.0, black=False)
    text(img, "いったん", 510, 130, NAVY, t, 0.25)
    text(img, "預ける", 720, 220, WHITE, t, 0.5)
    spec = [(180, 1290, 240, 200, 0.8), (430, 1290, 240, 200, 0.95), (680, 1290, 240, 200, 1.1),
            (305, 1085, 240, 200, 1.3), (555, 1085, 240, 200, 1.45), (430, 880, 240, 200, 1.65)]
    for x, y, w, h, st in spec:
        p = prog(t, st, 0.4)
        if p > 0:
            box(d, x, int(y - (1 - p) * 900), w, h)
    d.rounded_rectangle((120, 1492, 960, 1508), radius=8, fill=NAVY)
    return img


def ic(d, kind, cx, cy):
    if kind == "walk":
        d.ellipse((cx - 24, cy - 78, cx + 24, cy - 30), fill=WHITE)
        d.line((cx, cy - 26, cx - 6, cy + 20), fill=WHITE, width=20)
        d.line((cx - 6, cy + 20, cx - 36, cy + 74), fill=WHITE, width=16)
        d.line((cx - 6, cy + 20, cx + 30, cy + 74), fill=WHITE, width=16)
        d.line((cx - 2, cy - 14, cx + 36, cy + 8), fill=WHITE, width=13)
        d.line((cx - 2, cy - 14, cx - 38, cy + 6), fill=WHITE, width=13)
    elif kind == "clock":
        d.ellipse((cx - 66, cy - 66, cx + 66, cy + 66), outline=WHITE, width=12)
        d.line((cx, cy, cx, cy - 42), fill=WHITE, width=12)
        d.line((cx, cy, cx + 30, cy + 14), fill=WHITE, width=12)
    elif kind == "air":
        for i in range(3):
            yy = cy - 40 + i * 40
            d.arc((cx - 66, yy - 20, cx - 6, yy + 20), 180, 360, fill=WHITE, width=11)
            d.arc((cx - 6, yy - 20, cx + 54, yy + 20), 0, 180, fill=WHITE, width=11)
    elif kind == "lock":
        d.arc((cx - 38, cy - 78, cx + 38, cy + 6), 180, 360, fill=WHITE, width=14)
        d.rounded_rectangle((cx - 58, cy - 34, cx + 58, cy + 66), radius=14, fill=WHITE)
        d.ellipse((cx - 14, cy, cx + 14, cy + 28), fill=ORANGE)


def s4(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    text(img, "いつでも取りに行ける", 330, 88, WHITE, t, 0.0)
    cells = [("walk", "池ノ上駅から", "徒歩30秒"), ("clock", "24時間365日", "出し入れ自由"),
             ("air", "冷暖房・除湿機", "完備の屋内型"), ("lock", "防犯カメラ", "SECOM導入")]
    for i, (k, a, b) in enumerate(cells):
        q = prog(t, 0.3 + i * 0.28)
        if q <= 0:
            continue
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        col, row = i % 2, i // 2
        x0 = 60 + col * 495
        y0 = 480 + row * 510 + int((1 - q) * 90)
        d.rounded_rectangle((x0, y0, x0 + 465, y0 + 470), radius=44, fill=WHITE)
        cx = x0 + 232
        d.ellipse((cx - 105, y0 + 40, cx + 105, y0 + 250), fill=ORANGE)
        ic(d, k, cx, y0 + 145)
        d.text((cx, y0 + 322), a, font=font(54), fill=NAVY, anchor="mm")
        d.text((cx, y0 + 402), b, font=font(54), fill=ORANGE, anchor="mm")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
        img.alpha_composite(layer)
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    text(img, "新生活を、すっきりスタート", 340, 74, NAVY, t, 0.0, black=False)
    text(img, "まずは内覧から", 500, 128, NAVY, t, 0.25)
    p = prog(t, 0.55, 0.4)
    if p > 0:
        d.rounded_rectangle((70, 700, 1010, 1440), radius=60, fill=NAVY)
        d.rectangle((70, 700 + 330, 1010, 700 + 342), fill=NAVY2)
        box(d, 440, 610, 200, 170)
    pill(img, "24時間WEB内覧予約", 900, 78, ORANGE, WHITE, t, 0.8, padx=44, pady=32)
    text(img, "DSトランクルーム代沢", 1170, 84, WHITE, t, 1.1)
    text(img, "池ノ上駅から徒歩30秒", 1300, 54, ORANGE, t, 1.3, black=False)
    return img


M.SCENES = [(s1, 3.6), (s2, 3.6), (s3, 3.6), (s4, 3.8), (s5, 4.0)]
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
