"""Reel 17: 同棲・結婚（ふたり暮らしで荷物もふたり分・どちらも捨てずに預ける）."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
LINE = (232, 220, 200)
NAVY2 = (40, 62, 100)
PINK = (240, 120, 120)


def heart(d, cx, cy, r, col):
    d.ellipse((cx - 2 * r, cy - r, cx, cy + r), fill=col)
    d.ellipse((cx, cy - r, cx + 2 * r, cy + r), fill=col)
    d.polygon([(cx - 2 * r + r * 0.14, cy + r * 0.5), (cx + 2 * r - r * 0.14, cy + r * 0.5), (cx, cy + r * 2.5)], fill=col)


def stack(d, x, y, col, n=3, w=250, h=150):
    """Stack of n boxes, bottom edge at y, with a coloured label."""
    for i in range(n):
        ww = w - i * 30
        xx = x + i * 15
        yy = y - (i + 1) * h
        box(d, xx, yy, ww, h - 8)
        d.rounded_rectangle((xx + 20, yy + h // 2, xx + 90, yy + h // 2 + 40), radius=8, fill=col)


def person(d, cx, cy, col, s=1.0):
    k = lambda v: int(v * s)
    d.ellipse((cx - k(46), cy - k(150), cx + k(46), cy - k(58)), fill=col)
    d.pieslice((cx - k(86), cy - k(40), cx + k(86), cy + k(180)), 180, 360, fill=col)


def s1(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    d = ImageDraw.Draw(img)
    d.rectangle((0, 1500, W, H), fill=(240, 122, 16))
    text(img, "同棲・結婚で", 320, 90, WHITE, t, 0.0, black=False)
    text(img, "ふたり暮らし", 480, 150, NAVY, t, 0.25)
    text(img, "荷物も", 680, 110, WHITE, t, 0.55)
    text(img, "ふたり分に？", 830, 130, WHITE, t, 0.75)
    p = prog(t, 0.9, 0.6)
    if p > 0:
        gap = int((1 - p) * 420)
        stack(d, 110 - gap, 1500, NAVY)
        stack(d, 720 + gap, 1500, WHITE)
        if p > 0.95:
            b = 1 + 0.08 * math.sin(t * 6)
            heart(d, 540, 1300, int(38 * b), PINK)
    return img


def card(img, t, st, x, lab, draw):
    q = prog(t, st)
    if q <= 0:
        return
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    off = int((1 - q) * 100)
    d.rounded_rectangle((90, x + off, 990, x + 230 + off), radius=40, fill=CREAM)
    d.ellipse((130, x + 25 + off, 310, x + 205 + off), fill=NAVY2)
    draw(d, 220, x + 115 + off)
    d.text((370, x + 115 + off), lab, font=font(76), fill=NAVY, anchor="lm")
    d.text((940, x + 115 + off), "×2", font=font(70), fill=ORANGE, anchor="rm")
    layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
    img.alpha_composite(layer)


def ic_hanger(d, cx, cy):
    d.arc((cx - 16, cy - 62, cx + 16, cy - 30), 180, 90, fill=WHITE, width=8)
    d.line((cx, cy - 30, cx - 62, cy + 30), fill=WHITE, width=9)
    d.line((cx, cy - 30, cx + 62, cy + 30), fill=WHITE, width=9)
    d.line((cx - 62, cy + 30, cx + 62, cy + 30), fill=WHITE, width=9)


def ic_racket(d, cx, cy):
    d.ellipse((cx - 40, cy - 66, cx + 40, cy + 14), outline=WHITE, width=9)
    d.line((cx, cy + 14, cx, cy + 66), fill=WHITE, width=12)
    d.ellipse((cx + 34, cy + 30, cx + 62, cy + 58), fill=ORANGE)


def ic_frame(d, cx, cy):
    d.rounded_rectangle((cx - 56, cy - 46, cx + 56, cy + 46), radius=8, outline=WHITE, width=9)
    d.polygon([(cx - 40, cy + 30), (cx - 8, cy - 10), (cx + 14, cy + 14), (cx + 26, cy + 2), (cx + 42, cy + 30)], fill=WHITE)
    d.ellipse((cx + 14, cy - 30, cx + 34, cy - 10), fill=ORANGE)


def s2(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    text(img, "気づけば部屋が", 320, 90, WHITE, t, 0.0, black=False)
    text(img, "モノでいっぱい", 470, 130, ORANGE, t, 0.25)
    card(img, t, 0.6, 640, "服", ic_hanger)
    card(img, t, 0.9, 910, "趣味の道具", ic_racket)
    card(img, t, 1.2, 1180, "思い出の品", ic_frame)
    return img


def s3(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    text(img, "どちらも捨てずに", 330, 96, NAVY, t, 0.0, black=False)
    text(img, "預ける", 520, 210, ORANGE, t, 0.25)
    text(img, "という選択", 710, 110, NAVY, t, 0.5)
    p = prog(t, 0.8, 0.5)
    if p > 0:
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(layer)
        # two people
        person(dl, 230, 1280, NAVY)
        person(dl, 420, 1280, ORANGE)
        dl.rectangle((120, 1278, 530, 1470), fill=CREAM)
        dl.rounded_rectangle((120, 1280, 530, 1296), radius=8, fill=LINE)
        # arrow
        k = prog(t, 1.2, 0.5)
        x1 = 570 + int(130 * k)
        dl.line((570, 1180, x1, 1180), fill=GREY, width=14)
        dl.polygon([(x1, 1150), (x1 + 44, 1180), (x1, 1210)], fill=GREY)
        # storage unit
        dl.rounded_rectangle((770, 1000, 990, 1290), radius=18, fill=NAVY)
        dl.rectangle((796, 1040, 964, 1290), fill=NAVY2)
        for i in range(5):
            dl.line((796, 1080 + i * 44, 964, 1080 + i * 44), fill=NAVY, width=6)
        dl.ellipse((866, 1244, 894, 1272), fill=ORANGE)
        dl.text((325, 1370), "ふたり", font=font(54), fill=NAVY, anchor="mm")
        dl.text((880, 1370), "トランクルーム", font=font(40), fill=NAVY, anchor="mm")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * p)))
        img.alpha_composite(layer)
    return img


def check(img, t, st, cy, a, b):
    q = prog(t, st)
    if q <= 0:
        return
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    off = int((1 - q) * 80)
    cx = 170
    d.ellipse((cx - 62, cy - 62 + off, cx + 62, cy + 62 + off), fill=ORANGE)
    d.line((cx - 30, cy + off, cx - 8, cy + 24 + off), fill=WHITE, width=14)
    d.line((cx - 8, cy + 24 + off, cx + 32, cy - 24 + off), fill=WHITE, width=14)
    d.text((270, cy - 30 + off), a, font=font(60), fill=WHITE, anchor="lm")
    d.text((270, cy + 44 + off), b, font=font(42, False), fill=(190, 200, 220), anchor="lm")
    d.line((270, cy + 96 + off, 990, cy + 96 + off), fill=NAVY2, width=4)
    layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
    img.alpha_composite(layer)


def s4(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    text(img, "大切なモノも安心", 330, 90, WHITE, t, 0.0, black=False)
    text(img, "屋内型", 490, 170, ORANGE, t, 0.25)
    check(img, t, 0.6, 740, "冷暖房・除湿機完備", "世田谷区代沢")
    check(img, t, 0.9, 950, "池ノ上駅から徒歩30秒", "お出かけ前にサッと")
    check(img, t, 1.2, 1160, "24時間365日 出し入れ自由", "ICカードキーで入室")
    check(img, t, 1.5, 1370, "防犯カメラ24時間監視", "SECOM導入")
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    d = ImageDraw.Draw(img)
    text(img, "ふたりの部屋を", 330, 96, WHITE, t, 0.0, black=False)
    text(img, "広々と", 500, 180, NAVY, t, 0.25)
    for i, (x, y, r) in enumerate([(150, 500, 26), (930, 480, 20)]):
        if prog(t, 0.4 + i * 0.2, 0.3) > 0:
            heart(d, x, y + int(math.sin(t * 2.5 + i) * 8), r, WHITE)
    p = prog(t, 0.6, 0.4)
    if p > 0:
        d.rounded_rectangle((90, 700, 990, 1340), radius=50, fill=CREAM)
    text(img, "まずは内覧から", 820, 92, NAVY, t, 0.65)
    pill(img, "24時間WEB内覧予約", 1000, 76, NAVY, WHITE, t, 0.9, padx=44, pady=32)
    text(img, "DSトランクルーム代沢", 1180, 80, NAVY, t, 1.15)
    text(img, "池ノ上駅から徒歩30秒", 1270, 50, GREY, t, 1.35, black=False)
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
