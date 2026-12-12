"""Reel 15: 駅徒歩30秒（近いから、通勤の行き帰りやお出かけ前にサッと寄れる）."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
LINE = (232, 220, 200)
SKY = (150, 190, 225)


def pin(d, cx, tipy, r, col, dot):
    cy = tipy - int(r * 2.1)
    d.polygon([(cx - int(r * 0.86), cy + int(r * 0.5)), (cx + int(r * 0.86), cy + int(r * 0.5)), (cx, tipy)], fill=col)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    k = int(r * 0.42)
    d.ellipse((cx - k, cy - k, cx + k, cy + k), fill=dot)


def s1(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "トランクルームは", 340, 96, WHITE, t, 0.0, black=False)
    text(img, "近さが", 540, 190, WHITE, t, 0.25)
    text(img, "大事。", 760, 190, ORANGE, t, 0.5)
    # ground ring + bouncing pin
    p = prog(t, 0.8, 0.5)
    if p > 0:
        gy = 1440
        rr = int(170 * p)
        d.ellipse((W // 2 - rr, gy - rr // 4, W // 2 + rr, gy + rr // 4), outline=(60, 84, 124), width=10)
        r2 = int(290 * prog(t, 1.2, 0.6))
        if r2 > 0:
            d.ellipse((W // 2 - r2, gy - r2 // 4, W // 2 + r2, gy + r2 // 4), outline=(40, 62, 100), width=8)
        bounce = abs(math.sin(max(0, t - 1.3) * 4.0)) * 40 * max(0, 1 - (t - 1.3) / 1.6) if t > 1.3 else 0
        tip = gy - int((1 - p) * 700) - int(bounce)
        pin(d, W // 2, tip, 130, ORANGE, WHITE)
    return img


def s2(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    d = ImageDraw.Draw(img)
    text(img, "池ノ上駅から", 330, 110, WHITE, t, 0.0)
    cx, cy, r = W // 2, 850, 290
    p = prog(t, 0.3, 0.4)
    if p > 0:
        d.rounded_rectangle((cx - 44, cy - r - 70, cx + 44, cy - r + 10), radius=14, fill=NAVY)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=WHITE, outline=NAVY, width=22)
        for k in range(12):
            a = math.radians(k * 30)
            d.line((cx + math.sin(a) * (r - 60), cy - math.cos(a) * (r - 60), cx + math.sin(a) * (r - 36), cy - math.cos(a) * (r - 36)), fill=LINE, width=10)
        q = prog(t, 0.7, 1.3)
        if q > 0:
            d.arc((cx - r + 34, cy - r + 34, cx + r - 34, cy + r - 34), -90, -90 + 180 * q, fill=NAVY, width=34)
        n = int(round(30 * q))
        d.text((cx - 30, cy - 10), str(n), font=font(230), fill=NAVY, anchor="mm")
        d.text((cx + 165, cy + 40), "秒", font=font(90), fill=NAVY, anchor="mm")
    text(img, "徒歩30秒", 1330, 190, NAVY, t, 2.0)
    return img


def train(d, x, y):
    d.rounded_rectangle((x, y - 80, x + 250, y + 50), radius=30, fill=NAVY)
    for c in range(3):
        d.rounded_rectangle((x + 24 + c * 74, y - 54, x + 78 + c * 74, y - 4), radius=8, fill=SKY)
    d.rectangle((x, y + 14, x + 250, y + 26), fill=ORANGE)
    for wx in (x + 60, x + 190):
        d.ellipse((wx - 22, y + 36, wx + 22, y + 80), fill=GREY)


def building(d, x, y):
    d.rounded_rectangle((x, y - 130, x + 230, y + 80), radius=18, fill=ORANGE)
    for r in range(2):
        for c in range(3):
            d.rectangle((x + 26 + c * 66, y - 104 + r * 80, x + 72 + c * 66, y - 50 + r * 80), fill=WHITE)


def card(img, t, st, cy, num, label):
    q = prog(t, st)
    if q <= 0:
        return
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    off = int((1 - q) * 120)
    d.rounded_rectangle((110 + off, cy - 78, 970 + off, cy + 78), radius=78, fill=WHITE, outline=LINE, width=5)
    d.ellipse((132 + off, cy - 58, 248 + off, cy + 58), fill=ORANGE)
    d.text((190 + off, cy - 4), num, font=font(70), fill=WHITE, anchor="mm")
    d.text((290 + off, cy - 2), label, font=font(72), fill=NAVY, anchor="lm")
    layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
    img.alpha_composite(layer)


def s3(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    text(img, "駅からすぐ、だから", 320, 84, NAVY, t, 0.0, black=False)
    text(img, "サッと寄れる", 480, 150, ORANGE, t, 0.25)
    y = 790
    p = prog(t, 0.5, 0.4)
    if p > 0:
        d.line((90, y + 84, 990, y + 84), fill=LINE, width=8)
        train(d, 110 - int((1 - p) * 400), y)
        k = int(5 * prog(t, 0.8, 0.6))
        for i in range(k):
            cx = 420 + i * 62
            d.ellipse((cx - 13, y + 20, cx + 13, y + 46), fill=ORANGE)
    if prog(t, 1.2, 0.3) > 0:
        building(d, 740, y)
    card(img, t, 1.2, 1050, "1", "通勤の行き帰りに")
    card(img, t, 1.6, 1230, "2", "お出かけの前に")
    card(img, t, 2.0, 1410, "3", "荷物が多い日も")
    return img


def ic_clock(d, cx, cy):
    d.ellipse((cx - 62, cy - 62, cx + 62, cy + 62), fill=WHITE, outline=NAVY, width=12)
    d.line((cx, cy, cx, cy - 36), fill=NAVY, width=12)
    d.line((cx, cy, cx + 28, cy + 16), fill=ORANGE, width=12)


def ic_drop(d, cx, cy):
    d.polygon([(cx, cy - 72), (cx - 46, cy + 4), (cx + 46, cy + 4)], fill=SKY)
    d.ellipse((cx - 50, cy - 34, cx + 50, cy + 66), fill=SKY)
    d.arc((cx - 28, cy - 6, cx + 28, cy + 46), 20, 110, fill=WHITE, width=10)


def ic_cam(d, cx, cy):
    d.rounded_rectangle((cx - 74, cy - 40, cx + 40, cy + 40), radius=14, fill=NAVY)
    d.polygon([(cx + 40, cy - 14), (cx + 82, cy - 40), (cx + 82, cy + 40), (cx + 40, cy + 14)], fill=NAVY)
    d.ellipse((cx - 42, cy - 22, cx + 2, cy + 22), fill=ORANGE)


def ic_key(d, cx, cy):
    d.rounded_rectangle((cx - 76, cy - 50, cx + 76, cy + 50), radius=16, fill=ORANGE)
    d.rectangle((cx - 76, cy - 26, cx + 76, cy - 6), fill=NAVY)
    d.rounded_rectangle((cx - 56, cy + 12, cx - 12, cy + 34), radius=6, fill=WHITE)


def tile(img, t, st, x, y, icon, a, b):
    q = prog(t, st)
    if q <= 0:
        return
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    w, h = 440, 390
    sc = 0.9 + 0.1 * q
    dx, dy = int(w * (1 - sc) / 2), int(h * (1 - sc) / 2)
    d.rounded_rectangle((x + dx, y + dy, x + w - dx, y + h - dy), radius=44, fill=CREAM)
    icon(d, x + w // 2, y + 110)
    d.text((x + w // 2, y + 240), a, font=font(56), fill=NAVY, anchor="mm")
    d.text((x + w // 2, y + 318), b, font=font(42, False), fill=GREY, anchor="mm")
    layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
    img.alpha_composite(layer)


def s4(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    text(img, "近いだけじゃない", 320, 84, WHITE, t, 0.0, black=False)
    text(img, "いつでも安心", 470, 140, ORANGE, t, 0.25)
    tile(img, t, 0.6, 80, 640, ic_clock, "24時間365日", "出し入れ自由")
    tile(img, t, 0.9, 560, 640, ic_drop, "冷暖房・除湿機", "完備の屋内型")
    tile(img, t, 1.2, 80, 1070, ic_cam, "防犯カメラ", "24時間監視")
    tile(img, t, 1.5, 560, 1070, ic_key, "SECOM導入", "ICカードキー")
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 620), fill=ORANGE)
    text(img, "駅から30秒の", 330, 96, WHITE, t, 0.0)
    text(img, "トランクルーム", 480, 124, NAVY, t, 0.25)
    text(img, "まずは内覧から", 790, 96, NAVY, t, 0.6)
    pill(img, "24時間WEB内覧予約", 980, 76, NAVY, WHITE, t, 0.85, padx=44, pady=32)
    p = prog(t, 1.1, 0.4)
    if p > 0:
        d.line((240, 1130, 840, 1130), fill=LINE, width=6)
    text(img, "DSトランクルーム代沢", 1250, 86, ORANGE, t, 1.1)
    text(img, "世田谷区代沢・池ノ上駅すぐ", 1390, 54, GREY, t, 1.3, black=False)
    return img


M.SCENES = [(s1, 3.4), (s2, 3.6), (s3, 3.8), (s4, 4.0), (s5, 3.8)]
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "test":
        ims = [fn(dur - 0.4).convert("RGB").resize((360, 640)) for fn, dur in M.SCENES]
        ims += [s2(1.3).convert("RGB").resize((360, 640))]
        s = Image.new("RGB", (360 * len(ims), 640))
        for i, im in enumerate(ims):
            s.paste(im, (360 * i, 0))
        s.save("sheet.jpg", quality=88)
    else:
        i = int(mode)
        M.render(i, f"s{i}.mp4")
