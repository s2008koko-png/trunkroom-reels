"""Reel 29: 自転車用品（ヘルメット・空気入れ・工具で玄関がいっぱい・使わない間はまとめて預ける）."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
SOFT = (255, 226, 190)
NAVY2 = (34, 56, 94)
DEEP = (236, 120, 20)
SKY = (150, 190, 225)


def wheel(d, cx, cy, r, rot, tire=WHITE, spoke=SKY, hub=ORANGE, w=22):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=tire, width=w)
    for k in range(12):
        a = rot + k * math.pi / 6
        d.line((cx, cy, cx + (r - w) * math.cos(a), cy + (r - w) * math.sin(a)), fill=spoke, width=4)
    d.ellipse((cx - 26, cy - 26, cx + 26, cy + 26), fill=hub)


def helmet(d, x, y, s=1.0, col=ORANGE, stripe=WHITE):
    d.pieslice((x, y, x + 300 * s, y + 300 * s), 180, 360, fill=col)
    d.rounded_rectangle((x - 20 * s, y + 140 * s, x + 330 * s, y + 180 * s), radius=int(18 * s), fill=NAVY)
    for k in range(3):
        xx = x + (70 + k * 70) * s
        d.rounded_rectangle((xx, y + 50 * s, xx + 26 * s, y + 120 * s), radius=int(12 * s), fill=stripe)


def pump(d, x, y, s=1.0, col=NAVY):
    d.rounded_rectangle((x - 70 * s, y, x + 70 * s, y + 26 * s), radius=int(12 * s), fill=ORANGE)
    d.rectangle((x - 7 * s, y + 26 * s, x + 7 * s, y + 120 * s), fill=GREY)
    d.rounded_rectangle((x - 26 * s, y + 120 * s, x + 26 * s, y + 400 * s), radius=int(12 * s), fill=col)
    d.rounded_rectangle((x - 80 * s, y + 400 * s, x + 80 * s, y + 424 * s), radius=int(10 * s), fill=GREY)


def wrench(d, x, y, s=1.0, col=GREY):
    d.line((x, y, x + 180 * s, y + 180 * s), fill=col, width=int(30 * s))
    d.ellipse((x - 44 * s, y - 44 * s, x + 44 * s, y + 44 * s), fill=col)
    d.ellipse((x + 136 * s, y + 136 * s, x + 224 * s, y + 224 * s), fill=col)


def bag(d, x, y, w=260, h=200, col=NAVY):
    d.arc((x + 60, y - 70, x + w - 60, y + 70), 180, 360, fill=col, width=14)
    d.rounded_rectangle((x, y, x + w, y + h), radius=36, fill=col)
    d.rounded_rectangle((x + 30, y + 70, x + w - 30, y + 92), radius=10, fill=ORANGE)


def s1(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    p = prog(t, 0.1, 0.7)
    if p > 0:
        x = -300 + int(840 * p)
        wheel(d, x, 1180, 250, t * 2.2)
        d.rectangle((0, 1440, W, 1452), fill=ORANGE)
    text(img, "自転車用品、", 400, 132, WHITE, t, 0.0)
    text(img, "どこに置いてる？", 590, 118, ORANGE, t, 0.35)
    return img


def s2(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    d = ImageDraw.Draw(img)
    text(img, "ヘルメット・空気入れ・工具…", 330, 66, WHITE, t, 0.0, black=False)
    text(img, "玄関がいっぱい", 480, 128, NAVY, t, 0.25)
    p = prog(t, 0.5, 0.4)
    if p > 0:
        d.rounded_rectangle((70, 640, 1010, 1300), radius=50, fill=CREAM)
    items = [(0.7, lambda o: helmet(d, 120, 1010 + o, 0.95)),
             (0.9, lambda o: pump(d, 500, 800 + o, 1.0)),
             (1.1, lambda o: wheel(d, 760, 900 + o, 170, 0.3, tire=NAVY, spoke=GREY, w=20)),
             (1.3, lambda o: wrench(d, 180, 720 + o, 0.9)),
             (1.5, lambda o: bag(d, 640, 1070 + o, 300, 180, NAVY2))]
    for st, fn in items:
        q = prog(t, st, 0.4)
        if q > 0:
            fn(-int((1 - q) * 250))
    pill(img, "乗らない日も場所をとる", 1430, 72, NAVY, WHITE, t, 1.9, padx=48, pady=26)
    return img


def s3(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    text(img, "使わない間は", 330, 92, NAVY, t, 0.0, black=False)
    text(img, "まとめて預ける", 490, 136, DEEP, t, 0.3)
    p = prog(t, 0.7, 0.5)
    if p > 0:
        # storage unit with door sliding up
        d.rounded_rectangle((240, 700, 840, 1320), radius=30, fill=NAVY)
        d.rectangle((290, 760, 790, 1320), fill=SOFT)
        helmet(d, 320, 1170, 0.5)
        pump(d, 560, 1010, 0.7)
        bag(d, 630, 1160, 150, 150, NAVY2)
        wrench(d, 330, 1000, 0.5)
        dh = int(560 * (1 - prog(t, 1.2, 0.8) * 0.72))
        d.rectangle((290, 760, 790, 760 + dh), fill=SKY)
        for yy in range(790, 760 + dh, 60):
            d.line((290, yy, 790, yy), fill=WHITE, width=4)
    text(img, "玄関も部屋もすっきり", 1450, 70, NAVY, t, 2.0)
    return img


def s4(t):
    img = Image.new("RGBA", (W, H), NAVY2 + (255,))
    text(img, "週末の朝も", 320, 84, WHITE, t, 0.0, black=False)
    text(img, "サッと取り出せる", 460, 112, ORANGE, t, 0.2)
    cards = [("24時間365日", "出し入れ自由"), ("池ノ上駅から", "徒歩30秒"),
             ("冷暖房・除湿機", "完備の屋内型"), ("防犯カメラ・SECOM", "ICカードキー")]
    for i, (a, b) in enumerate(cards):
        q = prog(t, 0.6 + i * 0.3)
        if q <= 0:
            continue
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(layer)
        cx = 290 + (i % 2) * 500
        y = 640 + (i // 2) * 420 + int((1 - q) * 80)
        bg = CREAM if i in (0, 3) else ORANGE
        fg = NAVY if i in (0, 3) else WHITE
        dl.rounded_rectangle((cx - 230, y, cx + 230, y + 370), radius=44, fill=bg)
        dl.ellipse((cx - 50, y + 36, cx + 50, y + 136), fill=NAVY)
        dl.line((cx - 24, y + 88, cx - 6, y + 106, cx + 26, y + 68), fill=WHITE, width=10)
        dl.text((cx, y + 210), a, font=font(48 if len(a) < 9 else 40), fill=fg, anchor="mm")
        dl.text((cx, y + 290), b, font=font(56), fill=fg, anchor="mm")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
        img.alpha_composite(layer)
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), SOFT + (255,))
    d = ImageDraw.Draw(img)
    text(img, "自転車用品の置き場所に", 320, 66, NAVY, t, 0.0, black=False)
    p = prog(t, 0.25, 0.45)
    if p > 0:
        w = int(470 * p)
        d.rounded_rectangle((540 - w, 440, 540 + w, 960), radius=60, fill=NAVY)
    text(img, "DSトランクルーム", 610, 100, WHITE, t, 0.5)
    text(img, "代沢", 800, 156, ORANGE, t, 0.65)
    text(img, "池ノ上駅から徒歩30秒", 1090, 72, NAVY, t, 0.95)
    pill(img, "24時間WEB内覧予約", 1270, 82, ORANGE, WHITE, t, 1.3, padx=48, pady=34)
    text(img, "プロフィールのリンクから", 1450, 54, GREY, t, 1.6, black=False)
    return img


M.SCENES = [(s1, 3.3), (s2, 3.7), (s3, 3.5), (s4, 4.1), (s5, 3.8)]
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
