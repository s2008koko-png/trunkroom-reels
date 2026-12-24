"""Reel 27: 釣り道具（長い竿・クーラーボックスで玄関がいっぱい・釣りに行かない間は預ける）."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
SOFT = (255, 226, 190)
NAVY2 = (34, 56, 94)
DEEP = (236, 120, 20)
SKY = (150, 190, 225)


def fish(d, cx, cy, s, col):
    d.ellipse((cx - 70 * s, cy - 34 * s, cx + 50 * s, cy + 34 * s), fill=col)
    d.polygon([(cx + 40 * s, cy), (cx + 95 * s, cy - 40 * s), (cx + 95 * s, cy + 40 * s)], fill=col)
    d.ellipse((cx - 48 * s, cy - 14 * s, cx - 32 * s, cy + 2 * s), fill=WHITE)


def rod(d, x0, y0, x1, y1, col, w=14):
    d.line((x0, y0, x1, y1), fill=col, width=w)
    hx, hy = x0 + (x1 - x0) * 0.16, y0 + (y1 - y0) * 0.16
    d.line((x0, y0, hx, hy), fill=ORANGE, width=w + 10)
    d.ellipse((hx - 26, hy - 26, hx + 26, hy + 26), fill=col)
    d.ellipse((hx - 10, hy - 10, hx + 10, hy + 10), fill=WHITE)


def cooler(d, x, y, w=340, h=250):
    d.rounded_rectangle((x, y + 50, x + w, y + h), radius=22, fill=SKY)
    d.rounded_rectangle((x - 12, y, x + w + 12, y + 70), radius=22, fill=WHITE)
    d.rounded_rectangle((x + w // 2 - 46, y + 96, x + w // 2 + 46, y + 132), radius=10, fill=WHITE)
    d.arc((x + 50, y - 60, x + w - 50, y + 60), 180, 360, fill=GREY, width=12)


def tackle(d, x, y, w=210, h=150):
    d.rounded_rectangle((x, y, x + w, y + h), radius=16, fill=ORANGE)
    d.rectangle((x, y + 44, x + w, y + 54), fill=DEEP)
    d.rounded_rectangle((x + w // 2 - 22, y + 30, x + w // 2 + 22, y + 72), radius=8, fill=CREAM)
    d.arc((x + 60, y - 36, x + w - 60, y + 36), 180, 360, fill=DEEP, width=10)


def s1(t):
    img = Image.new("RGBA", (W, H), SOFT + (255,))
    d = ImageDraw.Draw(img)
    text(img, "釣り道具、", 370, 136, NAVY, t, 0.0)
    text(img, "どこに置いてる？", 550, 112, DEEP, t, 0.35)
    p = prog(t, 0.7, 0.6)
    if p > 0:
        tx, ty = 200 + int(600 * p), 1420 - int(680 * p)
        rod(d, 200, 1420, tx, ty, NAVY)
        q = prog(t, 1.3, 0.5)
        if q > 0:
            sw = math.sin(t * 2.6) * 46
            ex, ey = tx + sw, ty + 380 * q
            d.line((tx, ty, ex, ey), fill=GREY, width=4)
            fish(d, ex + 10, ey + 40, 1.25, NAVY2)
    for i in range(6):
        x = i * 200 - 60 + int(30 * math.sin(t * 2 + i))
        d.arc((x, 1440, x + 200, 1510), 180, 360, fill=SKY, width=12)
    return img


def s2(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "長い竿に", 330, 96, WHITE, t, 0.0, black=False)
    text(img, "クーラーボックス", 480, 112, ORANGE, t, 0.25)
    d.rectangle((60, 1330, 1020, 1342), fill=NAVY2)
    for i, (x0, x1, y1) in enumerate([(130, 215, 650), (205, 300, 700), (290, 360, 760)]):
        p = prog(t, 0.6 + i * 0.15, 0.4)
        if p > 0:
            rod(d, x0, 1330, x0 + (x1 - x0) * p, 1330 - (1330 - y1) * p, CREAM, 12)
    p = prog(t, 1.1, 0.4)
    if p > 0:
        cooler(d, 430, 1080 - int((1 - p) * 900))
    p = prog(t, 1.35, 0.4)
    if p > 0:
        tackle(d, 800, 1180 - int((1 - p) * 900))
        tackle(d, 820, 1030 - int((1 - p) * 1100), 170, 150)
    text(img, "玄関がいっぱい…", 1450, 78, SOFT, t, 1.8, black=False)
    return img


def s3(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    text(img, "釣りに行かない間は", 330, 88, NAVY, t, 0.0, black=False)
    text(img, "預ける", 510, 176, ORANGE, t, 0.3)
    # storage room with door sliding open
    p = prog(t, 0.7, 0.5)
    if p > 0:
        oy = int((1 - p) * 80)
        d.rounded_rectangle((250, 700 + oy, 830, 1340 + oy), radius=30, fill=NAVY)
        d.rectangle((300, 760 + oy, 780, 1340 + oy), fill=SOFT)
        q = prog(t, 1.3, 0.5)
        if q > 0:
            layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
            dl = ImageDraw.Draw(layer)
            rod(dl, 350, 1330, 400, 820, NAVY2, 12)
            rod(dl, 410, 1330, 450, 860, NAVY2, 12)
            cooler(dl, 490, 1130, 250, 200)
            tackle(dl, 530, 990, 170, 120)
            layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
            img.alpha_composite(layer)
            d = ImageDraw.Draw(img)
        k = prog(t, 1.9, 0.6)
        dh = int(580 * (1 - k))
        if dh > 0:
            d.rectangle((300, 760 + oy, 780, 760 + oy + dh), fill=NAVY2)
            for yy in range(760 + oy + 40, 760 + oy + dh, 60):
                d.line((300, yy, 780, yy), fill=NAVY, width=6)
    pill(img, "玄関すっきり", 1450, 80, NAVY, WHITE, t, 2.3, padx=48, pady=26)
    return img


def s4(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    text(img, "早朝でも、", 320, 84, NAVY, t, 0.0)
    text(img, "サッと取り出せる", 440, 100, WHITE, t, 0.2)
    cards = [("24時間365日", "出し入れ自由"), ("駅徒歩30秒", "池ノ上駅から"),
             ("冷暖房・除湿機", "完備の屋内型"), ("防犯カメラ", "SECOM・ICカードキー")]
    for i, (a, b) in enumerate(cards):
        q = prog(t, 0.5 + i * 0.3)
        if q <= 0:
            continue
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(layer)
        x = 70 + (i % 2) * 480
        y = 580 + (i // 2) * 370 + int((1 - q) * 80)
        dl.rounded_rectangle((x, y, x + 460, y + 330), radius=40, fill=WHITE if i in (0, 3) else NAVY)
        fg = NAVY if i in (0, 3) else WHITE
        dl.ellipse((x + 200, y + 36, x + 260, y + 96), fill=ORANGE)
        dl.text((x + 230, y + 66), str(i + 1), font=font(38), fill=WHITE, anchor="mm")
        dl.text((x + 230, y + 170), a, font=font(58), fill=fg, anchor="mm")
        dl.text((x + 230, y + 256), b, font=font(38, False), fill=GREY if i in (0, 3) else SOFT, anchor="mm")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
        img.alpha_composite(layer)
    text(img, "世田谷区代沢の屋内型", 1440, 62, WHITE, t, 1.9, black=False)
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    text(img, "釣り道具の置き場所に", 330, 72, NAVY, t, 0.0, black=False)
    p = prog(t, 0.25, 0.45)
    if p > 0:
        d.rounded_rectangle((60, 450, 60 + int(960 * p), 960), radius=60, fill=NAVY)
    text(img, "DSトランクルーム", 610, 100, WHITE, t, 0.5)
    text(img, "代沢", 800, 156, ORANGE, t, 0.65)
    text(img, "池ノ上駅から徒歩30秒", 1090, 72, NAVY, t, 0.95)
    pill(img, "24時間WEB内覧予約", 1270, 82, ORANGE, WHITE, t, 1.3, padx=48, pady=34)
    text(img, "プロフィールのリンクから", 1450, 54, GREY, t, 1.6, black=False)
    return img


M.SCENES = [(s1, 3.4), (s2, 3.6), (s3, 3.8), (s4, 4.0), (s5, 3.6)]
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
