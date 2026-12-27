"""Reel 30: 収納の小ワザ（箱のサイズをそろえる・中身をラベルに書く・よく使う箱は手前に／入りきらない箱は預ける）."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
SOFT = (255, 226, 190)
DEEP = (236, 120, 20)
SKY = (150, 190, 225)


def qmark(d, cx, cy, r=46):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=NAVY)
    d.text((cx, cy - 4), "？", font=font(int(r * 1.2)), fill=WHITE, anchor="mm")


def label(d, x, y, w, h, s, size=40):
    d.rounded_rectangle((x, y, x + w, y + h), radius=10, fill=WHITE, outline=NAVY, width=4)
    d.text((x + w // 2, y + h // 2 - 2), s, font=font(size), fill=NAVY, anchor="mm")


def s1(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    d = ImageDraw.Draw(img)
    spec = [(90, 1180, 330, 260, 0.5), (470, 1230, 240, 210, 0.65), (740, 1130, 260, 310, 0.8),
            (160, 960, 250, 220, 1.0), (450, 1010, 300, 220, 1.15), (640, 860, 200, 190, 1.3)]
    for x, y, w, h, st in spec:
        p = prog(t, st, 0.45)
        if p > 0:
            yy = int(y - (1 - p) * 900)
            box(d, x, yy, w, h)
            if prog(t, st + 0.5) > 0:
                qmark(d, x + w // 2, yy + h // 2 + 20, 40)
    d.rectangle((0, 1440, W, 1454), fill=NAVY)
    text(img, "その箱の中身、", 400, 120, WHITE, t, 0.0)
    text(img, "覚えてますか？", 580, 126, NAVY, t, 0.3)
    return img


def s2(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    pill(img, "収納の小ワザ ①", 320, 60, NAVY, WHITE, t, 0.0, padx=44, pady=22)
    text(img, "箱のサイズを", 500, 104, NAVY, t, 0.25)
    text(img, "そろえる", 660, 150, DEEP, t, 0.45)
    d = ImageDraw.Draw(img)
    k = 0
    for row in range(2, -1, -1):
        for col in range(3):
            p = prog(t, 0.8 + k * 0.12, 0.4)
            k += 1
            if p > 0:
                box(d, 165 + col * 255, int(820 + row * 175 - (1 - p) * 700), 240, 165)
    d.rectangle((120, 1345, 960, 1357), fill=NAVY)
    text(img, "きれいに積める", 1450, 76, NAVY, t, 2.1)
    return img


def card(img, y, h, bg, t, st):
    p = prog(t, st)
    if p <= 0:
        return None, 0
    off = int((1 - p) * 70)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((70, y + off, 1010, y + h + off), radius=50, fill=bg)
    return d, off


def s3(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d, o = card(img, 270, 580, CREAM, t, 0.0)
    if d:
        d.text((540, 350 + o), "小ワザ ②", font=font(54), fill=DEEP, anchor="mm")
        d.text((540, 455 + o), "中身をラベルに書く", font=font(84), fill=NAVY, anchor="mm")
        for i, s in enumerate(["冬服", "本", "書類"]):
            x = 130 + i * 285
            box(d, x, 570 + o, 250, 210)
            if prog(t, 0.7 + i * 0.25) > 0:
                label(d, x + 45, 660 + o, 160, 76, s, 44)
    d, o = card(img, 900, 580, ORANGE, t, 1.6)
    if d:
        d.text((540, 980 + o), "小ワザ ③", font=font(54), fill=NAVY, anchor="mm")
        d.text((540, 1085 + o), "よく使う箱は手前に", font=font(84), fill=WHITE, anchor="mm")
        box(d, 170, 1190 + o, 220, 180)
        box(d, 410, 1190 + o, 220, 180)
        q = prog(t, 2.2, 0.5)
        x = 660 + int((1 - q) * 0)
        yy = 1190 + int(q * 50)
        box(d, x, yy + o, 260, 210)
        label(d, x + 30, yy + 95 + o, 200, 76, "よく使う", 40)
    return img


def s4(t):
    img = Image.new("RGBA", (W, H), SOFT + (255,))
    text(img, "入りきらない箱は", 330, 84, NAVY, t, 0.0)
    text(img, "預ける", 510, 180, DEEP, t, 0.3)
    rows = ["24時間365日 出し入れ自由", "池ノ上駅から徒歩30秒", "冷暖房・除湿機完備の屋内型", "防犯カメラ・SECOM・ICカードキー"]
    for i, s in enumerate(rows):
        q = prog(t, 0.8 + i * 0.3)
        if q <= 0:
            continue
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(layer)
        y = 690 + i * 195
        x0 = 60 - int((1 - q) * 120) * (1 if i % 2 == 0 else -1)
        bg = NAVY if i % 2 == 0 else WHITE
        fg = WHITE if i % 2 == 0 else NAVY
        dl.rounded_rectangle((x0, y, x0 + 960, y + 160), radius=80, fill=bg)
        dl.ellipse((x0 + 30, y + 30, x0 + 130, y + 130), fill=ORANGE)
        dl.line((x0 + 56, y + 82, x0 + 74, y + 100, x0 + 106, y + 62), fill=WHITE, width=10)
        dl.text((x0 + 160, y + 78), s, font=font(52 if len(s) < 15 else 44), fill=fg, anchor="lm")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * q)))
        img.alpha_composite(layer)
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "収納に困ったら", 320, 72, WHITE, t, 0.0, black=False)
    p = prog(t, 0.25, 0.45)
    if p > 0:
        w = int(480 * p)
        d.rounded_rectangle((540 - w, 430, 540 + w, 660), radius=50, fill=ORANGE)
        d.rounded_rectangle((540 - w, 690, 540 + w, 960), radius=50, fill=CREAM)
    text(img, "DSトランクルーム", 540, 100, WHITE, t, 0.5)
    text(img, "代沢", 815, 170, NAVY, t, 0.65)
    text(img, "池ノ上駅から徒歩30秒", 1090, 72, WHITE, t, 0.95)
    pill(img, "24時間WEB内覧予約", 1270, 82, ORANGE, WHITE, t, 1.3, padx=48, pady=34)
    text(img, "プロフィールのリンクから", 1450, 54, SKY, t, 1.6, black=False)
    return img


M.SCENES = [(s1, 3.2), (s2, 3.9), (s3, 4.0), (s4, 3.9), (s5, 3.6)]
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
