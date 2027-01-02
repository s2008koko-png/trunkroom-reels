"""#158 確定申告のマイナポータル連携（源泉徴収票・控除証明書などのデータを一括取得して自動入力・
マイナンバーカード＋スマホ・令和7年分は約408万人が利用・発行元の対応が必要・送信前に内容確認・初回は事前準備）
— 国税庁 マイナポータル連携特設ページ / 令和8年分の確定申告はスマホとマイナポータル連携でもっと便利に！"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#E4E4E4"


def check(cx, cy, r=34):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{GRN}" stroke="{BLK}" stroke-width="6"/>'
            f'<polyline points="{cx-r*0.45:.1f},{cy:.1f} {cx-r*0.1:.1f},{cy+r*0.35:.1f} {cx+r*0.5:.1f},{cy-r*0.35:.1f}" fill="none" stroke="{WHT}" stroke-width="{r*0.24:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')


def phone(x, y, inner="", w=270, h=430):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="34" fill="{BLK}"/>'
            f'<rect x="{x+14}" y="{y+40}" width="{w-28}" height="{h-84}" rx="10" fill="{WHT}"/>'
            f'<circle cx="{x+w/2}" cy="{y+20}" r="7" fill="#555"/><rect x="{x+w/2-36}" y="{y+h-28}" width="72" height="10" rx="5" fill="#555"/>' + inner)


def idcard(x, y):
    """A plain ID card (original shape, no logo)."""
    return (f'<rect x="{x}" y="{y}" width="290" height="186" rx="18" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
            f'<rect x="{x+20}" y="{y+22}" width="96" height="116" rx="8" fill="{GRY}" stroke="{BLK}" stroke-width="5"/>'
            f'<circle cx="{x+68}" cy="{y+64}" r="22" fill="{BLU}"/><path d="M{x+30} {y+136} Q{x+68} {y+70} {x+106} {y+136} Z" fill="{BLU}"/>'
            f'<rect x="{x+136}" y="{y+30}" width="132" height="16" rx="8" fill="{BLK}"/><rect x="{x+136}" y="{y+62}" width="104" height="14" rx="7" fill="{BLK}" opacity="0.45"/>'
            f'<rect x="{x+136}" y="{y+90}" width="120" height="14" rx="7" fill="{BLK}" opacity="0.45"/>'
            f'<rect x="{x+214}" y="{y+122}" width="52" height="40" rx="8" fill="{GLD}" stroke="{BLK}" stroke-width="5"/>')


def d0(t, T):
    out = head(t, "確定申告の手入力", 100, "じつは自動でできる", 98)
    paper = f'<rect x="130" y="580" width="310" height="370" rx="12" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>' + txt(285, 640, "源泉徴収票", 44)
    for k in range(3):
        paper += f'<rect x="156" y="{682+k*86}" width="258" height="64" rx="8" fill="{GRY}"/>'
    out += grp(285, 765, pop(t, 0.1), paper)
    scr = "".join(f'<rect x="684" y="{624+k*100}" width="202" height="70" rx="10" fill="{GRY}"/>' for k in range(3))
    out += grp(785, 760, pop(t, 0.2), phone(650, 545, scr))
    t1 = 0.4 * T
    for k in range(3):
        f = prog(t, t1 + k * 0.4, 0.55)
        x0, y0, x1, y1 = 285, 714 + k * 86, 785, 659 + k * 100
        x, y = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f - 70 * math.sin(math.pi * f)
        if f >= 1:
            out += f'<rect x="684" y="{624+k*100}" width="202" height="70" rx="10" fill="{GRN}"/>'
        if t > 0.35 + k * 0.1:
            out += grp(x, y, pop(t, 0.35 + k * 0.1, 0.25), f'<rect x="{x-88:.1f}" y="{y-24:.1f}" width="176" height="48" rx="8" fill="{GLD}" stroke="{BLK}" stroke-width="5"/>' + txt(x, y + 15, ("4,500,000", "640,000", "98,000")[k], 34))
    ax = 545 + 14 * math.sin(t * 7)
    return out + grp(545, 600, pop(t, t1), f'<polygon points="{ax-50:.1f},584 {ax+14:.1f},584 {ax+14:.1f},562 {ax+56:.1f},600 {ax+14:.1f},638 {ax+14:.1f},616 {ax-50:.1f},616" fill="{PNK}" stroke="{BLK}" stroke-width="6" stroke-linejoin="round"/>')


def d1(t, T):
    out = head(t, "マイナポータル連携", 96, "国税庁のしくみ", 120)
    out += grp(265, 700, pop(t, 0.15), idcard(120, 607))
    out += grp(265, 870, pop(t, 0.3), pill(265, 870, "マイナンバーカード", 34, 370))
    scr = grp(785, 720, pop(t, 0.5 * T), check(785, 720, 62))
    out += grp(785, 760, pop(t, 0.3), phone(650, 545, scr))
    if t > 0.5:
        for k in range(4):
            x = 430 + (t * 190 + k * 52) % 208
            out += f'<circle cx="{x:.1f}" cy="700" r="13" fill="{PNK}" stroke="{BLK}" stroke-width="5"/>'
    return out + grp(265, 950, pop(t, 0.45), pill(265, 950, "＋ スマホ", 40, 250, PNK))


def d2(t, T):
    out = head(t, "4つのデータが", 110, "まとめて入る", 124)
    items = [("源泉徴収票", 100, 545), ("医療費", 560, 545), ("ふるさと納税", 100, 775), ("保険料", 560, 775)]
    for k, (lab, x, y) in enumerate(items):
        t0 = 0.08 * T + k * 0.18 * T
        out += grp(x + 210, y + 102, pop(t, t0), card(x, y, 420, 205, txt(x + 200, y + 132, lab, 52)))
        out += grp(x + 382, y + 40, pop(t, t0 + 0.3), check(x + 382, y + 40, 28))
    return out


def d3(t, T):
    out = head(t, "去年つかった人は", 100, "約408万人", 140)
    p = prog(t, 0.3, 0.55 * T)
    out += grp(540, 660, pop(t, 0.2), txt(540, 720, f"{int(round(408*p))}万人", 170, PNK if p >= 0.999 else BLK))
    n = int(round(36 * p))
    for k in range(36):
        r, c = divmod(k, 12)
        x, y = 155 + c * 70, 800 + r * 66
        col = BLU if k < n else WHT
        out += (f'<circle cx="{x}" cy="{y}" r="15" fill="{col}" stroke="{BLK}" stroke-width="5"/>'
                f'<path d="M{x-22} {y+46} Q{x} {y+2} {x+22} {y+46} Z" fill="{col}" stroke="{BLK}" stroke-width="5" stroke-linejoin="round"/>')
    return out


def d4(t, T):
    out = head(t, "ただし対応してない", 92, "会社や保険もある", 104)
    rows = [("源泉徴収票", True, 0.1), ("医療費", True, 0.22 * T), ("対応してない発行元", False, 0.45 * T)]
    for k, (lab, ok, t0) in enumerate(rows):
        y = 548 + k * 150
        out += grp(540, y + 62, pop(t, t0), card(110, y, 860, 124, txt(150, y + 82, lab, 54, BLK if ok else "#777", "start")))
        if ok:
            out += grp(890, y + 62, pop(t, t0 + 0.3), check(890, y + 62, 38))
        else:
            out += grp(890, y + 62, pop(t, t0 + 0.3) * (1 + 0.08 * math.sin(t * 8)), f'<circle cx="890" cy="{y+62}" r="38" fill="{PNK}" stroke="{BLK}" stroke-width="6"/>' + txt(890, y + 82, "？", 52, WHT))
    mx, my = 560 + 170 * math.sin(t * 1.6), 770 + 150 * math.sin(t * 1.1)
    mag = (f'<line x1="{mx+44:.1f}" y1="{my+44:.1f}" x2="{mx+104:.1f}" y2="{my+104:.1f}" stroke="{BLK}" stroke-width="22" stroke-linecap="round"/>'
           f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="60" fill="{BLU}" fill-opacity="0.18" stroke="{BLK}" stroke-width="12"/>')
    return out + grp(mx, my, pop(t, 0.6 * T), mag)


def d5(t, T):
    out = head(t, "はじめての人は", 104, "準備を早めに", 130)
    dy = -20 * abs(math.sin(t * 6))
    out += grp(540, 690 + dy, 0.62 * pop(t, 0.25), phone(405, 475 + dy, check(540, 650 + dy, 62)))
    for k, (cx, cy) in enumerate(((250, 640), (830, 640), (290, 790), (790, 790))):
        s = pop(t, 0.4 + k * 0.12) * (0.8 + 0.25 * math.sin(t * 7 + k * 1.7))
        pts = " ".join(f"{cx+(34 if j%2==0 else 13)*math.sin(j*math.pi/4):.1f},{cy-(34 if j%2==0 else 13)*math.cos(j*math.pi/4):.1f}" for j in range(8))
        out += grp(cx, cy, s, f'<polygon points="{pts}" fill="{PNK if k%2 else WHT}" stroke="{BLK}" stroke-width="6" stroke-linejoin="round"/>')
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["確定申告の数字、手で打っていませんか？", "じつは、自動で入力できます。"], cap="マイナポータル連携", draw=d0,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), ("f0.4", "tick"), ("f0.4+0.4", "tick"), ("f0.4+0.8", "tick"), ("f0.4+1.35", "ding")]),
    dict(narr=["マイナポータル連携という、国税庁のしくみです。", "マイナンバーカードと、スマホを使います。"], cap="カードとスマホを使う", draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.3, "pop"), ("f0.5", "ding")]),
    dict(narr=["源泉徴収票、医療費、ふるさと納税、保険料が、まとめて入ります。"], cap="まとめて自動入力", draw=d2,
         sfx=[(0.0, "whoosh")] + [(f"f{0.08+k*0.18:.2f}", "pop") for k in range(4)] + [("f0.62+0.3", "ding")]),
    dict(narr=["去年の申告では、約408万人が使いました。"], cap="約408万人が利用", note="※令和7年分の確定申告（国税庁）", draw=d3,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.3, "swish"), ("f0.55+0.3", "ding")]),
    dict(narr=["ただし、勤め先や保険会社が未対応だと、出てきません。", "送る前に、中身の確認も必要です。"], cap="送る前に中身を確認", draw=d4,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), ("f0.22", "pop"), ("f0.45", "pop"), ("f0.45+0.3", "drop"), ("f0.6", "pop")]),
    dict(narr=["はじめての人は、事前の準備を早めに。", "フォローして学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.25, "pop"), (0.4, "pop"), (0.52, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v158_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v158_mynarenkei.mp4")
