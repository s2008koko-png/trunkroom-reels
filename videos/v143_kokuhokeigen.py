"""#143 倒産・解雇などで失業した人の国民健康保険料（税）の軽減
厚生労働省「国民健康保険の保険料・保険税について」:
・対象：雇用保険の特定受給資格者（倒産・解雇などにより離職した者）／
        雇用保険の特定理由離職者（雇い止めや、疾病等の正当な理由のある自己都合により離職した者）
・失業時からその翌年度末までの間、前年所得の給与所得を、30/100として算定。
・くわしくは、お住まいの市町村（特別区を含む）の国民健康保険の窓口へ。
厚生労働省 神奈川労働局・ハローワーク「雇用保険受給者のみなさまへ」（R7.4）:
・倒産や解雇などによる離職（特定受給資格者）や、雇い止めなどによる離職（特定理由離職者）をされた方の国民健康保険料（税）が軽減される。
・軽減を受けるには届け出が必要。詳しくは最寄りの市町村の国民健康保険担当へ。
Sources (fetched 2026-12-28 JST):
厚生労働省 国民健康保険の保険料・保険税について https://www.mhlw.go.jp/stf/newpage_21517.html
厚生労働省 神奈川労働局 雇用保険受給者のみなさまへ https://jsite.mhlw.go.jp/kanagawa-hellowork/content/contents/001530360.pdf"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#D8D8D8"
SKIN = "#FFD9B0"


def person(cx, cy, col, happy=True):
    m = (f'<path d="M{cx-14} {cy-40} Q{cx} {cy-26} {cx+14} {cy-40}" fill="none" stroke="{BLK}" stroke-width="5" stroke-linecap="round"/>' if happy else
         f'<path d="M{cx-14} {cy-32} Q{cx} {cy-44} {cx+14} {cy-32}" fill="none" stroke="{BLK}" stroke-width="5" stroke-linecap="round"/>')
    return (f'<path d="M{cx-64} {cy+110} L{cx-64} {cy+36} Q{cx-64} {cy-10} {cx} {cy-10} Q{cx+64} {cy-10} {cx+64} {cy+36} L{cx+64} {cy+110} Z" fill="{col}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
            f'<circle cx="{cx}" cy="{cy-56}" r="44" fill="{SKIN}" stroke="{BLK}" stroke-width="8"/>'
            f'<circle cx="{cx-15}" cy="{cy-60}" r="6" fill="{BLK}"/><circle cx="{cx+15}" cy="{cy-60}" r="6" fill="{BLK}"/>' + m)


def weight(cx, cy, s=1.0, label="保険料"):
    """Iron weight, 260 wide x 230 tall at s=1."""
    g = (f'<circle cx="{cx}" cy="{cy-100}" r="34" fill="none" stroke="{BLK}" stroke-width="18"/>'
         f'<polygon points="{cx-90},{cy-80} {cx+90},{cy-80} {cx+130},{cy+115} {cx-130},{cy+115}" fill="#3A3A3A" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         + txt(cx, cy + 48, label, 60, WHT))
    return grp(cx, cy + 115, s, g)


def check(cx, cy, p, r=30):
    if p <= 0:
        return ""
    a = clamp(p / 0.4)
    b = clamp((p - 0.4) / 0.6)
    d = f'M{cx-r} {cy} L{cx-r+r*0.7*a:.1f} {cy+r*0.7*a:.1f}'
    if b > 0:
        d += f' L{cx-r*0.3+r*1.4*b:.1f} {cy+r*0.7-r*1.5*b:.1f}'
    return f'<path d="{d}" fill="none" stroke="{GRN}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>'


def d0(t, T):
    out = head(t, "倒産・解雇で失業した人", 76, "国保が軽くなる", 120)
    t1 = 0.45 * T
    p = prog(t, t1, 0.9)
    s = 1.15 - 0.45 * p
    sh = 5 * math.sin(t * 30) * (1 if 0 < t - t1 < 0.9 else 0)
    out += grp(300, 780, pop(t, 0.1), person(300, 790 - (14 * abs(math.sin(t * 5)) if p >= 1 else 0), BLU, happy=p >= 1))
    out += grp(690, 760, pop(t, 0.2), weight(690 + sh, 735, s))
    out += grp(690, 590, pop(t, t1 + 0.9), pill(690, 590, "軽くなる", 50, 300, PNK))
    for k in range(3):
        q = prog(t, t1 + k * 0.15, 0.7)
        if 0 < q < 1:
            out += txt(520 + k * 170, 690 - 110 * q, "↓", 70, PNK).replace("<text", f'<text opacity="{1 - q:.2f}"')
    return out


def d1(t, T):
    out = head(t, "前の年の給与所得を", 80, "3割として計算", 120)
    t1 = 0.45 * T
    g, p = gauge(t, t1, 0.30)
    out += grp(540, 655, pop(t, 0.2), g)
    out += grp(540, 775, pop(t, 0.3), pill(540, 775, "前の年の給与所得", 40, 420))
    val = int(round(100 - 70 * p))
    shake = 10 * math.sin(t * 40) * (1 - clamp((t - t1 - 1.0) / 0.5)) if t > t1 + 1.0 else 0
    return out + grp(540, 900, pop(t, 0.35), txt(540 + shake, 965, f"{val}%", 170, PNK if p >= 1 else BLK))


def d2(t, T):
    out = head(t, "対象になるのは", 80, "こんな理由の離職", 104)
    rows = (("倒産・解雇", 0.08 * T, RED), ("雇い止め", 0.3 * T, BLU), ("病気など正当な理由", 0.55 * T, GRN))
    for k, (lab, t0, col) in enumerate(rows):
        y = 545 + k * 150
        dot = f'<circle cx="190" cy="{y+65}" r="{34 + 4 * math.sin(t * 6 + k):.1f}" fill="{col}" stroke="{BLK}" stroke-width="7"/>' + txt(190, y + 82, str(k + 1), 46, WHT)
        out += grp(540, y + 65, pop(t, t0), card(110, y, 860, 130, dot + txt(250, y + 85, lab, 54, BLK, "start")))
        out += check(900, y + 62, prog(t, t0 + 0.35, 0.4))
    return out


def d3(t, T):
    out = head(t, "期間は失業のときから", 80, "次の年度の終わりまで", 88)
    out += grp(540, 720, pop(t, 0.1), f'<rect x="120" y="660" width="420" height="120" rx="12" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
               f'<rect x="540" y="660" width="420" height="120" rx="12" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>')
    t1, d = 0.3 * T, 0.4 * T
    p = prog(t, t1, d)
    if p > 0:
        out += f'<rect x="300" y="668" width="{652 * p:.1f}" height="104" rx="8" fill="{PNK}"/>'
        out += f'<line x1="540" y1="664" x2="540" y2="776" stroke="{BLK}" stroke-width="8"/>'
    out += grp(330, 835, pop(t, 0.2), txt(330, 850, "失業した年度", 44))
    out += grp(750, 835, pop(t, 0.3), txt(750, 850, "次の年度", 44))
    pin = (f'<line x1="300" y1="610" x2="300" y2="664" stroke="{BLK}" stroke-width="8"/>' + pill(300, 585, "失業", 44, 200))
    out += grp(300, 600, pop(t, 0.2 * T), pin)
    out += grp(850, 585, pop(t, t1 + d), pill(850, 585, "ここまで", 42, 240, GRN))
    out += grp(540, 940, pop(t, t1 + d + 0.2) * (1 + 0.03 * math.sin(t * 8)), pill(540, 940, "次の年度の終わりまで", 48, 600, PNK))
    return out


def d4(t, T):
    out = head(t, "ただし自動ではない", 80, "届け出が必要", 120)
    out += grp(770, 600, pop(t, 0.15), pill(770, 600, "国保の窓口", 44, 320, BLU))
    out += grp(770, 760, pop(t, 0.2), person(770, 730, GRN) + f'<rect x="570" y="790" width="400" height="120" rx="12" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
               + txt(770, 868, "市区町村", 50))
    p = prog(t, 0.2 * T, 1.2)
    px = 170 + 240 * p
    py = 790 - (12 * abs(math.sin(t * 9)) if p < 1 else 0)
    out += grp(px, 790, pop(t, 0.1), person(px, py, PNK))
    fx, fy = px + 86, py + 20
    f = (f'<rect x="{fx-36:.1f}" y="{fy-46:.1f}" width="72" height="92" rx="8" fill="{WHT}" stroke="{BLK}" stroke-width="6"/>'
         f'<line x1="{fx-20:.1f}" y1="{fy-18:.1f}" x2="{fx+20:.1f}" y2="{fy-18:.1f}" stroke="{BLK}" stroke-width="5"/><line x1="{fx-20:.1f}" y1="{fy+4:.1f}" x2="{fx+20:.1f}" y2="{fy+4:.1f}" stroke="{BLK}" stroke-width="5"/>'
         f'<line x1="{fx-20:.1f}" y1="{fy+26:.1f}" x2="{fx+4:.1f}" y2="{fy+26:.1f}" stroke="{PNK}" stroke-width="6"/>')
    out += grp(fx, fy, pop(t, 0.25), f, rot=8)
    out += grp(330, 960, pop(t, 0.5 * T), pill(330, 960, "届け出", 48, 260, PNK))
    return out


def d5(t, T):
    out = head(t, "失業したら国保の", 80, "軽減を確認しよう", 104)
    out += grp(540, 700, pop(t, 0.2), person(540, 700 - 18 * abs(math.sin(t * 6)), BLU))
    for k, cx in enumerate((270, 810)):
        out += grp(cx, 720, pop(t, 0.35 + k * 0.15), weight(cx, 690 + 6 * math.sin(t * 6 + k * 2), 0.5, ""))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["倒産や解雇で失業した人は、国民健康保険の保険料が、軽くなります。"], cap="国保の保険料が軽減", note="※倒産・解雇・雇い止めなどで離職した人", draw=d0,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), ("f0.45", "drop"), ("f0.45+0.9", "ding")]),
    dict(narr=["保険料を決めるとき、前の年の給与所得を、3割とみなして計算します。"], cap="給与所得を3割で計算", note="※前年の給与所得を30/100として算定", draw=d1,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.45", "drop"), ("f0.45+1.0", "ding")]),
    dict(narr=["対象は、倒産や解雇、やといどめなどで離職した人。", "病気など、正当な理由のある退職も対象。"], cap="倒産・解雇・雇い止め", note="※特定受給資格者・特定理由離職者", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.08", "pop"), ("f0.3", "pop"), ("f0.55", "pop"), ("f0.55+0.35", "ding")]),
    dict(narr=["期間は、失業したときから、次の年度の終わりまで。"], cap="次の年度の終わりまで", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.2", "pop"), ("f0.3", "swish"), ("f0.7", "ding")]),
    dict(narr=["ただし、届け出が必要。", "市区町村の、国民健康保険の窓口に聞いてみて。"], cap="市区町村の窓口へ", draw=d4,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.2", "tick"), ("f0.2+0.4", "tick"), ("f0.2+0.8", "tick"), ("f0.5", "ding")]),
    dict(narr=["失業したら、こくほの軽減を確認。", "フォローして、お金を学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.35, "pop"), (0.5, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v143_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v143_kokuhokeigen.mp4")
