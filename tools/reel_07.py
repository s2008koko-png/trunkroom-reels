"""Reel 07: 防犯（防犯カメラ24時間監視・SECOM・ICカードキー）."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_lib import *
import reel_lib as M
GREY = (90, 100, 120)
PALE = (255, 200, 150)
MID = (40, 62, 100)


def shield(d, cx, cy, s, col, mark=WHITE):
    d.polygon([(cx - s, cy - s), (cx + s, cy - s), (cx + s, cy + s * 0.25), (cx, cy + s * 1.2), (cx - s, cy + s * 0.25)], fill=col)
    d.ellipse((cx - s, cy - s * 1.25, cx + s, cy - s * 0.75), fill=col)
    if mark:
        w = max(6, int(s * 0.2))
        d.line((cx - s * 0.5, cy, cx - s * 0.1, cy + s * 0.42, cx + s * 0.55, cy - s * 0.45), fill=mark, width=w, joint="curve")


def s1(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    text(img, "預けた荷物、", 360, 124, NAVY, t, 0.0)
    text(img, "ちゃんと", 540, 124, NAVY, t, 0.25)
    text(img, "守られてる？", 720, 136, ORANGE, t, 0.5)
    d.rectangle((0, 1440, W, 1520), fill=NAVY)
    p = prog(t, 0.8, 0.5)
    if p > 0:
        y = 1440 - int((1 - p) * -400)
        box(d, 140, 1160 + int((1 - p) * 500), 330, 280)
        box(d, 500, 1220 + int((1 - p) * 700), 260, 220)
        box(d, 250, 950 + int((1 - p) * 900), 250, 210)
    q = prog(t, 1.4, 0.4)
    if q > 0:
        bob = math.sin(t * 5) * 14
        cx, cy = 860, 1080 + bob
        r = int(120 * q)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=ORANGE)
        d.text((cx, cy - 6), "?", font=font(int(170 * q) + 1), fill=WHITE, anchor="mm")
    return img


def s2(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "防犯カメラが", 340, 112, WHITE, t, 0.0)
    text(img, "24時間監視", 510, 150, ORANGE, t, 0.25)
    # floor + boxes
    d.rectangle((0, 1440, W, 1520), fill=MID)
    box(d, 520, 1210, 260, 230)
    box(d, 800, 1250, 200, 190)
    box(d, 650, 1040, 220, 170)
    # camera on wall bracket, sweeping beam
    px, py = 230, 800
    ang = math.radians(38 + 10 * math.sin(t * 2.2))
    p = prog(t, 0.6, 0.6)
    if p > 0:
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(layer)
        L = 800 * p
        a1, a2 = ang - 0.26, ang + 0.26
        dl.polygon([(px + 60, py + 40), (px + L * math.cos(a1), py + L * math.sin(a1)),
                    (px + L * math.cos(a2), py + L * math.sin(a2))], fill=ORANGE + (95,))
        img.alpha_composite(layer)
        d = ImageDraw.Draw(img)
    d.rectangle((60, 700, 90, 860), fill=CREAM)
    d.line((90, 780, px, py), fill=CREAM, width=22)
    cam = Image.new("RGBA", (360, 360), (0, 0, 0, 0))
    dc = ImageDraw.Draw(cam)
    dc.rounded_rectangle((60, 130, 290, 230), radius=28, fill=CREAM)
    dc.rounded_rectangle((270, 145, 320, 215), radius=10, fill=ORANGE)
    dc.ellipse((85, 165, 115, 195), fill=(230, 60, 50) if int(t * 2) % 2 == 0 else GREY)
    cam = cam.rotate(-math.degrees(ang), resample=Image.BICUBIC)
    img.alpha_composite(cam, (px - 180, py - 180))
    return img


def s3(t):
    img = Image.new("RGBA", (W, H), ORANGE + (255,))
    text(img, "入口のセキュリティも", 330, 84, NAVY, t, 0.0, black=False)
    text(img, "しっかり", 470, 136, WHITE, t, 0.2)
    for i, (x0, st) in enumerate([(80, 0.6), (560, 1.0)]):
        p = prog(t, st)
        if p <= 0:
            continue
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        off = int((1 - p) * 160)
        y0 = 620 + off
        d.rounded_rectangle((x0, y0, x0 + 440, y0 + 620), radius=50, fill=CREAM)
        cx = x0 + 220
        if i == 0:
            shield(d, cx, y0 + 210, 110, NAVY)
            d.text((cx, y0 + 440), "SECOM", font=font(92), fill=NAVY, anchor="mm")
            d.text((cx, y0 + 540), "導入", font=font(60, False), fill=GREY, anchor="mm")
        else:
            d.rounded_rectangle((cx - 150, y0 + 110, cx + 150, y0 + 300), radius=24, fill=NAVY)
            d.rectangle((cx - 150, y0 + 150, cx + 150, y0 + 185), fill=ORANGE)
            d.rounded_rectangle((cx - 115, y0 + 215, cx - 45, y0 + 265), radius=8, fill=PALE)
            for k in range(3):
                r = 26 + k * 22
                d.arc((cx + 60 - r, y0 + 240 - r, cx + 60 + r, y0 + 240 + r), -50, 50, fill=WHITE, width=8)
            d.text((cx, y0 + 440), "ICカードキー", font=font(64), fill=NAVY, anchor="mm")
            d.text((cx, y0 + 540), "で入室", font=font(60, False), fill=GREY, anchor="mm")
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * p)))
        img.alpha_composite(layer)
    text(img, "大切な荷物をしっかりガード", 1390, 70, NAVY, t, 1.5)
    return img


def s4(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(img)
    text(img, "しかも快適な屋内型", 330, 92, WHITE, t, 0.0)
    text(img, "冷暖房・除湿機完備", 480, 100, ORANGE, t, 0.25)
    q = prog(t, 0.6, 0.5)
    if q > 0:
        s = int(190 * q)
        pulse = 1 + 0.03 * math.sin(t * 5)
        d.ellipse((540 - 300 * q, 890 - 300 * q, 540 + 300 * q, 890 + 300 * q), fill=MID)
        shield(d, 540, 880, int(s * pulse), CREAM, mark=ORANGE)
    pill(img, "池ノ上駅から徒歩30秒", 1280, 68, CREAM, NAVY, t, 1.2)
    pill(img, "24時間365日 出し入れ自由", 1430, 62, ORANGE, WHITE, t, 1.5, padx=40)
    return img


def s5(t):
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)
    text(img, "その安心、", 350, 120, NAVY, t, 0.0)
    text(img, "内覧で確かめて。", 520, 110, ORANGE, t, 0.25)
    q = prog(t, 0.5)
    if q > 0:
        for k, c in ((-1, NAVY), (0, ORANGE), (1, NAVY)):
            shield(d, 540 + k * 230, 800, int((70 if k else 95) * q), c)
    p = prog(t, 0.9)
    if p > 0:
        d.rounded_rectangle((80, 1010, 1000, 1500), radius=60, fill=NAVY)
    text(img, "まずは内覧から", 1110, 84, WHITE, t, 0.95)
    pill(img, "24時間WEB内覧予約", 1265, 70, ORANGE, WHITE, t, 1.15, padx=40)
    text(img, "DSトランクルーム代沢", 1410, 76, CREAM, t, 1.4)
    return img


M.SCENES = [(s1, 3.6), (s2, 3.8), (s3, 4.0), (s4, 3.8), (s5, 4.0)]
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "test":
        ims = [fn(dur - 0.4).convert("RGB").resize((360, 640)) for fn, dur in M.SCENES]
        s = Image.new("RGB", (1800, 640))
        for i, im in enumerate(ims):
            s.paste(im, (360 * i, 0))
        s.save("sheet.jpg", quality=88)
    else:
        i = int(mode)
        M.render(i, f"s{i}.mp4")
