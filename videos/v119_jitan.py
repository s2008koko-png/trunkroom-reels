"""#119 育児時短就業給付金（雇用保険）
2025（令和7）年4月1日創設。2歳未満の子を養育するために、1週間当たりの所定労働時間を短縮して就業する
雇用保険の被保険者が対象（育児休業給付から引き続く場合、または開始前2年間に被保険者期間12か月などの要件あり）。
支給額：育児時短就業中の各月に支払われた賃金額 × 10%
  （その月の賃金が育児時短就業開始時賃金月額の90%以下の場合。90%超〜100%未満は支給率を調整して低くなる。
    100%以上は支給なし。賃金＋給付が支給限度額484,121円〈2027年7月31日まで〉をこえる分は出ない。）
期間：時短就業を始めた月〜子が2歳に達する日の前日の属する月など。
手続き：原則、事業主が事業所の所在地を管轄するハローワークへ（本人が希望すれば本人も可）。
パンフレットの計算例：開始時賃金月額30万円・支払われた賃金20万円 → 2万円／賃金28万円 → 18,004円（約6.43%）。
Sources (fetched 2026-12-20):
厚生労働省 育児時短就業給付の内容と支給申請手続（2026〈令和8〉年8月1日時点版）
  https://www.mhlw.go.jp/content/11600000/001395102.pdf"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#C9CDD2"
SKIN = "#FFD9B0"


def clock(cx, cy, t, r=110, frac=1.0):
    """Clock whose working-time wedge covers `frac` of a 3/4 turn."""
    a1 = -90 + 270 * frac
    x1, y1 = cx + (r - 14) * math.cos(math.radians(a1)), cy + (r - 14) * math.sin(math.radians(a1))
    large = 1 if 270 * frac > 180 else 0
    g = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{WHT}" stroke="{BLK}" stroke-width="10"/>'
    g += f'<path d="M{cx} {cy} L{cx} {cy-r+14} A{r-14} {r-14} 0 {large} 1 {x1:.1f} {y1:.1f} Z" fill="{BLU}" opacity="0.85"/>'
    for k in range(12):
        a = math.radians(k * 30)
        g += f'<line x1="{cx+(r-22)*math.sin(a):.1f}" y1="{cy-(r-22)*math.cos(a):.1f}" x2="{cx+(r-8)*math.sin(a):.1f}" y2="{cy-(r-8)*math.cos(a):.1f}" stroke="{BLK}" stroke-width="6"/>'
    h = math.radians(a1)
    g += f'<line x1="{cx}" y1="{cy}" x2="{cx+(r-40)*math.cos(h):.1f}" y2="{cy+(r-40)*math.sin(h):.1f}" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>'
    g += f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy-r+30}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="10" fill="{PNK}"/>'
    return g


def baby(cx, cy, t, s=1.0):
    sw = 5 * math.sin(t * 4)
    g = (f'<circle cx="{cx}" cy="{cy}" r="78" fill="{SKIN}" stroke="{BLK}" stroke-width="8"/>'
         f'<path d="M{cx-10} {cy-76} Q{cx+10} {cy-112} {cx+26} {cy-84}" fill="none" stroke="{BLK}" stroke-width="7" stroke-linecap="round"/>'
         f'<path d="M{cx-44} {cy-8} Q{cx-32} {cy-22} {cx-20} {cy-8}" fill="none" stroke="{BLK}" stroke-width="6" stroke-linecap="round"/>'
         f'<path d="M{cx+20} {cy-8} Q{cx+32} {cy-22} {cx+44} {cy-8}" fill="none" stroke="{BLK}" stroke-width="6" stroke-linecap="round"/>'
         f'<circle cx="{cx-50}" cy="{cy+20}" r="13" fill="{PNK}" opacity="0.5"/><circle cx="{cx+50}" cy="{cy+20}" r="13" fill="{PNK}" opacity="0.5"/>'
         f'<circle cx="{cx}" cy="{cy+34}" r="17" fill="{BLU}" stroke="{BLK}" stroke-width="6"/><circle cx="{cx}" cy="{cy+34}" r="6" fill="{WHT}"/>')
    return grp(cx, cy, s, g, rot=sw)


def bldg(cx, cy, col, s=1.0):
    g = f'<rect x="{cx-90}" y="{cy-110}" width="180" height="220" rx="8" fill="{col}" stroke="{BLK}" stroke-width="8"/>'
    for r in range(3):
        for c in range(3):
            g += f'<rect x="{cx-66+c*48}" y="{cy-88+r*52}" width="34" height="34" fill="{WHT}" stroke="{BLK}" stroke-width="5"/>'
    g += f'<rect x="{cx-22}" y="{cy+66}" width="44" height="44" fill="{BLK}"/>'
    return grp(cx, cy, s, g)


def d0(t, T):
    out = head(t, "子育てで時短勤務にすると", 72, "給料の10%がもらえる", 86)
    t0 = 0.3 * T
    p = prog(t, t0, 1.0)
    out += grp(250, 720, pop(t, 0.15), clock(250, 720, t, 120, 1 - 0.25 * p))
    out += grp(250, 910, pop(t, 0.3), pill(250, 910, "はたらく時間↓", 44, 340))
    out += baby(500, 610, t, 0.7 * pop(t, 0.25))
    out += grp(780, 760, pop(t, t0 + 1.0) * (1 + 0.04 * math.sin(t * 8)),
               f'<circle cx="780" cy="760" r="150" fill="{PNK}" stroke="{BLK}" stroke-width="10"/>' + txt(780, 760, "＋10%", 96, WHT) + txt(780, 835, "給付金", 50, YEL))
    return out


def d1(t, T):
    out = head(t, "時短中の給料20万円なら", 76, "＋2万円", 150)
    x = 130
    out += grp(300, 590, pop(t, 0.1), txt(x, 600, "時短の前", 44, BLK, "start"))
    out += hbar(x, 620, 600 * prog(t, 0.2, 0.6), GRY, 90)
    out += grp(x + 300, 665, pop(t, 0.7), txt(x + 300, 685, "30万円", 58, BLK))
    t0 = 0.35 * T
    out += grp(300, 790, pop(t, t0), txt(x, 800, "時短中", 44, BLK, "start"))
    out += hbar(x, 820, 400 * prog(t, t0 + 0.1, 0.6), BLU, 90)
    out += grp(x + 200, 865, pop(t, t0 + 0.6), txt(x + 200, 885, "20万円", 58, WHT))
    t1 = 0.65 * T
    q = prog(t, t1, 0.5)
    out += hbar(x + 400, 820, 40 * q, PNK, 90)
    out += grp(x + 590, 865, pop(t, t1 + 0.4) * (1 + 0.04 * math.sin(t * 8)), pill(x + 600, 865, "＋2万円", 60, 300, PNK))
    return out


def d2(t, T):
    out = head(t, "対象は", 96, "子どもが2歳になる前まで", 76)
    x, y, w = 150, 800, 780
    out += baby(250, 650, t, 0.75 * pop(t, 0.15))
    out += grp(660, 640, pop(t, 0.3), pill(660, 640, "雇用保険に入っている人", 46, 600, BLK, YEL))
    out += grp(540, y + 30, pop(t, 0.2), f'<rect x="{x}" y="{y}" width="{w}" height="60" rx="30" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>')
    t0 = 0.35 * T
    p = prog(t, t0, 1.6)
    out += f'<rect x="{x+6}" y="{y+6}" width="{max(0, (w-12)*p):.1f}" height="48" rx="24" fill="{PNK}"/>' if p > 0 else ""
    for k, lab in enumerate(("0歳", "1歳", "2歳")):
        cx = x + k * w / 2
        out += grp(cx, y + 110, pop(t, 0.3 + k * 0.15), txt(cx, y + 130, lab, 54, PNK if k == 2 and p >= 1 else BLK))
        out += f'<line x1="{cx}" y1="{y-10}" x2="{cx}" y2="{y+70}" stroke="{BLK}" stroke-width="7"/>' if t > 0.3 else ""
    if p > 0:
        out += grp(x + w * p, y + 30, 1, f'<circle cx="{x + w*p:.1f}" cy="{y+30}" r="26" fill="{GLD}" stroke="{BLK}" stroke-width="7"/>')
    return out


def d3(t, T):
    out = head(t, "ただし 給料が", 96, "時短前に近いとへる", 96)
    rows = [("時短前の9割まで", 0.75, "10%", GRN, 0.1 * T), ("9割をこえる", 0.95, "へる", GLD, 0.35 * T), ("時短前と同じ以上", 1.0, "なし", RED, 0.65 * T)]
    for k, (lab, f, res, col, t0) in enumerate(rows):
        y = 545 + k * 150
        out += grp(300, y + 22, pop(t, t0, 0.3), txt(130, y + 38, lab, 44, BLK, "start"))
        if t > t0:
            out += f'<rect x="130" y="{y+54}" width="520" height="62" rx="8" fill="{WHT}" stroke="{BLK}" stroke-width="6"/>'
        out += hbar(130, y + 54, 520 * f * prog(t, t0 + 0.1, 0.6), BLU)
        out += grp(820, y + 85, pop(t, t0 + 0.6, 0.3), pill(820, y + 85, res, 54, 260, col, BLK if col == GLD else WHT))
    return out


def d4(t, T):
    out = head(t, "手続きは", 96, "会社がハローワークへ", 88)
    out += bldg(230, 720, GRY, 0.95 * pop(t, 0.15)) + bldg(850, 720, GRN, 0.95 * pop(t, 0.25))
    out += grp(230, 915, pop(t, 0.3), pill(230, 915, "会社", 50, 220))
    out += grp(820, 915, pop(t, 0.4), pill(820, 915, "ハローワーク", 44, 330, GRN))
    t0 = 0.35 * T
    p = prog(t, t0, 1.2)
    if p > 0:
        x, y = 340 + 400 * p, 720 - 110 * math.sin(math.pi * p)
        doc = (f'<rect x="{x-50}" y="{y-64}" width="100" height="128" rx="8" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
               f'<rect x="{x-36}" y="{y-50}" width="72" height="24" rx="4" fill="{PNK}"/>'
               f'<line x1="{x-32}" y1="{y}" x2="{x+32}" y2="{y}" stroke="{BLK}" stroke-width="6" opacity="0.4"/>'
               f'<line x1="{x-32}" y1="{y+28}" x2="{x+32}" y2="{y+28}" stroke="{BLK}" stroke-width="6" opacity="0.4"/>')
        out += grp(x, y, 1 - 0.3 * clamp((p - 0.8) / 0.2), doc, rot=10 * math.sin(p * 6))
    out += grp(540, 600, pop(t, t0 + 1.2) * (1 + 0.04 * math.sin(t * 8)), pill(540, 600, "申請", 56, 220, PNK))
    return out


def d5(t, T):
    out = head(t, "時短でへった給料を", 92, "少しおぎなう給付金", 96)
    out += grp(250, 700, 0.85 * pop(t, 0.2), clock(250, 700, t, 120, 0.75))
    out += baby(540, 700 - 12 * abs(math.sin(t * 5)), t, 0.8 * pop(t, 0.3))
    for k in range(3):
        out += grp(830, 700, pop(t, 0.35 + k * 0.1), coin(780 + k * 50, 700 - 16 * abs(math.sin(t * 6 + k)), 42))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["2歳未満の子育てで、時短勤務にすると、給料の10パーセントが、もらえます。"], cap="育児時短就業給付金", note="※雇用保険の給付・条件あり", draw=d0,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.3", "drop"), ("f0.3+1.0", "ding")]),
    dict(narr=["たとえば、時短中の給料が20万円なら、2万円です。"], cap="20万円なら＋2万円", note="※時短前の賃金月額30万円の例", draw=d1,
         sfx=[(0.0, "whoosh"), (0.2, "tick"), ("f0.35", "tick"), ("f0.65", "pop"), ("f0.65+0.4", "ding")]),
    dict(narr=["対象は、雇用保険に入っている人。", "子どもが2歳になる前までです。"], cap="子が2歳になる前まで", note="※加入期間などの条件あり", draw=d2,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.35", "swish"), ("f0.35+1.6", "ding")]),
    dict(narr=["ただし、給料が時短前の9割をこえると、へっていきます。", "時短前と同じ以上なら、出ません。"], cap="時短前に近いとへる", note="※上限額もあり", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.1", "tick"), ("f0.35", "tick"), ("f0.65", "tick"), ("f0.65+0.6", "pop")]),
    dict(narr=["手続きは、原則、会社がハローワークにします。"], cap="原則 会社が手続き", draw=d4,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.25, "pop"), ("f0.35", "swish"), ("f0.35+1.2", "ding")]),
    dict(narr=["時短でへった給料を、少しおぎなう給付金。", "フォローして、お金のしくみを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.3, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v119_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v119_jitan.mp4")
