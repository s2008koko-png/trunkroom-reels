"""Reel 26: お正月の来客前（年末年始、家に人が集まる前に・リビングのモノをいったん預けて広々お迎え）."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
SOFT = (255, 226, 190)
NAVY2 = (34, 56, 94)
DEEP = (236, 120, 20)
GOLD = (255, 205, 96)


def s1(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    # night sky dots
    for i, (x, y) in enumerate([(120, 300), (930, 360), (240, 820), (860, 780), (980, 1010), (90, 1080)]):
        r = 6 + 3 * math.sin(t * 3 + i)
        d.ellipse((x - r, y - r, x + r, y + r), fill=GOLD)
    text(img, "年末年始、", 400, 120, WHITE, t, 0.0)
    text(img, "家に人が集まる", 570, 124, ORANGE, t, 0.3)
    # house with lit windows
    p = prog(t, 0.7, 0.5)
    if p > 0:
        oy = int((1 - p) * 160) - 140
        d.polygon([(250, 1090 + oy), (540, 860 + oy), (830, 1090 + oy)], fill=ORANGE)
        d.rectangle((300, 1090 + oy, 780, 1420 + oy), fill=CREAM)
        d.rectangle((490, 1230 + oy, 590, 1420 + oy), fill=NAVY2)
        d.ellipse((566, 1320 + oy, 580, 1334 + oy), fill=GOLD)
        for wx in (340, 640):
            lit = prog(t, 1.3 + (wx > 400) * 0.3, 0.3)
            col = tuple(int(NAVY2[k] + (GOLD[k] - NAVY2[k]) * lit) for k in range(3))
            d.rounded_rectangle((wx, 1150 + oy, wx + 100, 1250 + oy), radius=10, fill=col)
            d.line((wx + 50, 1150 + oy, wx + 50, 1250 + oy), fill=CREAM, width=6)
        d.rectangle((0, 1420 + oy, W, 1440 + oy), fill=NAVY2)
    pill(img, "その前に。", 1440, 76, WHITE, NAVY, t, 2.0, padx=44, pady=24)
    return img


def s2(t):
    img = Image.new("RGBA", (W, H), SOFT + (255,))
    d = ImageDraw.Draw(img)
    text(img, "リビング、", 340, 110, NAVY, t, 0.0, black=False)
    text(img, "モノでいっぱい？", 500, 124, NAVY, t, 0.25)
    # floor + clutter dropping in
    d.rectangle((0, 1400, W, 1410), fill=BOXD)
    spec = [(90, 1160, 260, 240, 0.5), (370, 1190, 230, 210, 0.65), (620, 1150, 250, 250, 0.8),
            (200, 950, 240, 210, 1.0), (470, 990, 220, 200, 1.15)]
    for x, y, w, h, st in spec:
        p = prog(t, st, 0.4)
        if p > 0:
            box(d, x, int(y - (1 - p) * 900), w, h)
    p = prog(t, 1.3, 0.4)
    if p > 0:
        # a bag and a rolled rug
        oy = int((1 - p) * 700)
        d.rounded_rectangle((880, 1170 - oy, 1000, 1400 - oy), radius=40, fill=ORANGE)
        d.arc((900, 1110 - oy, 980, 1210 - oy), 180, 360, fill=DEEP, width=12)
        d.rounded_rectangle((720, 900 - oy, 790, 1150 - oy), radius=34, fill=NAVY2)
        d.ellipse((728, 900 - oy, 782, 940 - oy), fill=CREAM)
    text(img, "座る場所が、ない…", 1490, 72, GREY, t, 1.7, black=False)
    return img


def sofa(d, x, y, col, dark):
    d.rounded_rectangle((x, y, x + 520, y + 190), radius=44, fill=dark)
    d.rounded_rectangle((x - 40, y + 110, x + 70, y + 330), radius=40, fill=dark)
    d.rounded_rectangle((x + 450, y + 110, x + 560, y + 330), radius=40, fill=dark)
    d.rounded_rectangle((x + 40, y + 160, x + 480, y + 310), radius=34, fill=col)
    d.line((x + 260, y + 170, x + 260, y + 300), fill=dark, width=6)
    d.rectangle((x + 20, y + 320, x + 50, y + 360), fill=NAVY)
    d.rectangle((x + 470, y + 320, x + 500, y + 360), fill=NAVY)


def s3(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    d = ImageDraw.Draw(img)
    text(img, "使わないモノは", 330, 100, WHITE, t, 0.0)
    text(img, "いったん預ける", 480, 130, NAVY, t, 0.25)
    # room panel
    d.rounded_rectangle((70, 660, 1010, 1300), radius=50, fill=CREAM)
    d.rectangle((70, 1200, 1010, 1250), fill=SOFT)
    d.rounded_rectangle((70, 1210, 1010, 1300), radius=50, fill=SOFT)
    # boxes sliding out to the right
    q = prog(t, 0.9, 0.9)
    for i, (x, y, w, h) in enumerate([(140, 990, 210, 210), (380, 1010, 190, 190), (250, 800, 200, 190)]):
        xx = x + int(q * (1100 + i * 80))
        if xx < 1010 - w:
            box(d, xx, y, w, h)
    p = prog(t, 1.7, 0.5)
    if p > 0:
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(layer)
        sofa(dl, 150, 850 + int((1 - p) * 60), WHITE, NAVY2)
        dl.ellipse((770, 1090, 950, 1130), fill=NAVY2)
        dl.rectangle((852, 1110, 868, 1210), fill=NAVY2)
        dl.ellipse((830, 1040, 890, 1100), fill=ORANGE)
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * p)))
        img.alpha_composite(layer)
    text(img, "広々リビングで", 1400, 84, WHITE, t, 2.0, black=False)
    text(img, "お迎え", 1500, 96, WHITE, t, 2.2)
    return img


def s4(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    text(img, "預け先は、近くて安心", 340, 88, NAVY, t, 0.0)
    rows = [("池ノ上駅から徒歩30秒", "世田谷区代沢"), ("24時間365日", "出し入れ自由"),
            ("冷暖房・除湿機完備", "屋内型"), ("防犯カメラ・SECOM", "ICカードキー")]
    p = prog(t, 0.3, 1.4)
    if p > 0:
        d.rounded_rectangle((146, 520, 158, 520 + int(880 * p)), radius=6, fill=SOFT)
    for i, (a, b) in enumerate(rows):
        q = prog(t, 0.4 + i * 0.35)
        if q <= 0:
            continue
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(layer)
        y = 560 + i * 240
        off = int((1 - q) * 90)
        dl.ellipse((112, y + 30, 192, y + 110), fill=ORANGE if i % 2 == 0 else NAVY)
        dl.text((152, y + 68), str(i + 1), font=font(50), fill=WHITE, anchor="mm")
        dl.text((240 + off, y + 40), a, font=font(68), fill=NAVY, anchor="lm")
        dl.text((240 + off, y + 126), b, font=font(50, False), fill=GREY, anchor="lm")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
        img.alpha_composite(layer)
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), NAVY2 + (255,))
    d = ImageDraw.Draw(img)
    p = prog(t, 0.0, 0.5)
    d.rectangle((0, 250, int(W * p), 290), fill=ORANGE)
    text(img, "お正月の準備に", 400, 76, SOFT, t, 0.1, black=False)
    p = prog(t, 0.3, 0.4)
    if p > 0:
        d.rounded_rectangle((60, 520, 1020, 520 + int(420 * p)), radius=60, fill=WHITE)
    text(img, "DSトランクルーム", 650, 100, NAVY, t, 0.45)
    text(img, "代沢", 810, 150, ORANGE, t, 0.6)
    text(img, "池ノ上駅から徒歩30秒", 1070, 70, WHITE, t, 0.9)
    pill(img, "24時間WEB内覧予約", 1260, 82, ORANGE, WHITE, t, 1.3, padx=48, pady=34)
    text(img, "プロフィールのリンクから", 1440, 56, SOFT, t, 1.6, black=False)
    return img


M.SCENES = [(s1, 3.4), (s2, 3.4), (s3, 3.8), (s4, 4.2), (s5, 3.8)]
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
