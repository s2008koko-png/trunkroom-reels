"""Reel 22: 内覧のすすめ（借りる前に、まず見てみる・内覧でチェックする3つのポイント）."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
SOFT = (255, 226, 190)
NAVY2 = (34, 56, 94)


def badge(img, n, cy, t, start, bg, fg):
    p = prog(t, start, 0.4)
    if p <= 0:
        return
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    r = int(95 * p)
    d.ellipse((540 - r, cy - r, 540 + r, cy + r), fill=bg)
    if p > 0.6:
        d.text((540, cy - 6), str(n), font=font(120), fill=fg, anchor="mm")
    img.alpha_composite(layer)


def s1(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "トランクルーム選び", 340, 84, WHITE, t, 0.0, black=False)
    text(img, "借りる前に", 510, 130, WHITE, t, 0.25)
    text(img, "まず見てみる", 700, 150, ORANGE, t, 0.5)
    # magnifying glass sweeping over a door
    p = prog(t, 0.8, 0.5)
    if p > 0:
        d.rounded_rectangle((390, 960, 690, 1440), radius=18, fill=NAVY2, outline=CREAM, width=10)
        for yy in range(1010, 1400, 56):
            d.line((412, yy, 668, yy), fill=(60, 84, 124), width=6)
        d.ellipse((640, 1190, 668, 1218), fill=ORANGE)
        cx = int(360 + 330 * (0.5 + 0.5 * math.sin((t - 0.8) * 1.9)))
        cy = int(1150 + 60 * math.cos((t - 0.8) * 1.9))
        d.line((cx + 95, cy + 95, cx + 210, cy + 210), fill=ORANGE, width=34)
        d.ellipse((cx - 135, cy - 135, cx + 135, cy + 135), fill=(255, 247, 234, 60), outline=ORANGE, width=22)
        d.arc((cx - 95, cy - 95, cx + 95, cy + 95), 200, 260, fill=WHITE, width=10)
    return img


def s2(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    text(img, "内覧でチェック", 320, 70, GREY, t, 0.0, black=False)
    badge(img, 1, 490, t, 0.15, ORANGE, WHITE)
    text(img, "駅からの近さ", 700, 140, NAVY, t, 0.4)
    # route: station -> curved dotted path -> pin
    y = 1090
    p = prog(t, 0.9, 0.9)
    if p > 0:
        d.rounded_rectangle((90, y - 90, 330, y + 90), radius=26, fill=NAVY)
        d.text((210, y), "駅", font=font(100), fill=WHITE, anchor="mm")
        k = int(9 * p)
        for i in range(k):
            x = 390 + i * 48
            yy = y + int(40 * math.sin(i * 0.8))
            d.ellipse((x - 13, yy - 13, x + 13, yy + 13), fill=ORANGE)
    q = prog(t, 1.7, 0.35)
    if q > 0:
        px, py = 890, y - 40 - int((1 - q) * 200)
        d.ellipse((px - 80, py - 80, px + 80, py + 80), fill=ORANGE)
        d.polygon([(px - 62, py + 50), (px + 62, py + 50), (px, py + 150)], fill=ORANGE)
        d.ellipse((px - 32, py - 32, px + 32, py + 32), fill=CREAM)
    pill(img, "池ノ上駅から徒歩30秒", 1400, 76, NAVY, WHITE, t, 2.0)
    return img


def s3(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    d = ImageDraw.Draw(img)
    text(img, "内覧でチェック", 320, 70, WHITE, t, 0.0, black=False)
    badge(img, 2, 490, t, 0.15, NAVY, WHITE)
    text(img, "室内の空気", 700, 150, WHITE, t, 0.4)
    # air conditioner with flowing waves + droplet
    p = prog(t, 0.8, 0.4)
    if p > 0:
        d.rounded_rectangle((240, 880, 840, 1040), radius=36, fill=CREAM)
        d.rounded_rectangle((290, 990, 790, 1010), radius=10, fill=NAVY)
        d.ellipse((770, 910, 800, 940), fill=ORANGE)
        for i in range(3):
            q = prog(t, 1.1 + i * 0.15, 0.4)
            if q > 0:
                x = 370 + i * 170
                ph = t * 5 + i
                pts = [(x + int(22 * math.sin(ph + k * 0.5)), 1075 + k * 14) for k in range(int(11 * q) + 1)]
                if len(pts) > 1:
                    d.line(pts, fill=WHITE, width=14, joint="curve")
    pill(img, "冷暖房・除湿機完備の屋内型", 1400, 64, WHITE, NAVY, t, 1.9, padx=40)
    return img


def s4(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "内覧でチェック", 320, 70, CREAM, t, 0.0, black=False)
    badge(img, 3, 490, t, 0.15, ORANGE, WHITE)
    text(img, "防犯", 700, 170, WHITE, t, 0.4)
    # shield
    p = prog(t, 0.8, 0.4)
    if p > 0:
        cx, cy = 540, 950
        s = 0.6 + 0.4 * p
        w, h = int(120 * s), int(140 * s)
        d.polygon([(cx - w, cy - h + 30), (cx, cy - h), (cx + w, cy - h + 30), (cx + w, cy + 10),
                   (cx, cy + h), (cx - w, cy + 10)], fill=ORANGE)
        d.line((cx - 50, cy, cx - 12, cy + 40, cx + 55, cy - 40), fill=WHITE, width=22, joint="curve")
    rows = ["防犯カメラ 24時間監視", "SECOM導入", "ICカードキー"]
    for i, a in enumerate(rows):
        q = prog(t, 1.3 + i * 0.3)
        if q <= 0:
            continue
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(layer)
        y = 1170 + i * 125
        off = int((1 - q) * 80) * (1 if i % 2 else -1)
        dl.rounded_rectangle((170 + off, y - 50, 910 + off, y + 50), radius=50, fill=CREAM)
        dl.text((540 + off, y - 2), a, font=font(58), fill=NAVY, anchor="mm")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
        img.alpha_composite(layer)
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    text(img, "気になったら", 330, 84, NAVY, t, 0.0, black=False)
    text(img, "まずは内覧へ", 490, 140, ORANGE, t, 0.25)
    p = prog(t, 0.55, 0.4)
    if p > 0:
        d.rounded_rectangle((70, 660, 1010, 1470), radius=60, fill=NAVY)
        d.rounded_rectangle((70, 660, 1010, 690), radius=15, fill=ORANGE)
    pill(img, "24時間WEB内覧予約", 850, 78, ORANGE, WHITE, t, 0.8, padx=44, pady=32)
    text(img, "DSトランクルーム代沢", 1070, 84, WHITE, t, 1.1)
    text(img, "世田谷区代沢・池ノ上駅から徒歩30秒", 1220, 48, SOFT, t, 1.3, black=False)
    text(img, "24時間365日 出し入れ自由", 1340, 58, WHITE, t, 1.5)
    return img


M.SCENES = [(s1, 3.6), (s2, 3.8), (s3, 3.6), (s4, 3.6), (s5, 4.0)]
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
