"""#073 株のもうけにかかる税金 — もうけ（売値−買値−手数料）に20.315%。特定口座（源泉徴収あり）は申告不要にできる。損は申告で3年くりこせる。
Rules only — not advice to buy or sell anything.
Sources (fetched 2026-12-05, 令和8年4月1日現在法令等):
国税庁 No.1463 株式等を譲渡したときの課税（申告分離課税） https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1463.htm
国税庁 No.1476 特定口座制度（15.315%＋住民税5%・申告不要） https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1476.htm
国税庁 No.1474 上場株式等に係る譲渡損失の損益通算及び繰越控除（翌年以後3年間） https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1474.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#BBBBBB"
PTS = [(150, 780), (270, 745), (370, 770), (490, 690), (600, 712), (730, 625), (880, 580)]


def chart(p, dy=0):
    """Rising line chart drawn up to progress p (0..1), with a dot at the tip."""
    g = f'<polyline points="120,{560+dy} 120,{800+dy} 960,{800+dy}" fill="none" stroke="{BLK}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    if p <= 0:
        return g
    n = len(PTS) - 1
    f = p * n
    k = min(int(f), n - 1)
    r = f - k
    tip = (PTS[k][0] + (PTS[k + 1][0] - PTS[k][0]) * r, PTS[k][1] + (PTS[k + 1][1] - PTS[k][1]) * r)
    pts = " ".join(f"{x},{y+dy}" for x, y in PTS[:k + 1]) + f" {tip[0]:.1f},{tip[1]+dy:.1f}"
    g += f'<polyline points="{pts}" fill="none" stroke="{PNK}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<circle cx="{tip[0]:.1f}" cy="{tip[1]+dy:.1f}" r="20" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    return g


def building(cx, by):
    """Office building, base at y=by, 180 wide x 230 tall."""
    g = f'<rect x="{cx-90}" y="{by-230}" width="180" height="230" rx="10" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    for r in range(3):
        for c in range(3):
            g += f'<rect x="{cx-66+c*48}" y="{by-206+r*52}" width="34" height="34" fill="{BLU}" stroke="{BLK}" stroke-width="5"/>'
    return g + f'<rect x="{cx-22}" y="{by-50}" width="44" height="50" fill="{BLK}"/>'


def hall(cx, by):
    """Public office with columns, base at y=by, about 200 wide."""
    g = (f'<polygon points="{cx-110},{by-150} {cx},{by-225} {cx+110},{by-150}" fill="{GLD}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<rect x="{cx-110}" y="{by-30}" width="220" height="30" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>')
    for k in range(4):
        g += f'<rect x="{cx-88+k*51}" y="{by-142}" width="24" height="108" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
    return g


def d0(t, T):
    out = head(t, "株で10万円もうけたら", 80, "約2万円が税金", 120)
    out += chart(prog(t, 0.1, 0.4 * T))
    t0 = 0.5 * T
    p = prog(t, t0, 1.0)
    val = int(round(100000 - 20315 * p))
    shake = 8 * math.sin(t * 40) * (1 - clamp((t - t0 - 1.0) / 0.5)) if t > t0 + 1.0 else 0
    out += grp(540, 930, pop(t, 0.3), txt(540 + shake, 975, f"{val:,}円", 124, PNK if p >= 1 else BLK))
    out += grp(350, 610, pop(t, t0 + 1.0), pill(350, 610, "税金 −20,315円", 40, 380, PNK), rot=-4)
    return out


def d1(t, T):
    out = head(t, "税金がかかるのは", 84, "もうけた分だけ", 116)
    base, t1, t2 = 965, 0.2 * T, 0.45 * T
    out += f'<line x1="130" y1="{base+4}" x2="700" y2="{base+4}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    h1 = 300 * prog(t, 0.2, 0.5)
    out += f'<rect x="180" y="{base-h1:.1f}" width="190" height="{h1:.1f}" rx="6" fill="{BLU}" stroke="{BLK}" stroke-width="7"/>' if h1 > 1 else ""
    out += grp(275, 880, pop(t, 0.5, 0.3), txt(275, 900, "買った", 50, WHT)) + grp(275, 630, pop(t, 0.6, 0.3), txt(275, 646, "50万円", 48))
    h2 = 300 * prog(t, t1, 0.5)
    out += f'<rect x="460" y="{base-h2:.1f}" width="190" height="{h2:.1f}" rx="6" fill="{BLU}" stroke="{BLK}" stroke-width="7"/>' if h2 > 1 else ""
    h3 = 60 * prog(t, t1 + 0.5, 0.4)
    out += f'<rect x="460" y="{base-300-h3:.1f}" width="190" height="{h3:.1f}" rx="6" fill="{GLD}" stroke="{BLK}" stroke-width="7"/>' if h3 > 1 else ""
    out += grp(555, 880, pop(t, t1 + 0.3, 0.3), txt(555, 900, "売った", 50, WHT)) + grp(555, 570, pop(t, t1 + 0.9, 0.3), txt(555, 590, "60万円", 48))
    out += grp(840, 635, pop(t, t2) * (1 + 0.03 * math.sin(t * 9)), pill(840, 635, "もうけ10万円", 40, 300, PNK))
    out += grp(690, 635, pop(t, t2, 0.25), f'<line x1="662" y1="635" x2="690" y2="635" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>')
    out += grp(840, 800, pop(t, 0.7 * T), card(710, 730, 260, 140, txt(840, 790, "手数料も", 44) + txt(840, 846, "引ける", 44)))
    return out


def d2(t, T):
    out = head(t, "税率は", 84, "20.315%", 150)
    x0, y, h = 120, 620, 110
    w1 = 633 * prog(t, 0.3, 0.6)
    w2 = 207 * prog(t, 0.3 + 0.9, 0.4)
    out += hbar(x0, y, w1, RED, h) + hbar(x0 + 633, y, w2, BLU, h)
    out += grp(436, 790, pop(t, 0.8, 0.3), txt(436, 800, "所得税 15.315%", 48, BLK))
    out += grp(856, 790, pop(t, 1.5, 0.3), txt(856, 800, "住民税 5%", 44, BLK))
    out += monster(210, 675, RED, t, 0.3 * pop(t, 0.9)) + monster(856, 675, BLU, t + 0.3, 0.3 * pop(t, 1.6))
    out += grp(540, 915, pop(t, 0.55 * T), card(180, 850, 720, 130, txt(540, 938, "給料とは別に計算", 64, PNK)))
    return out


def d3(t, T):
    out = head(t, "特定口座の源泉徴収ありなら", 66, "確定申告なしでOK", 100)
    out += grp(230, 700, pop(t, 0.15), building(230, 810)) + grp(230, 866, pop(t, 0.3), pill(230, 866, "証券会社", 40, 250))
    out += grp(850, 700, pop(t, 0.3), hall(850, 810)) + grp(850, 866, pop(t, 0.45), pill(850, 866, "税金", 40, 200))
    t1 = 0.3 * T
    if t > t1:
        for k in range(3):
            f = ((t - t1) * 0.7 + k / 3) % 1.0
            out += grp(0, 0, 1, coin(360 + 350 * f, 700 - 50 * math.sin(math.pi * f), 34), op=clamp(4 * f) * clamp(4 * (1 - f)))
    out += grp(540, 955, pop(t, 0.5 * T), pill(540, 955, "計算も納めるのもおまかせ", 40, 600, PNK))
    return out


def d4(t, T):
    out = head(t, "損をした年は", 84, "申告で3年くりこせる", 88)
    out += grp(540, 585, pop(t, 0.15), pill(540, 585, "確定申告をすると", 44, 440))
    labs = ("今年", "1年後", "2年後", "3年後")
    ts = [0.3 * T + k * 0.14 * T for k in range(4)]   # token arrives at card k (k>=1) at ts[k]
    for k, lab in enumerate(labs):
        x = 100 + k * 225
        lit = k > 0 and t > ts[k]
        c = (f'<rect x="{x}" y="640" width="205" height="250" rx="20" fill="{GLD if lit else WHT}" stroke="{BLK}" stroke-width="8"/>'
             + txt(x + 102, 700, lab, 46))
        out += grp(x + 102, 765, pop(t, 0.2 + k * 0.1), c)
    pos = 0.0
    for k in range(1, 4):
        pos += prog(t, ts[k] - 0.35, 0.35)
    tx = 202 + 225 * pos
    ty = 800 - 60 * abs(math.sin(math.pi * (pos % 1.0)))
    tok = f'<rect x="{tx-70:.1f}" y="{ty-50:.1f}" width="140" height="100" rx="16" fill="{PNK}" stroke="{BLK}" stroke-width="7"/>' + txt(tx, ty + 22, "損", 60, WHT)
    out += grp(tx, ty, pop(t, 0.5), tok)
    out += grp(540, 955, pop(t, 0.75 * T), txt(540, 972, "あとの年のもうけから引ける", 52))
    return out


def d5(t, T):
    out = head(t, "株のもうけには", 84, "約2割の税金", 124)
    out += chart(prog(t, 0.1, 0.35 * T), dy=20)
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["株で10万円もうけても、約2万円は税金です。", "手元には、約8万円。"], cap="もうけの約2割が税金", note="※上場株式・税率20.315%で計算", draw=d0,
         sfx=[(0.0, "whoosh"), (0.1, "swish"), ("f0.5", "drop"), ("f0.5+1.0", "ding")]),
    dict(narr=["計算は、売った金額から、買った金額と手数料を引くだけ。"], cap="売値−(買値+手数料)", draw=d1,
         sfx=[(0.0, "whoosh"), (0.2, "tick"), ("f0.2", "tick"), ("f0.45", "pop"), ("f0.7", "pop")]),
    dict(narr=["税率は、20.315パーセント。", "給料とは、別に計算します。"], cap="給料とは別に計算", note="※所得税15.315%(復興税ふくむ)＋住民税5%", draw=d2,
         sfx=[(0.0, "whoosh"), (0.3, "tick"), (1.2, "tick"), ("f0.55", "ding")]),
    dict(narr=["特定口座の源泉徴収ありなら、証券会社が納めてくれます。", "確定申告は、しなくてOK。"], cap="証券会社が計算して納める", csize=58, draw=d3,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.3, "pop"), ("f0.3", "tick"), ("f0.5", "ding")]),
    dict(narr=["損をした年は、確定申告で、損を3年くりこせます。", "あとのもうけから引けます。"], cap="損は3年間くりこせる", note="※上場株式・毎年の確定申告が必要", draw=d4,
         sfx=[(0.0, "whoosh"), (0.5, "pop"), ("f0.40", "swish"), ("f0.54", "swish"), ("f0.68", "swish"), ("f0.75", "ding")]),
    dict(narr=["株のもうけには、約2割の税金。", "フォローして、学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.1, "swish"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v073_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v073_kabu.mp4")
