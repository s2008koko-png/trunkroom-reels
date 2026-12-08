"""#081 遺族年金 — 亡くなった人に生計を維持されていた家族が受け取る年金・遺族基礎年金は「子のある配偶者」か「子」（子＝18歳になった年度の3月31日まで／障害等級1・2級は20歳未満）・令和8年度 年847,300円＋子の加算（1人目・2人目 各243,800円／3人目以降 各81,300円）・子1人の配偶者なら年1,091,100円・厚生年金の人が亡くなると遺族厚生年金（老齢厚生年金の報酬比例部分の4分の3）・保険料納付要件・請求手続きが必要。
Sources (fetched 2026-12-08):
日本年金機構 遺族基礎年金（受給要件・対象者・年金額）（更新日2026年11月12日・令和8年4月分から）
  https://www.nenkin.go.jp/service/jukyu/seido/izokunenkin/jukyu-yoken/20150401-04.html
日本年金機構 遺族年金ガイド 令和8年度版（遺族基礎年金の額と子の加算・遺族厚生年金は報酬比例部分の3/4・保険料納付要件・請求手続きと請求先）
  https://www.nenkin.go.jp/service/pamphlet/kyufu.files/LK03-3.pdf"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

SKIN = "#FFD9B0"


def person(cx, cy, s=1.0, col=BLU, hair=BLK):
    """Original simple person: round head + rounded body. About 120*s wide, from cy-105*s to cy+90*s."""
    g = (f'<path d="M{cx-60} {cy+90} Q{cx-60} {cy-25} {cx} {cy-25} Q{cx+60} {cy-25} {cx+60} {cy+90} Z" fill="{col}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
         f'<circle cx="{cx}" cy="{cy-63}" r="42" fill="{SKIN}" stroke="{BLK}" stroke-width="7"/>'
         f'<path d="M{cx-42} {cy-66} Q{cx-40} {cy-110} {cx} {cy-108} Q{cx+40} {cy-110} {cx+42} {cy-66} Q{cx} {cy-92} {cx-42} {cy-66} Z" fill="{hair}"/>'
         f'<circle cx="{cx-15}" cy="{cy-58}" r="5" fill="{BLK}"/><circle cx="{cx+15}" cy="{cy-58}" r="5" fill="{BLK}"/>'
         f'<path d="M{cx-12} {cy-42} Q{cx} {cy-34} {cx+12} {cy-42}" fill="none" stroke="{BLK}" stroke-width="5" stroke-linecap="round"/>')
    return grp(cx, cy, s, g)


def d0(t, T):
    out = head(t, "のこされた家族に", 84, "年約109万円の年金", 98)
    fam = card(110, 570, 400, 390) + person(240, 800, 1.3, BLU) + person(410, 850, 0.85, GRN, "#6B3F1D")
    out += grp(310, 765, pop(t, 0.15), fam)
    out += grp(745, 625, pop(t, 0.3), pill(745, 625, "遺族基礎年金", 44, 400))
    p = prog(t, 0.3 * T, 1.0)
    out += grp(760, 770, pop(t, 0.3 * T, 0.3), txt(760, 798, f"年約{int(round(109 * p))}万円", 74, PNK if p >= 1 else BLK))
    for k in range(3):
        tk = 0.3 * T + 0.9 + k * 0.2
        out += grp(625 + k * 120, 910, pop(t, tk), coin(625 + k * 120, 910 - 12 * abs(math.sin(t * 5 + k)), 44))
    return out


def d1(t, T):
    out = head(t, "もらえるのは", 84, "子のいる家族", 120)
    a = card(90, 560, 400, 300) + person(230, 705, 0.9, BLU) + person(355, 730, 0.62, GRN, "#6B3F1D") + txt(290, 842, "子のある配偶者", 46)
    b = card(590, 560, 400, 300) + person(790, 715, 0.78, GRN, "#6B3F1D") + txt(790, 842, "子", 56)
    out += grp(290, 710, pop(t, 0.15), a) + grp(790, 710, pop(t, 0.45 * T), b)
    out += grp(540, 800, pop(t, 0.45 * T - 0.2, 0.3), txt(540, 735, "か", 70, PNK))
    out += grp(540, 940, pop(t, 0.7 * T), pill(540, 940, "子＝18歳の年度末まで", 44, 580, PNK))
    return out


def d2(t, T):
    out = head(t, "遺族基礎年金は", 84, "年847,300円＋加算", 92)
    out += grp(390, 935, pop(t, 0.15), f'<rect x="110" y="880" width="560" height="110" rx="14" fill="{BLU}" stroke="{BLK}" stroke-width="8"/>' + txt(390, 956, "847,300円", 62, WHT))
    rows = [(775, 100, GRN, "1人目 ＋243,800円", 50, 0.3 * T), (670, 100, GRN, "2人目 ＋243,800円", 50, 0.5 * T), (590, 75, PNK, "3人目から ＋81,300円", 44, 0.72 * T)]
    for k, (y, h, col, lab, size, t0) in enumerate(rows):
        if t <= t0:
            continue
        p = clamp((t - t0) / 0.35)
        yy = y - 140 * (1 - p ** 2) - (10 * math.sin((t - t0 - 0.35) * 14) * math.exp(-(t - t0 - 0.35) * 6) if p >= 1 else 0)
        out += f'<g opacity="{clamp(p * 3):.2f}"><rect x="110" y="{yy:.1f}" width="560" height="{h}" rx="14" fill="{col}" stroke="{BLK}" stroke-width="8"/>' + txt(390, yy + h / 2 + size * 0.36, lab, size, WHT) + '</g>'
        out += person(790 + (k % 2) * 110, y + h / 2 + 22 - 8 * abs(math.sin(t * 5 + k)), 0.5 * pop(t, t0 + 0.3), YEL2 if k < 2 else WHT, "#6B3F1D")
    out += grp(845, 930, pop(t, 0.3 * T + 0.2), pill(845, 930, "子の加算", 40, 240))
    return out


def d3(t, T):
    out = head(t, "厚生年金の人なら", 84, "もう1つ上乗せ", 110)
    cx, cy, r = 310, 770, 180
    pie = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    for k in range(3):
        tk = 0.35 * T + k * 0.35
        a0, a1 = math.radians(-90 + 90 * k), math.radians(90 * k)
        w = f'<path d="M{cx} {cy} L{cx+r*math.cos(a0):.1f} {cy+r*math.sin(a0):.1f} A{r} {r} 0 0 1 {cx+r*math.cos(a1):.1f} {cy+r*math.sin(a1):.1f} Z" fill="{GRN}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
        pie += grp(cx, cy, pop(t, tk, 0.3), w)
    pie += f'<line x1="{cx-r}" y1="{cy}" x2="{cx+r}" y2="{cy}" stroke="{BLK}" stroke-width="8"/><line x1="{cx}" y1="{cy-r}" x2="{cx}" y2="{cy+r}" stroke="{BLK}" stroke-width="8"/>'
    out += grp(cx, cy, pop(t, 0.15), pie)
    out += grp(745, 610, pop(t, 0.3), pill(745, 610, "本人の厚生年金の", 40, 410))
    out += grp(745, 740, pop(t, 0.35 * T + 1.0) * (1 + 0.04 * math.sin(t * 7)), txt(745, 790, "4分の3", 112, PNK))
    out += grp(745, 900, pop(t, 0.35 * T + 1.3, 0.3), txt(745, 912, "が家族へ", 60))
    return out


def d4(t, T):
    out = head(t, "ただし注意が2つ", 84, "対象外と請求", 120)
    a = card(100, 570, 410, 310) + person(305, 715, 0.9, BLU) + txt(305, 858, "子のいない配偶者", 44)
    out += grp(305, 725, pop(t, 0.15), a)
    x = (f'<circle cx="480" cy="600" r="52" fill="{PNK}" stroke="{BLK}" stroke-width="7"/>'
         f'<path d="M458 578 L502 622 M502 578 L458 622" stroke="{WHT}" stroke-width="13" stroke-linecap="round"/>')
    out += grp(480, 600, pop(t, 0.25 * T), x)
    out += grp(305, 945, pop(t, 0.25 * T + 0.2), pill(305, 945, "遺族基礎年金は対象外", 38, 430, PNK))
    doc = card(600, 570, 350, 310) + f'<rect x="600" y="570" width="350" height="70" rx="20" fill="{BLK}"/>' + txt(775, 620, "請求書", 42, WHT)
    for k in range(3):
        doc += f'<line x1="640" y1="{690+k*56}" x2="{820 if k < 2 else 740}" y2="{690+k*56}" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>'
    out += grp(775, 725, pop(t, 0.55 * T), doc)
    st = f'<circle cx="870" cy="800" r="58" fill="{WHT}" stroke="{PNK}" stroke-width="9"/>' + txt(870, 816, "請求", 44, PNK)
    out += grp(870, 800, pop(t, 0.55 * T + 0.5), st, rot=-14)
    out += grp(775, 945, pop(t, 0.55 * T + 0.6), pill(775, 945, "請求が必要", 40, 300))
    return out


def d5(t, T):
    out = head(t, "年金は", 84, "家族も守る保険", 120)
    for k in range(8):
        x = (150, 215, 280, 800, 865, 930, 110, 970)[k]
        y = 540 + ((t * 420 + k * 97) % 300)
        out += f'<line x1="{x}" y1="{y:.0f}" x2="{x-8}" y2="{y+34:.0f}" stroke="{BLU}" stroke-width="8" stroke-linecap="round"/>'
    out += person(480, 745, 0.9 * pop(t, 0.2), BLU) + person(615, 772, 0.62 * pop(t, 0.3), GRN, "#6B3F1D")
    dy = -8 * abs(math.sin(t * 4))
    um = (f'<line x1="545" y1="{640+dy:.1f}" x2="545" y2="{815+dy:.1f}" stroke="{BLK}" stroke-width="9" stroke-linecap="round"/>'
          f'<path d="M300 {648+dy:.1f} Q545 {410+dy:.1f} 790 {648+dy:.1f} Q730 {610+dy:.1f} 667 {648+dy:.1f} Q606 {610+dy:.1f} 545 {648+dy:.1f} Q484 {610+dy:.1f} 422 {648+dy:.1f} Q360 {610+dy:.1f} 300 {648+dy:.1f} Z" fill="{PNK}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>')
    out += grp(545, 640, pop(t, 0.4), um)
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["のこされた家族に、年金が出ます。", "子ども1人なら、ねんに約109万円。"], cap="遺族年金という制度", note="※令和8年度・子1人の配偶者の遺族基礎年金", draw=d0,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.3", "tick"), ("f0.3+1.0", "ding")]),
    dict(narr=["もらえるのは、子どものいる配偶者か、子ども本人。"], cap="子のある配偶者か、子", note="※子は18歳になった年度の3月末まで", draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.45", "pop"), ("f0.7", "ding")]),
    dict(narr=["金額は、ねんに約85万円。", "子ども1人につき、約24万円プラス。"], cap="3人目からは81,300円", note="※令和8年度・昭和31年4月2日以後生まれの額", draw=d2,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.3", "drop"), ("f0.5", "drop"), ("f0.72", "pop")]),
    dict(narr=["厚生年金に入っていた人なら、上乗せも。", "本人の厚生年金の、よんぶんのさんです。"], cap="遺族厚生年金は4分の3", note="※老齢厚生年金の報酬比例部分をもとに計算", draw=d3,
         sfx=[(0.0, "whoosh"), (0.15, "pop")] + [(f"f0.35+{k*0.35:.2f}", "tick") for k in range(3)] + [("f0.35+1.0", "ding")]),
    dict(narr=["ただし、子どもがいないと、遺族基礎年金は出ません。", "請求も必要です。"], cap="子がいないと基礎年金なし", note="※保険料を納めていることも条件です", draw=d4,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.25", "drop"), ("f0.55", "pop"), ("f0.55+0.5", "ding")]),
    dict(narr=["年金は、家族を守る保険でもある。", "フォローして、学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.4, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v081_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v081_izokunenkin.mp4")
