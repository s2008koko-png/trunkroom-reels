"""Reel 28: リフォーム（工事の間、家具の置き場がない・工事が終わるまでいったん預ける）."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
SOFT = (255, 226, 190)
NAVY2 = (34, 56, 94)
DEEP = (236, 120, 20)
SKY = (150, 190, 225)


def roller(d, x, y, col, handle):
    d.rounded_rectangle((x - 150, y - 50, x + 150, y + 50), radius=30, fill=col)
    d.line((x + 150, y, x + 200, y, x + 200, y + 110, x, y + 110, x, y + 170), fill=handle, width=14, joint="curve")
    d.rounded_rectangle((x - 24, y + 170, x + 24, y + 360), radius=20, fill=handle)


def sofa(d, x, y, s=1.0, col=ORANGE, dark=DEEP):
    d.rounded_rectangle((x, y, x + 420 * s, y + 170 * s), radius=int(40 * s), fill=dark)
    d.rounded_rectangle((x - 30 * s, y + 80 * s, x + 80 * s, y + 250 * s), radius=int(30 * s), fill=col)
    d.rounded_rectangle((x + 340 * s, y + 80 * s, x + 450 * s, y + 250 * s), radius=int(30 * s), fill=col)
    d.rounded_rectangle((x + 40 * s, y + 130 * s, x + 380 * s, y + 250 * s), radius=int(24 * s), fill=col)
    d.rectangle((x + 10 * s, y + 250 * s, x + 40 * s, y + 280 * s), fill=GREY)
    d.rectangle((x + 380 * s, y + 250 * s, x + 410 * s, y + 280 * s), fill=GREY)


def shelf(d, x, y, w=220, h=420, col=NAVY, inner=CREAM):
    d.rounded_rectangle((x, y, x + w, y + h), radius=14, fill=col)
    n = 3
    ch = (h - 20 * (n + 1)) // n
    for i in range(n):
        yy = y + 20 + i * (ch + 20)
        d.rectangle((x + 20, yy, x + w - 20, yy + ch), fill=inner)
        for k in range(3):
            bx = x + 32 + k * 34
            d.rectangle((bx, yy + 26 + 8 * k, bx + 26, yy + ch), fill=(ORANGE, SKY, GREY)[(i + k) % 3])


def lamp(d, x, y, col=NAVY):
    d.polygon([(x - 70, y + 130), (x - 40, y), (x + 40, y), (x + 70, y + 130)], fill=ORANGE)
    d.line((x, y + 130, x, y + 420), fill=col, width=12)
    d.ellipse((x - 70, y + 400, x + 70, y + 440), fill=col)


def ladder(d, x, y, h=520, col=GREY):
    d.line((x, y + h, x + 70, y), fill=col, width=14)
    d.line((x + 240, y + h, x + 170, y), fill=col, width=14)
    for i in range(1, 5):
        k = i / 5
        d.line((x + 70 * (1 - k), y + h * k, x + 240 - 70 * (1 - k), y + h * k), fill=col, width=12)


def s1(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    d = ImageDraw.Draw(img)
    p = prog(t, 0.2, 1.3)
    if p > 0:
        x0 = 150
        x1 = x0 + int(600 * p)
        d.rounded_rectangle((x0 - 150, 1010, x1 + 150, 1110), radius=30, fill=CREAM)
        roller(d, x1, 1060, WHITE, NAVY)
    text(img, "リフォーム中、", 420, 124, WHITE, t, 0.0)
    text(img, "家具はどこへ？", 610, 132, NAVY, t, 0.35)
    return img


def s2(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    text(img, "工事する部屋を", 330, 92, NAVY, t, 0.0, black=False)
    text(img, "空けたいのに…", 480, 120, DEEP, t, 0.25)
    d.rectangle((60, 1300, 1020, 1312), fill=NAVY)
    p = prog(t, 0.6, 0.4)
    if p > 0:
        shelf(d, 90, 880 - int((1 - p) * 300))
    p = prog(t, 0.85, 0.4)
    if p > 0:
        sofa(d, 380, 1020 - int((1 - p) * 300), 1.0)
    p = prog(t, 1.1, 0.4)
    if p > 0:
        lamp(d, 930, 860 - int((1 - p) * 300))
    p = prog(t, 1.35, 0.4)
    if p > 0:
        box(d, 470, 860 - int((1 - p) * 300), 230, 160)
    pill(img, "家具の置き場がない", 1440, 76, NAVY, WHITE, t, 1.8, padx=48, pady=26)
    return img


def s3(t):
    img = Image.new("RGBA", (W, H), NAVY2 + (255,))
    d = ImageDraw.Draw(img)
    text(img, "工事が終わるまで", 330, 92, WHITE, t, 0.0, black=False)
    text(img, "いったん預ける", 500, 136, ORANGE, t, 0.3)
    # left: empty room with ladder; arrow; right: storage unit with furniture
    p = prog(t, 0.7, 0.5)
    if p > 0:
        a = int(255 * p)
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(layer)
        dl.rounded_rectangle((70, 760, 500, 1300), radius=30, fill=CREAM)
        ladder(dl, 160, 860, 400)
        dl.rounded_rectangle((120, 800, 330, 840), radius=16, fill=ORANGE)
        dl.text((285, 1375), "工事の部屋", font=font(50), fill=WHITE, anchor="mm")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * p)))
        img.alpha_composite(layer)
    q = prog(t, 1.3, 0.5)
    if q > 0:
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(layer)
        dl.rounded_rectangle((580, 760, 1010, 1300), radius=30, fill=ORANGE)
        dl.rectangle((620, 810, 970, 1300), fill=SOFT)
        shelf(dl, 640, 900, 130, 390)
        sofa(dl, 790, 1150, 0.36)
        box(dl, 800, 1010, 150, 120)
        dl.text((795, 1375), "トランクルーム", font=font(50), fill=WHITE, anchor="mm")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
        img.alpha_composite(layer)
        d = ImageDraw.Draw(img)
        k = prog(t, 1.6, 0.4)
        if k > 0:
            ax = 505 + int(20 * math.sin(t * 5))
            d.polygon([(ax, 1000), (ax + 50, 1040), (ax, 1080)], fill=WHITE)
    text(img, "部屋を空けて、工事もスムーズに", 1480, 56, SOFT, t, 2.1, black=False)
    return img


def s4(t):
    img = Image.new("RGBA", (W, H), SOFT + (255,))
    text(img, "大切な家具だから", 320, 84, NAVY, t, 0.0, black=False)
    text(img, "屋内型で安心", 450, 116, DEEP, t, 0.2)
    rows = [("冷暖房・除湿機完備", "屋内型トランクルーム"), ("防犯カメラ24時間監視", "SECOM・ICカードキー"),
            ("24時間365日", "出し入れ自由"), ("池ノ上駅から徒歩30秒", "世田谷区代沢")]
    for i, (a, b) in enumerate(rows):
        q = prog(t, 0.5 + i * 0.3)
        if q <= 0:
            continue
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(layer)
        left = i % 2 == 0
        off = int((1 - q) * 160) * (-1 if left else 1)
        y = 600 + i * 220
        x0, x1 = (0, 940) if left else (140, 1080)
        dl.rounded_rectangle((x0 + off - (60 if left else 0), y, x1 + off + (0 if left else 60), y + 190), radius=50,
                             fill=NAVY if left else WHITE)
        fg = WHITE if left else NAVY
        cx = (x0 + x1) // 2 + off + (20 if left else -20) + (50 if left else -50) * 0
        bx = (110 if left else 250) + off
        dl.ellipse((bx - 46, y + 49, bx + 46, y + 141), fill=ORANGE)
        dl.line((bx - 22, y + 96, bx - 6, y + 114, bx + 24, y + 78), fill=WHITE, width=10)
        tx = bx + 80
        dl.text((tx, y + 68), a, font=font(60), fill=fg, anchor="lm")
        dl.text((tx, y + 136), b, font=font(40, False), fill=SOFT if left else GREY, anchor="lm")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
        img.alpha_composite(layer)
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "リフォーム中の家具の置き場所に", 320, 60, SOFT, t, 0.0, black=False)
    p = prog(t, 0.25, 0.45)
    if p > 0:
        h = int(260 * p)
        d.rounded_rectangle((70, 700 - h, 1010, 700 + h), radius=60, fill=CREAM)
    text(img, "DSトランクルーム", 610, 100, NAVY, t, 0.5)
    text(img, "代沢", 800, 156, ORANGE, t, 0.65)
    text(img, "池ノ上駅から徒歩30秒", 1090, 72, WHITE, t, 0.95)
    pill(img, "24時間WEB内覧予約", 1270, 82, ORANGE, WHITE, t, 1.3, padx=48, pady=34)
    text(img, "プロフィールのリンクから", 1450, 54, SOFT, t, 1.6, black=False)
    return img


M.SCENES = [(s1, 3.4), (s2, 3.6), (s3, 3.6), (s4, 4.0), (s5, 3.8)]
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
