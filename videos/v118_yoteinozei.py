"""#118 予定納税（所得税の前払い）
その年の所得税・復興特別所得税の一部をあらかじめ納める制度。
対象：予定納税基準額（原則、5月15日現在で確定している前年分の申告納税額）が15万円以上の人。
通知：所轄の税務署長から、6月15日までに書面またはe-Taxで通知。
納める額と時期：予定納税基準額の3分の1ずつを 第1期（7月1日〜7月31日）と 第2期（11月1日〜11月30日）に納付。
精算：翌年の確定申告で、計算した税額から予定納税額を差し引いて過不足を精算。
減額申請：廃業・休業・業況不振等で申告納税見積額が予定納税基準額に満たない見込みのとき。
  提出時期：第1期・第2期分は7月1日〜7月15日／第2期分のみは11月1日〜11月15日。
例（この動画の計算）：予定納税基準額30万円 → 7月に10万円・11月に10万円。
Sources (fetched 2026-12-20; 令和8年6月1日現在法令等):
国税庁 No.2040 予定納税
  https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2040.htm
国税庁 A1-3 所得税及び復興特別所得税の予定納税額の減額申請手続
  https://www.nta.go.jp/taxes/tetsuzuki/shinsei/annai/shinkoku/annai/02.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#C9CDD2"


def office(cx, cy, s=1.0):
    g = (f'<polygon points="{cx-120},{cy-50} {cx},{cy-120} {cx+120},{cy-50}" fill="{BLU}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<rect x="{cx-105}" y="{cy-50}" width="210" height="150" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>')
    for dx in (-70, -24, 22, 68):
        g += f'<rect x="{cx+dx-9}" y="{cy-30}" width="18" height="110" fill="{BLK}" opacity="0.8"/>'
    g += f'<rect x="{cx-125}" y="{cy+92}" width="250" height="24" rx="6" fill="{BLK}"/>'
    return grp(cx, cy, s, g)


def envelope(cx, cy, s=1.0, rot=0.0):
    g = (f'<rect x="{cx-90}" y="{cy-60}" width="180" height="120" rx="10" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
         f'<polyline points="{cx-90},{cy-56} {cx},{cy+10} {cx+90},{cy-56}" fill="none" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<circle cx="{cx+55}" cy="{cy+30}" r="16" fill="{PNK}" stroke="{BLK}" stroke-width="5"/>')
    return grp(cx, cy, s, g, rot=rot)


def d0(t, T):
    out = head(t, "申告の税金15万円以上なら", 72, "次の年は 前払いがある", 84)
    t0 = 0.3 * T
    p = prog(t, t0, 1.0)
    out += grp(300, 700, pop(t, 0.15), card(120, 580, 380, 240, txt(310, 650, "前の年の税金", 46) + txt(310, 770, f"{int(round(15 * p))}万円", 104, PNK if p >= 1 else BLK)))
    out += grp(300, 900, pop(t, t0 + 1.0), pill(310, 900, "以上だった人", 48, 360))
    for k in range(3):
        tk = t0 + 1.2 + k * 0.18
        q = prog(t, tk, 0.6)
        if q > 0:
            out += coin(560 + 190 * q, 880 - 150 * q - 120 * math.sin(math.pi * q) + k * 6, 40 - 6 * q)
    out += office(800, 720, 0.95 * pop(t, 0.25))
    out += grp(800, 920, pop(t, t0 + 1.8) * (1 + 0.04 * math.sin(t * 8)), pill(800, 920, "前払い", 60, 300, PNK))
    return out


def d1(t, T):
    out = head(t, "名前は", 96, "予定納税", 140)
    out += office(240, 720, 0.95 * pop(t, 0.15))
    t0 = 0.4 * T
    p = prog(t, t0, 0.9)
    if p > 0:
        x, y = 300 + 400 * p, 760 - 130 * math.sin(math.pi * p)
        out += envelope(x, y, 0.6 + 0.5 * p, rot=-12 * (1 - p))
    out += grp(700, 890, pop(t, t0 + 0.9), pill(700, 890, "お知らせ", 50, 300, BLK, YEL))
    out += grp(820, 600, pop(t, t0 + 0.3) * (1 + 0.04 * math.sin(t * 8)), pill(790, 600, "6月15日まで", 50, 380, PNK))
    out += grp(240, 920, pop(t, 0.4), pill(240, 920, "税務署", 46, 240))
    return out


def d2(t, T):
    out = head(t, "7月と11月に", 110, "3分の1ずつ払う", 110)
    x, y, w, h = 150, 560, 780, 100
    out += grp(540, 610, pop(t, 0.15), f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
               + txt(540, y + 68, "前の年の税金 30万円", 52, BLK))
    for k, (lab, t0) in enumerate((("7月", 0.3 * T), ("11月", 0.6 * T))):
        cx = 270 + k * 300
        g = (f'<rect x="{cx-130}" y="740" width="260" height="230" rx="18" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
             f'<rect x="{cx-130}" y="740" width="260" height="76" rx="18" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>'
             + txt(cx, 798, lab, 56, WHT) + txt(cx, 925, "10万円", 70, BLK))
        out += grp(cx, 855, pop(t, t0), g)
        q = prog(t, t0 - 0.1, 0.5)
        if 0 < q < 1:
            out += coin(cx, 670 + 80 * q, 36)
    out += grp(860, 860, pop(t, 0.75 * T), f'<circle cx="860" cy="860" r="84" fill="{BLK}"/>' + txt(860, 850, "1/3", 60, YEL) + txt(860, 905, "ずつ", 40, WHT))
    return out


def d3(t, T):
    out = head(t, "払った分は", 100, "次の確定申告で精算", 92)
    x, y, h = 140, 610, 100
    t0 = 0.3 * T
    p = prog(t, t0, 1.0)
    out += grp(240, 575, pop(t, 0.15), txt(140, 590, "1年分の税金", 44, BLK, "start"))
    out += grp(540, y + 50, pop(t, 0.15), f'<rect x="{x}" y="{y}" width="800" height="{h}" rx="10" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>')
    out += hbar(x, y, 500 * p, GRN, h)
    out += grp(x + 250, y + 50, pop(t, t0 + 0.8), txt(x + 250, y + 68, "前払いした分", 50, WHT))
    out += grp(x + 650, y + 50, pop(t, t0 + 1.1), txt(x + 650, y + 68, "のこり", 50, PNK))
    t1 = 0.62 * T
    out += grp(310, 860, pop(t, t1), card(120, 770, 380, 180, txt(310, 840, "多すぎた", 50, BLK) + txt(310, 915, "もどる", 64, GRN)))
    out += grp(730, 860, pop(t, t1 + 0.3), card(540, 770, 380, 180, txt(730, 840, "足りない", 50, BLK) + txt(730, 915, "追加で払う", 60, PNK)))
    return out


def d4(t, T):
    out = head(t, "税金がへりそうなら", 92, "へらす申請ができる", 96)
    t0 = 0.35 * T
    p = prog(t, t0, 1.0)
    g = (f'<rect x="130" y="590" width="500" height="120" rx="20" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
         f'<rect x="134" y="594" width="{492 - 250 * p:.1f}" height="112" rx="16" fill="{PNK}"/>')
    out += grp(380, 650, pop(t, 0.15), g + txt(250, 672, "前払い", 54, WHT))
    out += grp(380, 770, pop(t, 0.3), txt(380, 785, "前払いの金額", 44, BLK))
    arr = f'<polygon points="700,630 760,630 760,600 830,655 760,710 760,680 700,680" fill="{BLK}"/>'
    doc = (f'<rect x="{800}" y="{570}" width="150" height="190" rx="10" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
           f'<rect x="{820}" y="{592}" width="110" height="34" rx="6" fill="{PNK}"/>'
           f'<line x1="822" y1="660" x2="928" y2="660" stroke="{BLK}" stroke-width="7" opacity="0.4"/>'
           f'<line x1="822" y1="695" x2="928" y2="695" stroke="{BLK}" stroke-width="7" opacity="0.4"/>'
           f'<line x1="822" y1="730" x2="900" y2="730" stroke="{BLK}" stroke-width="7" opacity="0.4"/>')
    out += grp(875, 665, pop(t, 0.2) * (1 + 0.03 * math.sin(t * 7)), doc, rot=4)
    out += grp(875, 800, pop(t, 0.35), txt(875, 815, "申請書", 44, BLK))
    out += grp(540, 920, pop(t, t0 + 1.0) * (1 + 0.03 * math.sin(t * 8)), pill(540, 920, "減額申請という手続き", 50, 640, BLK, YEL))
    return out


def d5(t, T):
    out = head(t, "前払いした税金は", 100, "申告で精算される", 104)
    b = 14 * abs(math.sin(t * 5))
    out += office(250, 700, 0.8 * pop(t, 0.2))
    out += envelope(540, 700 - b, 0.9 * pop(t, 0.3), rot=-5)
    for k in range(3):
        out += grp(830, 700, pop(t, 0.35 + k * 0.1), coin(790 + k * 44, 700 - 16 * abs(math.sin(t * 6 + k)), 42))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["確定申告の税金が、15万円以上だった人。", "次の年は、税金の前払いがあります。"], cap="所得税の前払い", note="※予定納税基準額が15万円以上の場合", draw=d0,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.3", "drop"), ("f0.3+1.2", "tick"), ("f0.3+1.8", "ding")]),
    dict(narr=["名前は、予定納税。", "6月15日までに、税務署からお知らせが届きます。"], cap="6月15日までに通知", draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.4", "swish"), ("f0.4+0.9", "ding")]),
    dict(narr=["前の年の税金の3分の1ずつを、7月と11月に払います。"], cap="7月と11月に3分の1ずつ", note="※基準額30万円の例", draw=d2,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.3", "tick"), ("f0.6", "tick"), ("f0.75", "pop")]),
    dict(narr=["払った分は、次の確定申告で差し引いて、精算します。"], cap="確定申告で差し引く", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.3", "drop"), ("f0.62", "pop"), ("f0.62+0.3", "pop")]),
    dict(narr=["ただし、ことしの税金がへりそうなら、前払いをへらす申請ができます。"], cap="前払いをへらす申請", note="※減額申請（7月15日・11月15日まで）", draw=d4,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.35", "drop"), ("f0.35+1.0", "ding")]),
    dict(narr=["前払いした税金は、申告で精算。", "フォローして、お金のしくみを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.3, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v118_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v118_yoteinozei.mp4")
