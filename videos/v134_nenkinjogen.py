"""#134 厚生年金の保険料の上限引上げ（標準報酬月額の上限 65万円→75万円）
厚生年金の保険料＝報酬×保険料率18.3%（事業主と本人が半分ずつ）。標準報酬月額は32等級、現在の上限は65万円。
賃金などが65万円をこえても保険料は増えない（令和8年度の額表：32等級 650,000円・折半額59,475円）。
上限を段階的に引上げ：2027年9月に68万円、2028年9月に71万円、2029年9月に75万円。
厚生労働省の試算（一定の前提）：賃金などが月75万円以上の人＝保険料（本人負担）月9,100円上昇。
その状態が10年続くと年金は月約5,100円増額（一生涯）。賃金などが月65万円以下の人の保険料は変わらない。
Sources (fetched 2026-12-25 JST):
厚生労働省 厚生年金等の標準報酬月額の上限の段階的引上げについて https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/0000147284_00024.html
日本年金機構 厚生年金保険料額表（令和8年度版） https://www.nenkin.go.jp/service/kounen/hokenryo/ryogaku/ryogakuhyo/20200825.files/R08ryougaku.pdf"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#BDBDBD"


def maru(cx, cy, r=46, sw=16):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GRN}" stroke-width="{sw}"/>'


def person(cx, cy, col=BLU, s=1.0):
    g = (f'<path d="M{cx-60} {cy+110} L{cx-60} {cy+40} Q{cx-60} {cy-10} {cx} {cy-10} Q{cx+60} {cy-10} {cx+60} {cy+40} L{cx+60} {cy+110} Z" fill="{col}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<circle cx="{cx}" cy="{cy-60}" r="46" fill="#FFD9B0" stroke="{BLK}" stroke-width="8"/>'
         f'<circle cx="{cx-16}" cy="{cy-64}" r="6" fill="{BLK}"/><circle cx="{cx+16}" cy="{cy-64}" r="6" fill="{BLK}"/>')
    return grp(cx, cy, s, g)


def kaisha(cx, cy, s=1.0):
    g = f'<rect x="{cx-80}" y="{cy-110}" width="160" height="220" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    for r in range(3):
        for c in range(2):
            g += f'<rect x="{cx-52+c*64}" y="{cy-84+r*58}" width="40" height="36" fill="{BLU}" stroke="{BLK}" stroke-width="5"/>'
    g += f'<rect x="{cx-18}" y="{cy+74}" width="36" height="36" fill="{BLK}"/>'
    return grp(cx, cy, s, g)


def slab(cx, y, w=220):
    return f'<ellipse cx="{cx}" cy="{y}" rx="{w/2}" ry="24" fill="{GLD}" stroke="{BLK}" stroke-width="7"/>'


def d0(t, T):
    out = head(t, "月の給料65万円をこえる人", 72, "年金保険料が上がる", 96)
    t1 = 0.45 * T
    p = prog(t, t1, 1.0)
    # coin stack under a "上限" lid that lifts
    base, cx = 960, 330
    n = 6 + int(round(2 * p))
    for k in range(n):
        out += slab(cx, base - k * 36)
    ly = base - 5 * 36 - 66 - 72 * p
    out += f'<line x1="150" y1="{ly:.1f}" x2="510" y2="{ly:.1f}" stroke="{PNK}" stroke-width="16" stroke-linecap="round"/>'
    out += pill(330, ly - 52, "上限", 44, 180, PNK)
    if 0 < p < 1:
        out += f'<polygon points="540,{ly+30:.0f} 570,{ly+30:.0f} 555,{ly-20:.0f}" fill="{PNK}"/>'
    v = 65 + 3 * p
    out += grp(770, 740, 1 + 0.08 * (1 if 0 < p < 1 else 0), txt(770, 780, f"{int(round(v))}万円", 130, PNK if p >= 1 else BLK))
    out += pill(770, 900, "2027年9月から", 46, 400)
    return out


def d1(t, T):
    out = head(t, "保険料は給料の18.3%", 80, "会社と半分ずつ", 120)
    out += person(210, 720, BLU, pop(t, 0.2))
    out += kaisha(870, 700, pop(t, 0.3))
    t1 = 0.45 * T
    p = prog(t, t1, 0.8)
    if p <= 0:
        out += grp(540, 700, pop(t, 0.4), coin(540, 700, 80))
        out += grp(540, 860, pop(t, 0.5), txt(540, 876, "18.3%", 70, BLK))
    else:
        dx = 150 * p
        for sgn in (-1, 1):
            cx = 540 + sgn * dx
            half = (f'<path d="M{cx} {700-70} A70 70 0 0 {0 if sgn < 0 else 1} {cx} {700+70} Z" fill="{GLD}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>')
            out += half
        out += grp(400, 830, pop(t, t1 + 0.5), txt(400, 846, "9.15%", 60, PNK))
        out += grp(680, 830, pop(t, t1 + 0.5), txt(680, 846, "9.15%", 60, PNK))
    out += grp(210, 900, pop(t, 0.3), pill(210, 900, "自分", 44, 180))
    out += grp(870, 900, pop(t, 0.4), pill(870, 900, "会社", 44, 180))
    return out


def d2(t, T):
    out = head(t, "でも計算は", 80, "月65万円まで", 120)
    base, cap_h = 930, 250
    sal = [("50万", 0.77), ("65万", 1.0), ("80万", 1.0), ("100万", 1.0)]
    out += f'<line x1="130" y1="{base+4}" x2="950" y2="{base+4}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    for k, (lab, f) in enumerate(sal):
        tk = 0.12 * T + k * 0.14 * T
        p = prog(t, tk, 0.5)
        x = 170 + k * 200
        # ghost: what it would be without the ceiling
        if k >= 2 and p > 0:
            gh = cap_h * (1.23 if k == 2 else 1.54) * p
            out += f'<rect x="{x}" y="{base-gh:.1f}" width="140" height="{gh:.1f}" rx="8" fill="none" stroke="{GRY}" stroke-width="6" stroke-dasharray="12 10"/>'
        h = cap_h * f * p
        if p > 0:
            out += f'<rect x="{x}" y="{base-h:.1f}" width="140" height="{h:.1f}" rx="8" fill="{PNK if k >= 1 else BLK}" stroke="{BLK}" stroke-width="7"/>'
        out += grp(x + 70, base + 50, pop(t, tk, 0.25), txt(x + 70, base + 62, lab, 44, BLK))
    t2 = 0.62 * T
    q = prog(t, t2, 0.5)
    if q > 0:
        out += f'<line x1="130" y1="{base-cap_h}" x2="{130+820*q:.1f}" y2="{base-cap_h}" stroke="{BLK}" stroke-width="8" stroke-dasharray="18 12"/>'
    out += grp(330, 590, pop(t, t2 + 0.3), pill(330, 590, "月59,475円で同じ", 42, 440))
    return out


def d3(t, T):
    out = head(t, "この上限が3年かけて", 80, "75万円まで上がる", 104)
    base = 965
    steps = [(65, "いま", BLK), (68, "2027年9月", PNK), (71, "2028年9月", PNK), (75, "2029年9月", RED)]
    for k, (v, when, col) in enumerate(steps):
        tk = 0.1 * T + k * 0.2 * T
        p = prog(t, tk, 0.45)
        x = 130 + k * 205
        h = (v - 55) * 16.5 * p
        if p > 0:
            out += f'<rect x="{x}" y="{base-h:.1f}" width="185" height="{h:.1f}" rx="8" fill="{col}" stroke="{BLK}" stroke-width="7"/>'
            out += grp(x + 92, base - h - 40, pop(t, tk + 0.2, 0.25), txt(x + 92, base - h - 20, f"{v}万", 62, col))
            out += grp(x + 92, base - 30, pop(t, tk + 0.3, 0.25), txt(x + 92, base - 20, when, 30, WHT))
    return out


def d4(t, T):
    out = head(t, "ただし払う分がふえると", 76, "将来の年金もふえる", 96)
    t1, t2 = 0.15 * T, 0.5 * T
    a = txt(320, 640, "保険料", 50, BLK) + txt(320, 730, "月+約9,100円", 54, RED) + txt(320, 790, "（本人負担）", 34, BLK)
    out += grp(320, 700, pop(t, t1), card(120, 580, 400, 240, a))
    b = txt(760, 640, "年金", 50, BLK) + txt(760, 730, "月+約5,100円", 54, GRN) + txt(760, 790, "10年つづくと・一生", 34, BLK)
    out += grp(760, 700, pop(t, t2), card(560, 580, 400, 240, b))
    # coins: leave the left card, arrive at the right card
    for k in range(3):
        p = clamp((t - t1 - 0.4 - k * 0.25) / 0.5)
        if 0 < p < 1:
            out += coin(200 + k * 120, 830 + 90 * p, 24)
        p = clamp((t - t2 - 0.4 - k * 0.25) / 0.5)
        if 0 < p < 1:
            out += coin(640 + k * 120, 920 - 90 * p, 24)
    out += grp(540, 945, pop(t, 0.3), pill(540, 945, "月75万円以上の人の例", 44, 560))
    return out


def d5(t, T):
    out = head(t, "月65万円以下の人は", 80, "保険料は変わらない", 96)
    for k, (cx, col) in enumerate(((250, BLU), (540, GRN), (830, RED))):
        out += person(cx, 690 - 16 * abs(math.sin(t * 6 + k * 0.8)), col, 0.8 * pop(t, 0.2 + k * 0.15))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["月給65万円をこえる人。", "2027年9月から、年金の保険料が上がります。"], cap="2027年9月から", note="※厚生年金の上限が65万→68万円に", draw=d0,
         sfx=[(0.0, "whoosh"), ("f0.45", "swish"), ("f0.45+1.0", "ding")]),
    dict(narr=["保険料は、給料の18.3パーセント。", "会社と半分ずつ払います。"], cap="自分の分は9.15%", draw=d1,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.3, "pop"), ("f0.45", "swish"), ("f0.45+0.5", "ding")]),
    dict(narr=["でも計算は、月65万円まで。", "それより上は、同じ保険料です。"], cap="65万円より上は同じ", note="※令和8年度・本人負担の月額", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.12", "tick"), ("f0.26", "tick"), ("f0.40", "tick"), ("f0.54", "tick"), ("f0.62", "ding")]),
    dict(narr=["この上限が、3年かけて、75万円まで上がります。"], cap="68万→71万→75万円", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.1", "tick"), ("f0.3", "tick"), ("f0.5", "tick"), ("f0.7", "ding")]),
    dict(narr=["ただし、年金もふえます。", "10年続くと、月約5,100円ふえる試算です。"], cap="年金も月約5,100円ふえる", csize=58, note="※厚生労働省の試算（一定の前提）", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.15", "pop"), ("f0.5", "pop"), ("f0.5+0.6", "ding")]),
    dict(narr=["月65万円以下なら、変わりません。", "フォローして、お金を学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.35, "pop"), (0.5, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v134_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v134_nenkinjogen.mp4")
