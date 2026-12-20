"""Reel 23: 仕事の書類（家にたまる書類・資料は、使わない間預ける）."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
SOFT = (255, 226, 190)
NAVY2 = (34, 56, 94)
PAPER = (255, 255, 255)


def sheet(d, cx, cy, w, h, shift, fill=PAPER, lines=True):
    x0 = cx - w // 2 + shift
    d.rounded_rectangle((x0, cy - h // 2, x0 + w, cy + h // 2), radius=8, fill=fill, outline=(214, 200, 180), width=4)
    if lines:
        for k in range(3):
            d.line((x0 + 40, cy - h // 2 + 26 + k * 0, x0 + 40, cy - h // 2 + 26), fill=GREY)


def binder(d, x, y, w, h, col, lab=PAPER):
    d.rounded_rectangle((x, y, x + w, y + h), radius=12, fill=col, outline=NAVY2, width=5)
    d.rounded_rectangle((x + w * 0.2, y + h * 0.12, x + w * 0.8, y + h * 0.5), radius=6, fill=lab)
    for k in range(3):
        yy = y + h * 0.2 + k * h * 0.09
        d.line((x + w * 0.3, yy, x + w * 0.7, yy), fill=GREY, width=4)
    r = w * 0.17
    d.ellipse((x + w / 2 - r, y + h * 0.76 - r, x + w / 2 + r, y + h * 0.76 + r), outline=lab, width=6)


def s1(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    d = ImageDraw.Draw(img)
    text(img, "仕事の書類、", 350, 120, WHITE, t, 0.0)
    text(img, "家にたまって", 530, 130, NAVY, t, 0.3)
    text(img, "いませんか？", 710, 130, WHITE, t, 0.55)
    # growing paper stack on a desk
    d.rounded_rectangle((140, 1440, 940, 1480), radius=20, fill=NAVY)
    n = 16
    for i in range(n):
        q = prog(t, 0.7 + i * 0.09, 0.3)
        if q <= 0:
            continue
        cy = 1420 - i * 32 - int((1 - q) * 500)
        shift = int(26 * math.sin(i * 1.9))
        fill = PAPER if i % 3 else CREAM
        d.rounded_rectangle((300 + shift, cy - 14, 780 + shift, cy + 14), radius=6, fill=fill,
                            outline=(200, 150, 90), width=3)
    return img


def s2(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    text(img, "捨てられない", 350, 130, NAVY, t, 0.0)
    text(img, "書類や資料", 530, 130, ORANGE, t, 0.25)
    text(img, "部屋の場所をとっていく…", 690, 62, GREY, t, 0.6, black=False)
    # shelf of binders, one row, popping in; last ones lean
    d.rectangle((90, 1400, 990, 1420), fill=NAVY)
    cols = [NAVY, ORANGE, BOX, NAVY2, ORANGE, NAVY, BOX]
    x = 110
    for i, c in enumerate(cols):
        q = prog(t, 0.8 + i * 0.16, 0.3)
        w = 118
        h = 470 + (i * 37) % 70
        if q > 0:
            y = 1400 - h - int((1 - q) * 300)
            binder(d, x, y, w, h, c)
        x += w + 8
    # papers piling on top
    for i in range(4):
        q = prog(t, 2.0 + i * 0.12, 0.3)
        if q > 0:
            yy = 880 - i * 26 - int((1 - q) * 200)
            d.rounded_rectangle((190 + i * 30, yy - 11, 620 + i * 30, yy + 11), radius=5, fill=PAPER,
                                outline=(200, 150, 90), width=3)
    return img


def s3(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "使わない間は", 350, 100, WHITE, t, 0.0, black=False)
    text(img, "預けるという", 520, 130, ORANGE, t, 0.25)
    text(img, "選択", 700, 150, ORANGE, t, 0.45)
    # storage room: open door frame, boxes sliding in
    p = prog(t, 0.7, 0.4)
    if p > 0:
        d.rounded_rectangle((560, 880, 960, 1460), radius=16, fill=NAVY2, outline=CREAM, width=10)
        d.rectangle((560, 1180, 960, 1190), fill=CREAM)
    for i in range(3):
        q = prog(t, 1.2 + i * 0.4, 0.6)
        if q <= 0:
            continue
        tx, ty = 660, (1290, 1010, 1290)[i]
        tx += (0, 0, 150)[i] - (60 if i != 1 else -20)
        sx = 110 + i * 20
        x = int(sx + (tx - sx) * q)
        y = int(1290 + (ty - 1290) * q)
        w, h = (150, 140)
        d.rounded_rectangle((x, y, x + w, y + h), radius=10, fill=BOX, outline=BOXD, width=5)
        d.rectangle((x + w // 2 - 14, y, x + w // 2 + 14, y + h), fill=(236, 206, 160))
        d.rounded_rectangle((x + 20, y + 50, x + w - 20, y + 92), radius=5, fill=PAPER)
    if p > 0:
        d.line((130, 1460, 520, 1460), fill=(60, 84, 124), width=8)
    return img


def card(img, x, y, kind, a, b, t, start):
    q = prog(t, start)
    if q <= 0:
        return
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    y += int((1 - q) * 70)
    w, h = 440, 370
    d.rounded_rectangle((x, y, x + w, y + h), radius=40, fill=NAVY)
    cx, cy = x + w // 2, y + 110
    d.ellipse((cx - 72, cy - 72, cx + 72, cy + 72), fill=ORANGE)
    if kind == "cam":
        d.rounded_rectangle((cx - 46, cy - 26, cx + 16, cy + 26), radius=8, fill=WHITE)
        d.polygon([(cx + 16, cy - 6), (cx + 48, cy - 26), (cx + 48, cy + 26), (cx + 16, cy + 6)], fill=WHITE)
    elif kind == "shield":
        d.polygon([(cx - 40, cy - 34), (cx, cy - 48), (cx + 40, cy - 34), (cx + 40, cy + 6), (cx, cy + 48),
                   (cx - 40, cy + 6)], fill=WHITE)
    elif kind == "card":
        d.rounded_rectangle((cx - 46, cy - 30, cx + 46, cy + 30), radius=9, fill=WHITE)
        d.rectangle((cx - 46, cy - 14, cx + 46, cy - 2), fill=ORANGE)
    elif kind == "pin":
        d.ellipse((cx - 30, cy - 46, cx + 30, cy + 14), fill=WHITE)
        d.polygon([(cx - 24, cy + 2), (cx + 24, cy + 2), (cx, cy + 50)], fill=WHITE)
        d.ellipse((cx - 11, cy - 27, cx + 11, cy - 5), fill=ORANGE)
    d.text((cx, y + 235), a, font=font(58), fill=WHITE, anchor="mm")
    d.text((cx, y + 310), b, font=font(46, False), fill=SOFT, anchor="mm")
    layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
    img.alpha_composite(layer)


def s4(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    text(img, "冷暖房・除湿機完備の", 330, 76, NAVY, t, 0.0)
    text(img, "屋内型", 450, 110, ORANGE, t, 0.2)
    card(img, 80, 560, "cam", "防犯カメラ", "24時間監視", t, 0.5)
    card(img, 560, 560, "shield", "SECOM", "導入", t, 0.75)
    card(img, 80, 970, "card", "ICカードキー", "で入室", t, 1.0)
    card(img, 560, 970, "pin", "池ノ上駅", "徒歩30秒", t, 1.25)
    pill(img, "24時間365日 出し入れ自由", 1440, 62, ORANGE, WHITE, t, 1.7, padx=44, pady=24)
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "必要な書類は", 330, 90, WHITE, t, 0.0, black=False)
    text(img, "いつでも取り出せる", 480, 104, ORANGE, t, 0.25)
    p = prog(t, 0.55, 0.4)
    if p > 0:
        d.rounded_rectangle((70, 640, 1010, 1480), radius=60, fill=CREAM)
        d.rounded_rectangle((440, 690, 640, 706), radius=8, fill=ORANGE)
    text(img, "DSトランクルーム代沢", 840, 84, NAVY, t, 0.8)
    text(img, "世田谷区代沢・池ノ上駅から徒歩30秒", 970, 48, GREY, t, 1.0, black=False)
    pill(img, "24時間WEB内覧予約", 1170, 78, ORANGE, WHITE, t, 1.2, padx=44, pady=32)
    text(img, "まずは内覧から", 1370, 64, NAVY, t, 1.5)
    return img


M.SCENES = [(s1, 3.6), (s2, 3.6), (s3, 3.8), (s4, 3.8), (s5, 3.8)]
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
