"""Reel 31: 季節家電（扇風機・ヒーターは出番の季節だけ家に／使わない間は預ける）."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
SKYBG = (222, 236, 248)
DEEP = (236, 120, 20)
SKY = (150, 190, 225)
RED = (240, 96, 60)


def fan(d, cx, cy, r, ang, col=WHITE, blade=SKY, bg=NAVY):
    d.line((cx, cy + r, cx, cy + int(r * 1.75)), fill=col, width=max(8, r // 9))
    d.rounded_rectangle((cx - int(r * .7), cy + int(r * 1.7), cx + int(r * .7), cy + int(r * 1.92)), radius=16, fill=col)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=bg, outline=col, width=max(8, r // 10))
    for k in range(3):
        a = ang + k * 120
        d.pieslice((cx - int(r * .8), cy - int(r * .8), cx + int(r * .8), cy + int(r * .8)), a, a + 62, fill=blade)
    d.ellipse((cx - r // 6, cy - r // 6, cx + r // 6, cy + r // 6), fill=col)


def heater(d, x, y, w, h, glow=1.0, body=WHITE, edge=NAVY):
    d.rounded_rectangle((x, y, x + w, y + h), radius=26, fill=body, outline=edge, width=8)
    n = 4
    for i in range(n):
        yy = y + int(h * (0.2 + i * 0.17))
        c = tuple(int(200 + (v - 200) * glow) for v in RED)
        d.rounded_rectangle((x + int(w * .14), yy, x + int(w * .86), yy + int(h * .08)), radius=8, fill=c)
    d.rectangle((x + int(w * .12), y + h, x + int(w * .24), y + h + 22), fill=edge)
    d.rectangle((x + int(w * .76), y + h, x + int(w * .88), y + h + 22), fill=edge)


def snow(d, t, n=14):
    for i in range(n):
        x = (i * 173 + 60) % W
        y = int((i * 311 + t * (90 + (i % 4) * 30)) % 620) + 870
        r = 7 + (i % 3) * 3
        d.ellipse((x - r, y - r, x + r, y + r), fill=(60, 84, 124))


def s1(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    snow(d, t)
    p = prog(t, 0.5, 0.6)
    if p > 0:
        fan(d, 540, int(1090 + (1 - p) * 500), 190, 20)
    text(img, "扇風機、", 340, 150, ORANGE, t, 0.0)
    text(img, "冬はどこに", 520, 120, WHITE, t, 0.3)
    text(img, "置いてますか？", 680, 120, WHITE, t, 0.5)
    return img


def s2(t):
    img = Image.new("RGBA", (W, H), SKYBG + (255,))
    pill(img, "季節家電", 330, 64, NAVY, WHITE, t, 0.0, padx=46, pady=22)
    text(img, "出番は、", 510, 110, NAVY, t, 0.25)
    text(img, "その季節だけ", 670, 132, DEEP, t, 0.45)
    d = ImageDraw.Draw(img)
    # year strip: 4 seasons
    names = ["春", "夏", "秋", "冬"]
    for i, s in enumerate(names):
        p = prog(t, 0.9 + i * 0.18)
        if p <= 0:
            continue
        x = 80 + i * 235
        y = 860 + int((1 - p) * 60)
        on = (i == 1 and prog(t, 1.9) > 0)
        d.rounded_rectangle((x, y, x + 215, y + 330), radius=30, fill=ORANGE if on else WHITE, outline=NAVY, width=6)
        d.text((x + 107, y + 70), s, font=font(72), fill=WHITE if on else NAVY, anchor="mm")
        if on:
            fan(d, x + 107, y + 180, 62, t * 240, col=WHITE, blade=CREAM, bg=ORANGE)
        elif prog(t, 1.9) > 0:
            d.text((x + 107, y + 210), "お休み", font=font(44, False), fill=GREY, anchor="mm")
    text(img, "あとはずっと、場所をとる", 1340, 68, NAVY, t, 2.3)
    return img


def s3(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    d = ImageDraw.Draw(img)
    text(img, "使わない間は", 340, 104, WHITE, t, 0.0)
    text(img, "預ける", 520, 190, NAVY, t, 0.25)
    p = prog(t, 0.7)
    if p > 0:
        o = int((1 - p) * 80)
        d.rounded_rectangle((70, 700 + o, 520, 1330 + o), radius=44, fill=CREAM)
        d.text((295, 770 + o), "夏が終わったら", font=font(46), fill=NAVY, anchor="mm")
        fan(d, 295, 960 + o, 120, t * 60, col=NAVY, blade=SKY, bg=CREAM)
        d.text((295, 1265 + o), "扇風機", font=font(60), fill=DEEP, anchor="mm")
    p = prog(t, 1.2)
    if p > 0:
        o = int((1 - p) * 80)
        d.rounded_rectangle((560, 700 + o, 1010, 1330 + o), radius=44, fill=NAVY)
        d.text((785, 770 + o), "冬が終わったら", font=font(46), fill=WHITE, anchor="mm")
        heater(d, 665, 860 + o, 240, 300, glow=0.5 + 0.5 * math.sin(t * 5) ** 2, edge=(60, 84, 124))
        d.text((785, 1265 + o), "ヒーター", font=font(60), fill=ORANGE, anchor="mm")
    text(img, "使う季節だけ、家に", 1440, 84, WHITE, t, 1.9)
    return img


def tick(d, cx, cy, r, bg=ORANGE):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=bg)
    d.line((cx - r * .45, cy + r * .02, cx - r * .1, cy + r * .36, cx + r * .48, cy - r * .32), fill=WHITE, width=max(6, int(r * .2)))


def s4(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    text(img, "預ける場所も", 330, 84, NAVY, t, 0.0)
    text(img, "快適・安心", 490, 150, DEEP, t, 0.25)
    cells = [("冷暖房・除湿機", "完備の屋内型", NAVY, WHITE), ("24時間365日", "出し入れ自由", WHITE, NAVY),
             ("防犯カメラ", "SECOM・ICカードキー", WHITE, NAVY), ("池ノ上駅から", "徒歩30秒", NAVY, WHITE)]
    for i, (a, b, bg, fg) in enumerate(cells):
        q = prog(t, 0.7 + i * 0.3)
        if q <= 0:
            continue
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(layer)
        x = 70 + (i % 2) * 480
        y = 680 + (i // 2) * 420 + int((1 - q) * 60)
        dl.rounded_rectangle((x, y, x + 460, y + 390), radius=44, fill=bg, outline=NAVY, width=6)
        tick(dl, x + 230, y + 95, 56)
        dl.text((x + 230, y + 220), a, font=font(58 if len(a) < 7 else 52), fill=fg, anchor="mm")
        dl.text((x + 230, y + 305), b, font=font(48 if len(b) < 8 else 38, False), fill=fg, anchor="mm")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
        img.alpha_composite(layer)
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), SKYBG + (255,))
    d = ImageDraw.Draw(img)
    text(img, "季節家電の置き場所に", 320, 72, NAVY, t, 0.0, black=False)
    p = prog(t, 0.25, 0.45)
    if p > 0:
        hgt = int(560 * p)
        d.rounded_rectangle((60, 420, 1020, 420 + hgt), radius=60, fill=NAVY)
        if p > 0.95:
            d.rectangle((60, 690, 1020, 702), fill=ORANGE)
    text(img, "DSトランクルーム", 555, 100, WHITE, t, 0.5)
    text(img, "代沢", 840, 170, ORANGE, t, 0.65)
    text(img, "池ノ上駅から徒歩30秒", 1090, 72, NAVY, t, 0.95)
    pill(img, "24時間WEB内覧予約", 1270, 82, ORANGE, WHITE, t, 1.3, padx=48, pady=34)
    text(img, "プロフィールのリンクから", 1450, 54, GREY, t, 1.6, black=False)
    return img


M.SCENES = [(s1, 3.4), (s2, 3.8), (s3, 3.8), (s4, 3.9), (s5, 3.7)]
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
