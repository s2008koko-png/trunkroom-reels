"""#136 「収入」と「所得」のちがい
所得税は、所得を性質に応じて10種類に区分：利子・配当・不動産・事業・給与・退職・山林・譲渡・一時・雑。
給与所得：収入金額（源泉徴収される前の金額）− 給与所得控除額 ＝ 給与所得の金額。
事業所得：総収入金額 − 必要経費 ＝ 事業所得の金額。
給与所得控除（令和8年分・令和9年分）：220万円まで74万円／220万円超360万円まで 収入×30%+8万円／
360万円超660万円まで 収入×20%+44万円／660万円超850万円まで 収入×10%+110万円／850万円超 195万円（上限）。
例：給与収入400万円 → 400万×20%+44万＝124万円 → 給与所得276万円。
Sources (fetched 2026-12-26 JST):
国税庁 No.1300 所得の区分のあらまし https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1300.htm
国税庁 No.1400 給与所得 https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1400.htm
国税庁 No.1410 給与所得控除 https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1410.htm
国税庁 No.1350 事業所得の課税のしくみ https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1350.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#BDBDBD"
NOTE = "※令和8年分・給与収入400万円の場合"


def maru(cx, cy, r=46, sw=16):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GRN}" stroke-width="{sw}"/>'


def batsu(cx, cy, r=42, sw=18):
    return (f'<line x1="{cx-r}" y1="{cy-r}" x2="{cx+r}" y2="{cy+r}" stroke="{RED}" stroke-width="{sw}" stroke-linecap="round"/>'
            f'<line x1="{cx+r}" y1="{cy-r}" x2="{cx-r}" y2="{cy+r}" stroke="{RED}" stroke-width="{sw}" stroke-linecap="round"/>')


def shop(cx, cy, s=1.0):
    g = f'<rect x="{cx-120}" y="{cy-40}" width="240" height="170" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    for k in range(6):
        g += f'<rect x="{cx-132+k*44}" y="{cy-110}" width="44" height="74" fill="{RED if k % 2 == 0 else WHT}" stroke="{BLK}" stroke-width="6"/>'
    g += (f'<rect x="{cx-90}" y="{cy+10}" width="80" height="70" fill="{BLU}" stroke="{BLK}" stroke-width="6"/>'
          f'<rect x="{cx+25}" y="{cy+10}" width="60" height="120" fill="{BLK}"/>')
    return grp(cx, cy, s, g)


def d0(t, T):
    out = head(t, "年収400万円の会社員", 80, "所得は276万円", 120)
    t1 = 0.42 * T
    p = prog(t, t1, 0.9)
    x, w, base = 140, 250, 985
    # 1px = 1万円: 400 tall; the top 124 slides away
    out += f'<rect x="{x}" y="{base-276}" width="{w}" height="276" rx="10" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>'
    cx = x + 320 * p
    out += f'<rect x="{cx:.1f}" y="{base-400}" width="{w}" height="124" rx="10" fill="{BLK if p > 0 else PNK}" stroke="{BLK}" stroke-width="8"/>'
    out += grp(cx + w / 2, base - 338, pop(t, t1 + 0.5), txt(cx + w / 2, base - 320, "−124万", 54, WHT))
    out += grp(x + w / 2, base - 138, pop(t, t1 + 0.7), txt(x + w / 2, base - 118, "276万", 64, WHT))
    out += grp(855, 647, pop(t, t1 + 0.9), pill(855, 647, "給与所得控除", 36, 250))
    val = int(round(400 - 124 * p))
    out += grp(730, 800, pop(t, 0.2), pill(730, 800, "所得" if p >= 1 else "収入", 46, 200, PNK if p >= 1 else BLK))
    out += txt(730, 950, f"{val}万円", 116, PNK if p >= 1 else BLK)
    return out


def d1(t, T):
    out = head(t, "収入はもらった全部", 80, "所得は引いたのこり", 96)
    out += grp(300, 575, pop(t, 0.2), pill(300, 575, "収入＝ぜんぶ", 42, 400))
    t1 = 0.45 * T
    for k in range(10):
        cx = 130 + k * 91
        if k < 7:
            out += grp(cx, 690, pop(t, 0.25 + k * 0.05, 0.25), coin(cx, 690, 38))
        else:
            p = prog(t, t1 + (k - 7) * 0.15, 0.6)
            out += grp(cx, 690, pop(t, 0.25 + k * 0.05, 0.25), coin(cx, 690 + 140 * p, 38, GRY if p > 0.5 else GLD))
    q = prog(t, t1 + 0.6, 0.5)
    if q > 0:
        out += f'<line x1="92" y1="750" x2="{92+622*q:.1f}" y2="750" stroke="{PNK}" stroke-width="14" stroke-linecap="round"/>'
    out += grp(403, 830, pop(t, t1 + 0.9), pill(403, 830, "所得＝のこり", 46, 440, PNK))
    out += grp(858, 925, pop(t, t1 + 0.5), pill(858, 925, "経費", 44, 200, RED))
    return out


def d2(t, T):
    out = head(t, "会社員は経費のかわりに", 76, "給与所得控除を引く", 96)
    items = [(210, "400万", "収入", BLK, 0.1 * T), (540, "124万", "給与所得控除", RED, 0.4 * T), (870, "276万", "所得", PNK, 0.7 * T)]
    for cx, v, lab, col, t0 in items:
        out += grp(cx, 680, pop(t, t0), card(cx - 115, 600, 230, 160, txt(cx, 706, v, 72, col)))
        out += grp(cx, 820, pop(t, t0 + 0.2), pill(cx, 820, lab, 34, 236, col))
    out += grp(375, 680, pop(t, 0.4 * T - 0.15), txt(375, 708, "−", 80, BLK))
    out += grp(705, 680, pop(t, 0.7 * T - 0.15), txt(705, 708, "＝", 80, BLK))
    out += grp(540, 940, pop(t, 0.5 * T), pill(540, 940, "引く額は収入に応じた式で決まる", 40, 720))
    return out


def d3(t, T):
    out = head(t, "お店やフリーランスは", 80, "売上−実際の経費", 100)
    out += shop(240, 740 - 6 * abs(math.sin(t * 4)), pop(t, 0.2))
    rows = [("売上", 500, BLK, 0.12 * T), ("経費", 300, RED, 0.4 * T), ("所得", 200, PNK, 0.68 * T)]
    for k, (lab, w, col, t0) in enumerate(rows):
        y = 560 + k * 140
        out += grp(470, y + 20, pop(t, t0, 0.3), txt(440, y + 36, lab, 46, col, "start"))
        out += hbar(440, y + 52, w * prog(t, t0 + 0.15, 0.6), col)
    out += grp(700, 880, pop(t, 0.68 * T + 0.6), txt(680, 905, "＝のこり", 46, PNK, "start"))
    return out


def d4(t, T):
    out = head(t, "所得の種類は", 80, "ぜんぶで10種類", 110)
    names = ["利子", "配当", "不動産", "事業", "給与", "退職", "山林", "譲渡", "一時", "雑"]
    step = (0.6 * T) / 10
    for k, nm in enumerate(names):
        r, c = divmod(k, 5)
        cx, cy = 180 + c * 180, 610 + r * 130
        t0 = 0.08 * T + k * step
        wob = 1 + 0.05 * math.sin(t * 6 + k) if nm == "給与" else 1
        out += grp(cx, cy, pop(t, t0, 0.3) * wob, pill(cx, cy, nm, 44, 164, PNK if nm == "給与" else BLK))
    n = int(clamp((t - 0.08 * T) / step + 1, 0, 10)) if t > 0.08 * T else 0
    out += txt(300, 930, f"{n}", 130, PNK, "end") + txt(310, 925, "種類", 60, BLK, "start")
    out += grp(730, 895, pop(t, 0.72 * T), pill(730, 895, "計算は種類ごと", 42, 400, PNK))
    return out


def d5(t, T):
    out = head(t, "税金の計算のもとは", 80, "収入ではなく所得", 104)
    t1 = 0.25 * T
    sh = 1 - 0.25 * prog(t, t1, 0.5)
    out += grp(300, 700, pop(t, 0.2) * sh, card(160, 610, 280, 180, txt(300, 735, "収入", 100, GRY if t > t1 else BLK)))
    out += grp(300, 700, pop(t, t1), batsu(300, 700, 60, 20))
    bo = 1 + 0.06 * abs(math.sin(t * 6))
    out += grp(770, 700, pop(t, 0.3) * bo, card(630, 610, 280, 180, txt(770, 735, "所得", 100, PNK)))
    out += grp(770, 700, pop(t, t1 + 0.3), maru(770, 700, 118, 16))
    return out + follow(t, 0.5 * T)


SCENES = [
    dict(narr=["年収400万円の会社員。", "税金の計算で使う所得は、276万円。"], cap="収入と所得はちがう", note=NOTE, draw=d0,
         sfx=[(0.0, "whoosh"), ("f0.42", "swish"), ("f0.42+0.9", "ding")]),
    dict(narr=["収入は、もらったお金ぜんぶ。", "所得は、経費などを引いたのこり。"], cap="所得＝収入−経費など", draw=d1,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.45", "drop"), ("f0.45+0.9", "ding")]),
    dict(narr=["会社員は、経費のかわりに、給与所得控除を引きます。", "400万円なら、124万円。"], cap="400万−124万＝276万", note=NOTE, draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.1", "pop"), ("f0.4", "pop"), ("f0.7", "ding")]),
    dict(narr=["お店やフリーランスは、売上から、実際の経費を引きます。"], cap="売上−経費＝所得", draw=d3,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.12", "tick"), ("f0.4", "tick"), ("f0.68", "ding")]),
    dict(narr=["所得は、ぜんぶで10種類。", "計算のしかたも、それぞれちがいます。"], cap="会社員の給料は給与所得", draw=d4,
         sfx=[(0.0, "whoosh")] + [(f"f{0.08+k*0.06:.2f}", "tick") for k in range(10)] + [("f0.72", "ding")]),
    dict(narr=["税金のもとは、収入ではなく所得。", "フォローして、お金を学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.25", "drop"), ("f0.25+0.3", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v136_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v136_shunyushotoku.mp4")
