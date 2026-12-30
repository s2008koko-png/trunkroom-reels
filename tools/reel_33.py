"""Reel 33: ひな人形・五月人形（出番は年に一度・大きな箱が押し入れを占領・次の季節まで預ける）."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
DEEP = (236, 120, 20)
RED = (196, 52, 52)
PINK = (250, 214, 214)
SKIN = (255, 236, 214)
GOLD = (240, 196, 90)


def doll(d, cx, cy, k, robe, hat):
    # simple seated doll: triangle robe + round head
    d.polygon([(cx - 70 * k, cy + 70 * k), (cx + 70 * k, cy + 70 * k), (cx, cy - 40 * k)], fill=robe)
    d.polygon([(cx - 34 * k, cy + 70 * k), (cx + 34 * k, cy + 70 * k), (cx, cy + 5 * k)], fill=WHITE)
    d.ellipse((cx - 30 * k, cy - 84 * k, cx + 30 * k, cy - 24 * k), fill=SKIN, outline=NAVY, width=4)
    if hat == "crown":
        d.polygon([(cx - 24 * k, cy - 80 * k), (cx - 12 * k, cy - 108 * k), (cx, cy - 86 * k), (cx + 12 * k, cy - 108 * k), (cx + 24 * k, cy - 80 * k)], fill=GOLD)
    else:
        d.rectangle((cx - 9 * k, cy - 118 * k, cx + 9 * k, cy - 80 * k), fill=NAVY)
        d.chord((cx - 30 * k, cy - 86 * k, cx + 30 * k, cy - 40 * k), 180, 360, fill=NAVY)


def stand(img, t, st, x0, y0, w):
    # three-tier red stand with dolls popping in
    d = ImageDraw.Draw(img)
    for i in range(3):
        p = prog(t, st + i * 0.18)
        if p <= 0:
            continue
        inset = (2 - i) * 110
        y = y0 + i * 170
        d.rectangle((x0 + inset, y, x0 + w - inset, y + 170 + (0 if i < 2 else 30)), fill=RED)
        d.rectangle((x0 + inset, y, x0 + w - inset, y + 16), fill=GOLD)
    p = prog(t, st + 0.6)
    if p > 0:
        o = int((1 - p) * 60)
        doll(d, x0 + w / 2 - 95, y0 - 75 + o, 1.0, NAVY, "cap")
        doll(d, x0 + w / 2 + 95, y0 - 75 + o, 1.0, ORANGE, "crown")
    p = prog(t, st + 0.85)
    if p > 0:
        o = int((1 - p) * 60)
        for j in range(3):
            doll(d, x0 + w / 2 - 190 + j * 190, y0 + 110 + o, 0.72, [PINK, WHITE, PINK][j], "none")
    p = prog(t, st + 1.05)
    if p > 0:
        for j in range(4):
            xx = x0 + 150 + j * (w - 300) / 3
            d.ellipse((xx - 34, y0 + 262, xx + 34, y0 + 330), fill=[GOLD, WHITE, PINK, GOLD][j], outline=NAVY, width=4)


def s1(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    # falling petals
    for i in range(9):
        x = (i * 137 + 60) % W
        y = 760 + ((i * 211 + t * (60 + i * 9)) % 820)
        d.ellipse((x - 14, y - 9, x + 14, y + 9), fill=PINK)
    text(img, "ひな人形、", 340, 150, RED, t, 0.0)
    text(img, "飾らない間は", 520, 112, NAVY, t, 0.3)
    text(img, "どこに？", 690, 140, NAVY, t, 0.55)
    stand(img, t, 0.7, 170, 1000, 740)
    return img


def bigbox(d, x, y, w, h, label=None):
    box(d, x, y, w, h)
    if label:
        d.rounded_rectangle((x + w / 2 - 110, y + h * 0.5, x + w / 2 + 110, y + h * 0.5 + 84), radius=12, fill=WHITE, outline=BOXD, width=4)
        d.text((x + w / 2, y + h * 0.5 + 42), label, font=font(48), fill=NAVY, anchor="mm")


def s2(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    d = ImageDraw.Draw(img)
    text(img, "出番は", 330, 96, WHITE, t, 0.0)
    text(img, "年に一度", 500, 176, NAVY, t, 0.25)
    # closet
    p = prog(t, 0.6)
    if p > 0:
        d.rounded_rectangle((130, 680, 950, 1300), radius=24, fill=CREAM, outline=NAVY, width=12)
        d.line((130, 990, 950, 990), fill=NAVY, width=10)
    for (x, y, w, h, lab, st) in [(170, 720, 400, 260, "ひな人形", 0.9), (590, 760, 320, 220, None, 1.1),
                                    (170, 1020, 330, 268, None, 1.3), (520, 1010, 400, 278, "五月人形", 1.5)]:
        q = prog(t, st, 0.35)
        if q > 0:
            bigbox(d, x, y - int((1 - q) * 40), w, h, lab)
    text(img, "大きな箱が", 1390, 84, WHITE, t, 1.8)
    text(img, "押し入れを占領…", 1500, 92, NAVY, t, 2.0)
    return img


def kabuto(d, cx, cy, k):
    d.chord((cx - 90 * k, cy - 90 * k, cx + 90 * k, cy + 90 * k), 180, 360, fill=NAVY)
    d.polygon([(cx - 90 * k, cy), (cx - 150 * k, cy + 50 * k), (cx - 60 * k, cy + 40 * k)], fill=NAVY)
    d.polygon([(cx + 90 * k, cy), (cx + 150 * k, cy + 50 * k), (cx + 60 * k, cy + 40 * k)], fill=NAVY)
    d.rectangle((cx - 90 * k, cy - 6 * k, cx + 90 * k, cy + 14 * k), fill=GOLD)
    d.polygon([(cx - 12 * k, cy - 70 * k), (cx - 110 * k, cy - 190 * k), (cx - 60 * k, cy - 80 * k)], fill=GOLD)
    d.polygon([(cx + 12 * k, cy - 70 * k), (cx + 110 * k, cy - 190 * k), (cx + 60 * k, cy - 80 * k)], fill=GOLD)
    d.ellipse((cx - 20 * k, cy - 80 * k, cx + 20 * k, cy - 40 * k), fill=ORANGE)


def s3(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "次の季節まで", 330, 100, WHITE, t, 0.0)
    text(img, "預ける", 520, 190, ORANGE, t, 0.25)
    for i, (lab, st) in enumerate([("ひな人形も", 0.7), ("五月人形も", 1.1)]):
        q = prog(t, st)
        if q <= 0:
            continue
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(layer)
        x = 70 + i * 490
        o = int((1 - q) * 100)
        dl.rounded_rectangle((x, 720 + o, x + 450, 1250 + o), radius=44, fill=CREAM)
        if i == 0:
            doll(dl, x + 135, 950 + o, 1.15, NAVY, "cap")
            doll(dl, x + 315, 950 + o, 1.15, ORANGE, "crown")
        else:
            kabuto(dl, x + 225, 990 + o, 1.1)
        dl.text((x + 225, 1160 + o), lab, font=font(70), fill=NAVY, anchor="mm")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
        img.alpha_composite(layer)
    text(img, "押し入れは、すっきり", 1420, 84, WHITE, t, 1.7)
    return img


def ico(d, kind, cx, cy):
    d.ellipse((cx - 70, cy - 70, cx + 70, cy + 70), fill=NAVY)
    if kind == "air":
        for i in range(3):
            yy = cy - 28 + i * 28
            d.arc((cx - 48, yy - 16, cx - 4, yy + 16), 180, 360, fill=WHITE, width=8)
            d.arc((cx - 4, yy - 16, cx + 40, yy + 16), 0, 180, fill=WHITE, width=8)
    elif kind == "cam":
        d.rounded_rectangle((cx - 46, cy - 26, cx + 16, cy + 26), radius=8, fill=WHITE)
        d.polygon([(cx + 16, cy - 8), (cx + 48, cy - 26), (cx + 48, cy + 26), (cx + 16, cy + 8)], fill=WHITE)
    elif kind == "card":
        d.rounded_rectangle((cx - 46, cy - 30, cx + 46, cy + 30), radius=10, fill=WHITE)
        d.rectangle((cx - 46, cy - 14, cx + 46, cy - 2), fill=ORANGE)
    else:
        d.ellipse((cx - 44, cy - 44, cx + 44, cy + 44), outline=WHITE, width=8)
        d.line((cx, cy, cx, cy - 28), fill=WHITE, width=8)
        d.line((cx, cy, cx + 22, cy + 10), fill=WHITE, width=8)


def s4(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    text(img, "大切な飾りだから", 320, 84, NAVY, t, 0.0)
    text(img, "置き場所にこだわる", 450, 96, DEEP, t, 0.25)
    cells = [("air", "冷暖房・除湿機", "完備の屋内型"), ("cam", "防犯カメラ", "24時間監視"),
             ("card", "SECOM導入", "ICカードキー"), ("clock", "24時間365日", "出し入れ自由")]
    for i, (k, a, b) in enumerate(cells):
        q = prog(t, 0.7 + i * 0.3)
        if q <= 0:
            continue
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(layer)
        x = 60 + (i % 2) * 490
        y = 620 + (i // 2) * 440 + int((1 - q) * 60)
        dl.rounded_rectangle((x, y, x + 470, y + 400), radius=44, fill=WHITE, outline=ORANGE, width=8)
        ico(dl, k, x + 235, y + 115)
        dl.text((x + 235, y + 250), a, font=font(58), fill=NAVY, anchor="mm")
        dl.text((x + 235, y + 330), b, font=font(50, False), fill=GREY, anchor="mm")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
        img.alpha_composite(layer)
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    d = ImageDraw.Draw(img)
    text(img, "季節の飾りの置き場所に", 320, 72, WHITE, t, 0.0)
    p = prog(t, 0.25, 0.45)
    if p > 0:
        hgt = int(280 * p)
        d.rounded_rectangle((60, 700 - hgt, 1020, 700 + hgt), radius=60, fill=NAVY)
    text(img, "DSトランクルーム", 580, 100, WHITE, t, 0.5)
    text(img, "代沢", 800, 170, ORANGE, t, 0.65)
    text(img, "池ノ上駅から徒歩30秒", 1100, 76, NAVY, t, 0.95)
    pill(img, "24時間WEB内覧予約", 1280, 82, WHITE, NAVY, t, 1.3, padx=48, pady=34)
    text(img, "プロフィールのリンクから", 1450, 54, WHITE, t, 1.6, black=False)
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
