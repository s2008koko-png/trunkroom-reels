"""Reel 16: 楽器（弾かないギター・キーボード・アンプは預けて部屋すっきり）."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
LINE = (232, 220, 200)
SKY = (150, 190, 225)
WOOD = (214, 165, 104)
WOODD = (150, 104, 56)


def guitar(d, cx, cy, s=1.0, body=WOOD):
    """Acoustic guitar, upright; cy = centre of lower body."""
    k = lambda v: int(v * s)
    d.rounded_rectangle((cx - k(26), cy - k(560), cx + k(26), cy - k(120)), radius=k(8), fill=WOODD)
    d.rounded_rectangle((cx - k(44), cy - k(660), cx + k(44), cy - k(545)), radius=k(18), fill=NAVY)
    for i in range(3):
        for sx in (-1, 1):
            d.ellipse((cx + sx * k(52) - k(12), cy - k(640) + i * k(34) - k(12), cx + sx * k(52) + k(12), cy - k(640) + i * k(34) + k(12)), fill=GREY)
    d.ellipse((cx - k(150), cy - k(290), cx + k(150), cy - k(40)), fill=body, outline=WOODD, width=k(8))
    d.ellipse((cx - k(200), cy - k(170), cx + k(200), cy + k(200)), fill=body, outline=WOODD, width=k(8))
    d.ellipse((cx - k(140), cy - k(250), cx + k(140), cy - k(60)), fill=body)
    d.ellipse((cx - k(62), cy - k(120), cx + k(62), cy + k(4)), fill=NAVY)
    d.rounded_rectangle((cx - k(80), cy + k(70), cx + k(80), cy + k(98)), radius=k(8), fill=WOODD)
    for i in range(4):
        x = cx - k(18) + i * k(12)
        d.line((x, cy - k(560), x, cy + k(84)), fill=WHITE, width=max(2, k(3)))


def keyboard(d, x, y, w, h):
    d.rounded_rectangle((x, y, x + w, y + h), radius=18, fill=(40, 62, 100))
    kx, ky, kw, kh = x + 16, y + int(h * 0.36), w - 32, int(h * 0.56)
    d.rectangle((kx, ky, kx + kw, ky + kh), fill=WHITE)
    n = 10
    for i in range(1, n):
        xx = kx + kw * i // n
        d.line((xx, ky, xx, ky + kh), fill=GREY, width=3)
        if i % 7 not in (3, 0):
            d.rectangle((xx - 9, ky, xx + 9, ky + int(kh * 0.6)), fill=NAVY)
    for i in range(3):
        d.ellipse((x + 26 + i * 34, y + 14, x + 46 + i * 34, y + 34), fill=ORANGE)


def amp(d, x, y, w, h):
    d.rounded_rectangle((x + 60, y - 26, x + w - 60, y + 10), radius=12, fill=GREY)
    d.rounded_rectangle((x, y, x + w, y + h), radius=20, fill=(40, 62, 100))
    d.rectangle((x + 16, y + 16, x + w - 16, y + 54), fill=ORANGE)
    for i in range(4):
        d.ellipse((x + 30 + i * 42, y + 24, x + 52 + i * 42, y + 46), fill=WHITE)
    r = min(w, h - 70) // 2 - 16
    cx, cy = x + w // 2, y + 62 + (h - 62) // 2
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GREY)
    d.ellipse((cx - r // 2, cy - r // 2, cx + r // 2, cy + r // 2), fill=NAVY)


def note(d, x, y, col, s=1.0):
    k = lambda v: int(v * s)
    d.ellipse((x - k(30), y - k(22), x + k(30), y + k(22)), fill=col)
    d.rectangle((x + k(20), y - k(130), x + k(30), y), fill=col)
    d.polygon([(x + k(30), y - k(130)), (x + k(84), y - k(96)), (x + k(84), y - k(66)), (x + k(30), y - k(100))], fill=col)


def s1(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    d.rectangle((0, 1560, W, H), fill=LINE)
    text(img, "弾かなくなった", 330, 96, NAVY, t, 0.0, black=False)
    text(img, "楽器、", 500, 180, ORANGE, t, 0.25)
    text(img, "部屋で場所を", 700, 110, NAVY, t, 0.55)
    text(img, "とっていませんか？", 840, 100, NAVY, t, 0.75)
    p = prog(t, 0.9, 0.5)
    if p > 0:
        off = int((1 - p) * 500)
        sway = math.sin(t * 2.2) * 6
        guitar(d, 300 + int(sway), 1400 + off, 0.62)
        amp(d, 520, 1250 + off, 270, 310)
        d.rounded_rectangle((830, 1330 + off, 1000, 1560 + off), radius=14, fill=BOX, outline=BOXD, width=6)
        d.line((830, 1400 + off, 1000, 1400 + off), fill=BOXD, width=4)
    return img


def s2(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "使わない間は", 340, 96, WHITE, t, 0.0, black=False)
    text(img, "預ける", 520, 200, ORANGE, t, 0.25)
    text(img, "という選択", 700, 110, WHITE, t, 0.5)
    items = [("ギター", 0.8), ("キーボード", 1.1), ("アンプ", 1.4)]
    for i, (lab, st) in enumerate(items):
        q = prog(t, st)
        if q <= 0:
            continue
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(layer)
        x = 60 + i * 330
        off = int((1 - q) * 100)
        dl.rounded_rectangle((x, 880 + off, x + 300, 1440 + off), radius=40, fill=CREAM)
        cx = x + 150
        if i == 0:
            guitar(dl, cx, 1190 + off, 0.42)
        elif i == 1:
            keyboard(dl, x + 24, 1040 + off, 252, 150)
        else:
            amp(dl, x + 50, 1010 + off, 200, 240)
        dl.text((cx, 1380 + off), lab, font=font(50), fill=NAVY, anchor="mm")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
        img.alpha_composite(layer)
    return img


def s3(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    d = ImageDraw.Draw(img)
    text(img, "預け先は", 320, 90, WHITE, t, 0.0, black=False)
    text(img, "屋内型", 490, 190, NAVY, t, 0.25)
    # room panel with thermometer + drop
    p = prog(t, 0.6, 0.45)
    if p > 0:
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(layer)
        dl.rounded_rectangle((110, 680, 970, 1160), radius=50, fill=WHITE)
        # thermometer
        cx, cy = 330, 920
        dl.rounded_rectangle((cx - 28, cy - 170, cx + 28, cy + 60), radius=28, fill=LINE)
        dl.ellipse((cx - 62, cy + 30, cx + 62, cy + 154), fill=ORANGE)
        hgt = int(150 * prog(t, 0.9, 0.9))
        dl.rounded_rectangle((cx - 14, cy + 60 - hgt, cx + 14, cy + 70), radius=12, fill=ORANGE)
        for i in range(4):
            dl.line((cx + 44, cy - 140 + i * 50, cx + 78, cy - 140 + i * 50), fill=GREY, width=6)
        # drop
        cx, cy = 740, 930
        dl.polygon([(cx, cy - 170), (cx - 96, cy + 6), (cx + 96, cy + 6)], fill=SKY)
        dl.ellipse((cx - 104, cy - 70, cx + 104, cy + 138), fill=SKY)
        dl.arc((cx - 60, cy - 10, cx + 60, cy + 100), 20, 110, fill=WHITE, width=16)
        dl.line((500, 760, 500, 1080), fill=LINE, width=6)
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * p)))
        img.alpha_composite(layer)
    text(img, "冷暖房・除湿機", 1300, 120, WHITE, t, 1.3)
    text(img, "完備", 1450, 120, NAVY, t, 1.55)
    return img


def row(img, t, st, cy, a, b):
    q = prog(t, st)
    if q <= 0:
        return
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    off = int((1 - q) * -120)
    d.rounded_rectangle((90 + off, cy - 100, 990 + off, cy + 100), radius=36, fill=WHITE, outline=LINE, width=5)
    d.rounded_rectangle((90 + off, cy - 100, 118 + off, cy + 100), radius=12, fill=ORANGE)
    d.text((160 + off, cy - 34), a, font=font(64), fill=NAVY, anchor="lm")
    d.text((160 + off, cy + 46), b, font=font(44, False), fill=GREY, anchor="lm")
    layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
    img.alpha_composite(layer)


def s4(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    text(img, "弾きたい日に", 320, 90, NAVY, t, 0.0, black=False)
    text(img, "すぐ取り出せる", 470, 130, ORANGE, t, 0.25)
    for i, (x, st) in enumerate([(170, 0.5), (860, 0.7)]):
        if prog(t, st, 0.3) > 0:
            note(d, x, 700 + int(math.sin(t * 3 + i) * 10), NAVY if i == 0 else ORANGE, 0.9)
    row(img, t, 0.7, 900, "池ノ上駅から徒歩30秒", "世田谷区代沢")
    row(img, t, 1.1, 1130, "24時間365日 出し入れ自由", "ICカードキーで入室")
    row(img, t, 1.5, 1360, "防犯カメラ24時間監視", "SECOM導入")
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    for i, (x, y, c) in enumerate([(150, 420, ORANGE), (900, 380, (60, 84, 124)), (880, 1480, ORANGE), (130, 1460, (60, 84, 124))]):
        if prog(t, 0.2 + i * 0.15, 0.3) > 0:
            note(d, x, y + int(math.sin(t * 2.5 + i) * 8), c, 0.7)
    text(img, "楽器は預けて", 360, 96, WHITE, t, 0.0, black=False)
    text(img, "部屋すっきり", 520, 150, ORANGE, t, 0.25)
    p = prog(t, 0.6, 0.4)
    if p > 0:
        d.rounded_rectangle((90, 720, 990, 1330), radius=50, fill=CREAM)
    text(img, "まずは内覧から", 830, 92, NAVY, t, 0.65)
    pill(img, "24時間WEB内覧予約", 1000, 76, ORANGE, WHITE, t, 0.9, padx=44, pady=32)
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
