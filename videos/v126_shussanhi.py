"""#126 出産費用と医療費控除
対象：妊娠と診断されてからの定期検診・検査の費用、通院費用／出産で入院するとき、電車・バスなどの通常の交通手段が
  困難なため利用したタクシー代／病院に支払う入院中の食事代。
対象外：実家で出産するために帰省する交通費／入院に際し購入した寝巻きや洗面具など身の回り品／出前・外食。
健康保険などから支給される出産育児一時金などは、医療費控除の計算上、医療費から差し引く。出産手当金は差し引かない。
医療費控除の額＝（支払った医療費の合計−保険金などで補てんされる金額）−10万円（総所得金額等200万円未満は5%）・最高200万円。
Sources (fetched 2026-12-23 JST):
国税庁 No.1124 医療費控除の対象となる出産費用の具体例 https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1124.htm
国税庁 No.1120 医療費を支払ったとき（医療費控除） https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1120.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

SKIN = "#FFD9B0"


def maru(cx, cy, r=46, sw=18):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{WHT}" stroke="{GRN}" stroke-width="{sw}"/>'


def batsu(cx, cy, r=42):
    return (f'<line x1="{cx-r}" y1="{cy-r}" x2="{cx+r}" y2="{cy+r}" stroke="{PNK}" stroke-width="22" stroke-linecap="round"/>'
            f'<line x1="{cx+r}" y1="{cy-r}" x2="{cx-r}" y2="{cy+r}" stroke="{PNK}" stroke-width="22" stroke-linecap="round"/>')


def baby(cx, cy, t, s=1.0):
    """Swaddled baby, gently rocking."""
    g = (f'<ellipse cx="{cx+30}" cy="{cy+20}" rx="120" ry="74" fill="{BLU}" stroke="{BLK}" stroke-width="8"/>'
         f'<path d="M{cx-40} {cy-30} Q{cx+40} {cy+30} {cx+130} {cy-20}" fill="none" stroke="{WHT}" stroke-width="10" stroke-linecap="round"/>'
         f'<circle cx="{cx-80}" cy="{cy-24}" r="62" fill="{SKIN}" stroke="{BLK}" stroke-width="8"/>'
         f'<path d="M{cx-108} {cy-30} q10 12 20 0" fill="none" stroke="{BLK}" stroke-width="6" stroke-linecap="round"/>'
         f'<path d="M{cx-72} {cy-30} q10 12 20 0" fill="none" stroke="{BLK}" stroke-width="6" stroke-linecap="round"/>'
         f'<path d="M{cx-94} {cy-2} q14 14 28 0" fill="none" stroke="{BLK}" stroke-width="6" stroke-linecap="round"/>'
         f'<circle cx="{cx-118}" cy="{cy-8}" r="9" fill="{PNK}" opacity="0.6"/><circle cx="{cx-42}" cy="{cy-8}" r="9" fill="{PNK}" opacity="0.6"/>'
         f'<path d="M{cx-86} {cy-84} q10 -22 24 -6" fill="none" stroke="{BLK}" stroke-width="6" stroke-linecap="round"/>')
    return grp(cx, cy, s, g, rot=5 * math.sin(t * 3))


def wheels(xs, y, t, r=26):
    g = ""
    for x in xs:
        a = t * 8
        g += (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{BLK}"/><circle cx="{x}" cy="{y}" r="{r*0.4:.0f}" fill="{WHT}"/>'
              f'<line x1="{x}" y1="{y}" x2="{x+r*0.8*math.cos(a):.1f}" y2="{y+r*0.8*math.sin(a):.1f}" stroke="{WHT}" stroke-width="5"/>')
    return g


def taxi(cx, cy, t, s=1.0):
    g = (f'<path d="M{cx-90} {cy-20} L{cx-60} {cy-84} L{cx+56} {cy-84} L{cx+96} {cy-20} Z" fill="{GLD}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<path d="M{cx-58} {cy-24} L{cx-40} {cy-66} L{cx-6} {cy-66} L{cx-6} {cy-24} Z" fill="{WHT}" stroke="{BLK}" stroke-width="5"/>'
         f'<path d="M{cx+10} {cy-24} L{cx+10} {cy-66} L{cx+44} {cy-66} L{cx+66} {cy-24} Z" fill="{WHT}" stroke="{BLK}" stroke-width="5"/>'
         f'<rect x="{cx-150}" y="{cy-24}" width="300" height="74" rx="24" fill="{GLD}" stroke="{BLK}" stroke-width="8"/>'
         f'<rect x="{cx-36}" y="{cy-116}" width="72" height="34" rx="8" fill="{WHT}" stroke="{BLK}" stroke-width="6"/>' + txt(cx, cy - 90, "TAXI", 22))
    return grp(cx, cy, s, g + wheels((cx - 86, cx + 86), cy + 52, t))


def ic_check(cx, cy):
    """Clipboard with a heart: 検診."""
    return (f'<rect x="{cx-52}" y="{cy-64}" width="104" height="130" rx="12" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
            f'<rect x="{cx-26}" y="{cy-78}" width="52" height="28" rx="8" fill="{BLK}"/>'
            f'<path d="M{cx} {cy+32} C{cx-60} {cy-10} {cx-22} {cy-44} {cx} {cy-14} C{cx+22} {cy-44} {cx+60} {cy-10} {cx} {cy+32} Z" fill="{PNK}"/>')


def ic_train(cx, cy, t):
    g = f'<rect x="{cx-80}" y="{cy-52}" width="160" height="88" rx="18" fill="{GRN}" stroke="{BLK}" stroke-width="7"/>'
    for k in range(2):
        g += f'<rect x="{cx-60+k*66}" y="{cy-36}" width="52" height="38" rx="6" fill="{WHT}" stroke="{BLK}" stroke-width="5"/>'
    return g + wheels((cx - 44, cx + 44), cy + 44, t, 18)


def ic_meal(cx, cy, t):
    g = (f'<rect x="{cx-86}" y="{cy+34}" width="172" height="18" rx="9" fill="#8B5A2B" stroke="{BLK}" stroke-width="6"/>'
         f'<path d="M{cx-64} {cy-6} L{cx+64} {cy-6} Q{cx+58} {cy+36} {cx} {cy+36} Q{cx-58} {cy+36} {cx-64} {cy-6} Z" fill="{WHT}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
         f'<path d="M{cx-52} {cy-8} Q{cx} {cy-58} {cx+52} {cy-8} Z" fill="{WHT}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>')
    for k in (-24, 0, 24):  # steam
        dy = (t * 40 + k) % 30
        g += f'<path d="M{cx+k} {cy-56-dy:.1f} q8 -10 0 -20" fill="none" stroke="{BLK}" stroke-width="5" stroke-linecap="round" opacity="{1-dy/30:.2f}"/>'
    return g


def d0(t, T):
    out = head(t, "赤ちゃんの出産費用", 76, "医療費控除に入る？", 96)
    out += baby(330, 760, t, 1.0)
    # coins fly from the baby to the 医療費 box
    out += card(600, 640, 320, 240, txt(760, 740, "医療費", 64) + txt(760, 820, "控除", 64))
    for k in range(4):
        p = prog(t, 0.6 + k * 0.4, 0.7)
        if 0 < p < 1:
            out += coin(420 + 200 * p, 700 - 130 * math.sin(math.pi * p), 34)
    out += grp(925, 640, pop(t, 0.6 * T) * (1 + 0.05 * math.sin(t * 9)), maru(925, 640, 46))
    return out


def d1(t, T):
    out = head(t, "対象になるもの", 80, "検診・通院・食事", 104)
    items = [("検診・検査", 0.1 * T), ("通院費", 0.3 * T), ("入院の食事", 0.55 * T)]
    for k, (lab, t0) in enumerate(items):
        x = 100 + k * 300
        cx = x + 140
        ic = ic_check(cx, 680) if k == 0 else ic_train(cx, 690, t) if k == 1 else ic_meal(cx, 690, t)
        out += grp(cx, 720, pop(t, t0), card(x, 570, 280, 310, ic + txt(cx, 842, lab, 44)))
        out += grp(x + 240, 590, pop(t, t0 + 0.35), maru(x + 240, 590, 30, 14))
    out += grp(540, 950, pop(t, 0.7 * T), pill(540, 950, "妊娠がわかったあとの分", 44, 640))
    return out


def d2(t, T):
    out = head(t, "入院するときの", 80, "タクシー代も対象", 104)
    out += f'<line x1="90" y1="900" x2="990" y2="900" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>'
    out += grp(865, 750, 1.5, icon("hospital", 800, 680))
    p = prog(t, 0.2, 0.5 * T)
    out += taxi(100 + 420 * p, 820 + 3 * math.sin(t * 20) * (1 - p), t * 2 * (1 - p))
    out += grp(520, 640, pop(t, 0.2 + 0.5 * T) * (1 + 0.05 * math.sin(t * 9)), maru(520, 640, 50))
    out += grp(540, 960, pop(t, 0.3 * T), pill(540, 960, "電車・バスがむずかしいとき", 42, 700))
    return out


def d3(t, T):
    out = head(t, "入らないもの", 80, "帰省・ねまき・外食", 96)
    rows = [("実家に帰る交通費", 0.08 * T), ("ねまき・洗面用具", 0.4 * T), ("出前・外食", 0.62 * T)]
    for k, (lab, t0) in enumerate(rows):
        y = 610 + k * 145
        p = prog(t, t0, 0.4)
        if p <= 0:
            continue
        x = 440 + 500 * (1 - p)
        row = (f'<rect x="{x-320:.1f}" y="{y-52}" width="640" height="104" rx="52" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
               + txt(x, y + 19, lab, 52))
        out += grp(x, y, 1, row, op=p)
        out += grp(880, y, pop(t, t0 + 0.45), batsu(880, y, 36))
    return out


def d4(t, T):
    out = head(t, "ただし 出産育児一時金は", 72, "医療費から引く", 110)
    x0, y, w, h = 120, 620, 840, 120
    cut = 0.62  # share drawn as covered by the lump sum (illustration only)
    out += f'<rect x="{x0}" y="{y}" width="{w}" height="{h}" rx="16" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    p0 = prog(t, 0.2, 0.7)
    out += hbar(x0, y, w * p0, BLU, h=h)
    out += grp(300, 580, pop(t, 0.3), pill(300, 578, "出産の費用", 40, 280, BLU))
    td = 0.35 * T
    pd = prog(t, td + 0.5, 0.8)
    if t > td:
        cw = w * cut
        cx0 = x0 + w - cw
        dy = 130 * pd
        chunk = (f'<rect x="{cx0:.1f}" y="{y+dy:.1f}" width="{cw:.1f}" height="{h}" rx="8" fill="{GRN}" stroke="{BLK}" stroke-width="6"/>'
                 + txt(cx0 + cw / 2, y + dy + 78, "出産育児一時金", 50, WHT))
        if pd > 0:
            out += f'<rect x="{cx0:.1f}" y="{y+3}" width="{cw-3:.1f}" height="{h-6}" fill="{WHT}"/>'
            out += f'<rect x="{x0}" y="{y}" width="{w}" height="{h}" rx="16" fill="none" stroke="{BLK}" stroke-width="8"/>'
        out += grp(cx0 + cw / 2, y + 60 + dy, pop(t, td, 0.3), chunk)
    out += grp(300, 790, pop(t, td + 1.2), txt(265, 812, "のこりで計算", 42, PNK))
    t2 = 0.72 * T
    out += grp(540, 945, pop(t, t2), pill(540, 945, "出産手当金は 引かない", 46, 640))
    return out


def d5(t, T):
    out = head(t, "領収書と通院の記録を", 76, "とっておこう", 120)
    # receipt with zigzag bottom, lines being written
    pts = "170,560 430,560 430,820 " + " ".join(f"{430-26*k},{820 + (22 if k % 2 else 0)}" for k in range(1, 10)) + " 170,820"
    rec = f'<polygon points="{pts}" fill="{WHT}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>' + txt(300, 622, "領収書", 44)
    for k in range(3):
        ww = 190 * prog(t, 0.5 + k * 0.3, 0.3)
        rec += f'<line x1="205" y1="{672+k*46}" x2="{205+ww:.1f}" y2="{672+k*46}" stroke="{BLK}" stroke-width="9" stroke-linecap="round"/>' if ww > 0 else ""
    out += grp(300, 700, pop(t, 0.2), rec, rot=-4)
    out += baby(760, 700 - 8 * abs(math.sin(t * 4)), t, 0.9 * pop(t, 0.35))
    return out + follow(t, 0.5 * T)


SCENES = [
    dict(narr=["出産にかかったお金。", "じつは、医療費控除の対象です。"], cap="出産費用も医療費控除", draw=d0,
         sfx=[(0.0, "whoosh"), (0.6, "tick"), (1.0, "tick"), (1.4, "tick"), (1.8, "tick"), ("f0.6", "ding")]),
    dict(narr=["妊娠がわかったあとの検診や、通院費。", "入院中の食事代も対象です。"], cap="検診・通院・入院の食事", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.1", "pop"), ("f0.3", "pop"), ("f0.55", "pop"), ("f0.7", "tick")]),
    dict(narr=["電車やバスがむずかしいときの、タクシー代も対象。"], cap="入院時のタクシー代", draw=d2,
         sfx=[(0.0, "whoosh"), (0.2, "swish"), ("f0.5+0.2", "ding")]),
    dict(narr=["でも、実家に帰る交通費は対象外。", "ねまきや洗面用具、外食もです。"], cap="これは対象外", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.08+0.45", "drop"), ("f0.4+0.45", "drop"), ("f0.62+0.45", "drop")]),
    dict(narr=["ただし、出産育児一時金は、医療費から引いて計算。", "出産手当金は、引きません。"],
         cap="一時金は引いて計算", note="※図はイメージ・控除は年10万円等をこえた分", draw=d4,
         sfx=[(0.0, "whoosh"), (0.2, "tick"), ("f0.35", "pop"), ("f0.35+0.5", "drop"), ("f0.72", "ding")]),
    dict(narr=["通院の交通費は、記録を。", "フォローして、お金の仕組みを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.5, "tick"), (0.8, "tick"), (1.1, "tick"), ("f0.5", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v126_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v126_shussanhi.mp4")
