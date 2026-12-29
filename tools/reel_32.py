"""Reel 32: 留学（留学中の部屋の荷物・実家に送る？処分する？・帰国する日まで預ける）."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
SKYBG = (222, 236, 248)
DEEP = (236, 120, 20)
LIGHT = (190, 200, 220)


def plane(img, cx, cy, size, ang, body=WHITE, wing=NAVY):
    s = size
    L = Image.new("RGBA", (s * 2, s * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    c = s
    d.polygon([(c - s * .15, c), (c - s * .45, c - s * .62), (c - s * .25, c - s * .62), (c + s * .25, c)], fill=wing)
    d.polygon([(c - s * .15, c), (c - s * .45, c + s * .62), (c - s * .25, c + s * .62), (c + s * .25, c)], fill=wing)
    d.polygon([(c - s * .72, c), (c - s * .9, c - s * .3), (c - s * .76, c - s * .3), (c - s * .55, c)], fill=wing)
    d.polygon([(c - s * .72, c), (c - s * .9, c + s * .3), (c - s * .76, c + s * .3), (c - s * .55, c)], fill=wing)
    d.rounded_rectangle((c - s * .85, c - s * .11, c + s * .85, c + s * .11), radius=int(s * .11), fill=body, outline=wing, width=max(4, s // 40))
    for k in range(5):
        x = c - s * .3 + k * s * .2
        d.ellipse((x - s * .03, c - s * .035, x + s * .03, c + s * .035), fill=wing)
    L = L.rotate(ang, resample=Image.BICUBIC)
    img.alpha_composite(L, (int(cx - s), int(cy - s)))


def cloud(d, x, y, k=1.0):
    for dx, dy, r in [(0, 0, 60), (70, -30, 75), (150, 0, 62), (75, 20, 70)]:
        d.ellipse((x + (dx - r) * k, y + (dy - r) * k, x + (dx + r) * k, y + (dy + r) * k), fill=WHITE)


def s1(t):
    img = Image.new("RGBA", (W, H), SKYBG + (255,))
    d = ImageDraw.Draw(img)
    cloud(d, 120 + t * 12, 960)
    cloud(d, 760 - t * 10, 1330, 1.2)
    cloud(d, 640 + t * 8, 880, 0.7)
    p = prog(t, 0.4, 1.4)
    if p > 0:
        x = -200 + p * 800
        y = 1330 - p * 240
        for i in range(9):
            q = i / 9
            if q < p - 0.08:
                xx = -200 + q * 800
                yy = 1330 - q * 240
                d.ellipse((xx - 9, yy - 9, xx + 9, yy + 9), fill=ORANGE)
        plane(img, x, y, 230, 17)
    text(img, "留学中、", 340, 150, DEEP, t, 0.0)
    text(img, "部屋の荷物", 520, 124, NAVY, t, 0.3)
    text(img, "どうする？", 690, 124, NAVY, t, 0.5)
    return img


def truck(d, cx, cy):
    d.rounded_rectangle((cx - 80, cy - 50, cx + 20, cy + 30), radius=8, fill=NAVY)
    d.polygon([(cx + 26, cy - 20), (cx + 62, cy - 20), (cx + 84, cy + 4), (cx + 84, cy + 30), (cx + 26, cy + 30)], fill=ORANGE)
    for x in (cx - 46, cx + 50):
        d.ellipse((x - 20, cy + 16, x + 20, cy + 56), fill=NAVY, outline=WHITE, width=6)


def bin_(d, cx, cy):
    d.rounded_rectangle((cx - 58, cy - 52, cx + 58, cy - 34), radius=6, fill=NAVY)
    d.rectangle((cx - 18, cy - 68, cx + 18, cy - 52), fill=NAVY)
    d.polygon([(cx - 48, cy - 26), (cx + 48, cy - 26), (cx + 38, cy + 62), (cx - 38, cy + 62)], fill=NAVY)
    for x in (-18, 0, 18):
        d.line((cx + x, cy - 10, cx + x, cy + 46), fill=WHITE, width=6)


def s2(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    text(img, "部屋を引き払うとき…", 340, 72, WHITE, t, 0.0, black=False)
    rows = [(truck, "実家に送る？", 0.4), (bin_, "処分する？", 1.0)]
    for i, (ic, a, st) in enumerate(rows):
        q = prog(t, st)
        if q <= 0:
            continue
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(layer)
        y = 500 + i * 330
        off = int((1 - q) * 140) * (1 if i == 0 else -1)
        dl.rounded_rectangle((80 + off, y, 1000 + off, y + 270), radius=48, fill=CREAM)
        dl.ellipse((130 + off, y + 35, 330 + off, y + 235), fill=WHITE, outline=ORANGE, width=8)
        ic(dl, 230 + off, y + 135)
        dl.text((390 + off, y + 135), a, font=font(88), fill=NAVY, anchor="lm")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
        img.alpha_composite(layer)
    text(img, "どちらも", 1250, 84, WHITE, t, 1.7)
    text(img, "悩みます…", 1400, 120, ORANGE, t, 1.9)
    return img


def s3(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    text(img, "帰国する日まで", 330, 96, NAVY, t, 0.0)
    text(img, "預ける", 520, 190, DEEP, t, 0.25)
    p = prog(t, 0.7, 0.5)
    if p > 0:
        x0, x1, y = 150, 930, 800
        d.line((x0, y, x0 + (x1 - x0) * p, y), fill=NAVY, width=10)
        d.ellipse((x0 - 26, y - 26, x0 + 26, y + 26), fill=NAVY)
        d.text((x0 + 10, y + 75), "出発", font=font(54), fill=NAVY, anchor="mm")
        if p > 0.98:
            d.ellipse((x1 - 26, y - 26, x1 + 26, y + 26), fill=ORANGE)
            d.text((x1 - 10, y + 75), "帰国", font=font(54), fill=DEEP, anchor="mm")
            q = prog(t, 1.2, 2.0)
            plane(img, x0 + (x1 - x0) * q, y - 70, 90, 0, body=WHITE, wing=ORANGE)
    q = prog(t, 1.3)
    if q > 0:
        o = int((1 - q) * 80)
        d = ImageDraw.Draw(img)
        d.rounded_rectangle((250, 930 + o, 830, 1330 + o), radius=40, fill=WHITE, outline=NAVY, width=8)
        box(d, 300, 1130 + o, 180, 150)
        box(d, 500, 1130 + o, 180, 150)
        box(d, 400, 980 + o, 180, 150)
        d.rounded_rectangle((700, 1020 + o, 790, 1280 + o), radius=14, fill=NAVY)
        d.ellipse((728, 1140 + o, 748, 1160 + o), fill=ORANGE)
    text(img, "荷物はそのまま、お留守番", 1440, 68, NAVY, t, 2.0)
    return img


def tick(d, cx, cy, r, bg=NAVY):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=bg)
    d.line((cx - r * .45, cy + r * .02, cx - r * .1, cy + r * .36, cx + r * .48, cy - r * .32), fill=WHITE, width=max(6, int(r * .2)))


def s4(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    text(img, "預けている間も", 320, 84, WHITE, t, 0.0)
    text(img, "安心", 480, 160, NAVY, t, 0.25)
    rows = ["冷暖房・除湿機完備の屋内型", "防犯カメラ 24時間監視", "SECOM導入・ICカードキー", "池ノ上駅から徒歩30秒"]
    for i, a in enumerate(rows):
        q = prog(t, 0.7 + i * 0.3)
        if q <= 0:
            continue
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(layer)
        y = 650 + i * 212 + int((1 - q) * 60)
        dl.rounded_rectangle((60, y, 1020, y + 180), radius=90, fill=WHITE)
        tick(dl, 150, y + 90, 54)
        dl.text((235, y + 88), a, font=font(54), fill=NAVY, anchor="lm")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
        img.alpha_composite(layer)
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "留学前の荷物の置き場所に", 320, 68, WHITE, t, 0.0, black=False)
    p = prog(t, 0.25, 0.45)
    if p > 0:
        wd = int(480 * p)
        d.rounded_rectangle((540 - wd, 420, 540 + wd, 960), radius=60, fill=CREAM)
    text(img, "DSトランクルーム", 560, 100, NAVY, t, 0.5)
    text(img, "代沢", 800, 170, ORANGE, t, 0.65)
    text(img, "池ノ上駅から徒歩30秒", 1090, 72, WHITE, t, 0.95)
    pill(img, "24時間WEB内覧予約", 1270, 82, ORANGE, WHITE, t, 1.3, padx=48, pady=34)
    text(img, "プロフィールのリンクから", 1450, 54, LIGHT, t, 1.6, black=False)
    return img


M.SCENES = [(s1, 3.4), (s2, 3.6), (s3, 3.8), (s4, 4.0), (s5, 3.8)]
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
