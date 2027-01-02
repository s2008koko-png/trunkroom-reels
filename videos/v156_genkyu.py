"""#156 減給の制裁の上限（労働基準法91条：1回は平均賃金の1日分の半額まで・総額は一賃金支払期の賃金の10分の1まで）
— 厚生労働省 労働条件・職場環境に関するルール / スタートアップ労働条件 Q&A / 山梨労働局「制裁！」"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

PUR = "#9B5DE5"   # 「罰金」モンスター（税の3匹とは別の色）


def check(cx, cy, r=34):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{GRN}" stroke="{BLK}" stroke-width="6"/>'
            f'<polyline points="{cx-r*0.45:.1f},{cy:.1f} {cx-r*0.1:.1f},{cy+r*0.35:.1f} {cx+r*0.5:.1f},{cy-r*0.35:.1f}" fill="none" stroke="{WHT}" stroke-width="{r*0.24:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')


def stopper(x, y0, y1):
    return (f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{y1}" stroke="{BLK}" stroke-width="18" stroke-linecap="round"/>'
            f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{y1}" stroke="{WHT}" stroke-width="6" stroke-linecap="round" stroke-dasharray="14 14"/>')


def d0(t, T):
    out = head(t, "給料からの罰金は", 100, "1回 半日分まで", 112)
    out += grp(540, 585, pop(t, 0.15), pill(540, 585, "1日分の賃金", 46, 380))
    x, y, w, h = 120, 650, 840, 130
    t1 = 0.4 * T
    p = prog(t, t1, 1.0)
    eat = w / 2 * p
    out += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="{GLD}" stroke="{BLK}" stroke-width="8"/>'
    if eat > 8:
        out += f'<rect x="{x+w-eat:.1f}" y="{y+4}" width="{eat-4:.1f}" height="{h-8}" rx="14" fill="{PNK}"/>'
        out += grp(x + w - eat / 2, y + h / 2, pop(t, t1 + 0.9, 0.3), txt(x + w - eat / 2, y + h / 2 + 22, "罰金", 60, WHT))
    out += grp(540, y + h / 2, pop(t, t1 + 0.9, 0.3), stopper(540, y - 30, y + h + 30))
    out += monster(900 - 280 * p, 905, PUR, t, 0.5 * pop(t, 0.3), chomp=p < 1)
    return out + grp(330, 905, pop(t, t1 + 1.1), pill(330, 905, "半分でストップ", 44, 400, PNK))


def d1(t, T):
    out = head(t, "これは「減給の制裁」", 84, "就業規則に定める", 110)
    bx, by, bw, bh = 300, 548, 480, 436
    book = (f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="16" fill="{BLU}" stroke="{BLK}" stroke-width="8"/>'
            f'<rect x="{bx}" y="{by}" width="54" height="{bh}" rx="16" fill="#2A62B8" stroke="{BLK}" stroke-width="8"/>'
            f'<rect x="{bx+84}" y="{by+34}" width="360" height="96" rx="10" fill="{WHT}" stroke="{BLK}" stroke-width="6"/>'
            + txt(bx + 264, by + 104, "就業規則", 62))
    out += grp(540, 766, pop(t, 0.15), book)
    for k in range(2):
        ww = 340 * prog(t, 0.6 + k * 0.3, 0.4)
        if ww > 0:
            out += f'<rect x="{bx+94}" y="{by+166+k*48}" width="{ww:.1f}" height="18" rx="9" fill="{WHT}" opacity="0.85"/>'
    t1 = 0.5 * T
    hl = f'<rect x="{bx+84}" y="{by+280}" width="360" height="104" rx="12" fill="{PNK}" stroke="{BLK}" stroke-width="6"/>' + txt(bx + 264, by + 352, "減給の制裁", 56, WHT)
    out += grp(bx + 264, by + 332, pop(t, t1) * (1 + 0.04 * math.sin(t * 8)), hl)
    return out + grp(bx + bw, by + 280, pop(t, t1 + 0.4), check(bx + bw, by + 280, 46))


def d2(t, T):
    out = head(t, "1日分が1万円なら", 92, "1回5,000円まで", 110)
    t1 = 0.4 * T
    for k in range(10):
        r, c = divmod(k, 5)
        cx, cy = 220 + c * 160, 630 + r * 130
        s = pop(t, 0.1 + k * 0.05, 0.25)
        if r == 0:
            f = prog(t, t1 + c * 0.2, 0.4)
            out += grp(cx, cy, s * (1 - 0.22 * f), coin(cx, cy, 50, PNK if f > 0.5 else GLD, WHT if f > 0.5 else BLK), rot=-18 * f)
        else:
            out += grp(cx, cy, s, coin(cx, cy, 50))
    guard = f'<rect x="146" y="694" width="788" height="132" rx="66" fill="none" stroke="{GRN}" stroke-width="10" stroke-dasharray="26 16"/>'
    out += grp(540, 760, pop(t, t1 + 1.3), guard)
    out += grp(300, 925, pop(t, t1 + 1.0), txt(300, 955, "−5,000円", 84, PNK))
    return out + grp(740, 925, pop(t, t1 + 1.5), pill(740, 925, "のこりは引けない", 40, 390, GRN))


def d3(t, T):
    out = head(t, "何回あっても合計は", 88, "給料の10分の1まで", 100)
    x, y, w, h = 120, 570, 840, 130
    t0, step = 0.22 * T, 0.18 * T
    cut = sum(prog(t, t0 + k * step, 0.4) for k in range(3)) / 3 * (w / 10)
    out += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="{GLD}" stroke="{BLK}" stroke-width="8"/>'
    if cut > 6:
        out += f'<rect x="{x+w-cut:.1f}" y="{y+4}" width="{cut-4:.1f}" height="{h-8}" rx="10" fill="{PNK}"/>'
    for k in range(1, 10):
        out += f'<line x1="{x+w/10*k}" y1="{y+4}" x2="{x+w/10*k}" y2="{y+h-4}" stroke="{BLK}" stroke-width="3" opacity="0.35"/>'
    for k in range(3):
        cx = 250 + k * 290
        out += grp(cx, 790, pop(t, t0 + k * step), pill(cx, 790, f"{k+1}回目", 46, 240, PUR))
    t3 = t0 + 3 * step
    out += grp(x + w * 0.9, y + h / 2, pop(t, t3, 0.3), stopper(x + w * 0.9, y - 28, y + h + 28))
    return out + grp(540, 925, pop(t, t3 + 0.1) * (1 + 0.04 * math.sin(t * 8)), pill(540, 925, "10分の1でストップ", 50, 560, PNK))


def d4(t, T):
    out = head(t, "働いてない時間の分は", 84, "罰金とはべつ", 120)
    cx, cy, r = 250, 730, 128
    a = 90 * prog(t, 0.3, 0.45 * T)
    ar = math.radians(a)
    ex, ey = cx + r * math.sin(ar), cy - r * math.cos(ar)
    clock = f'<circle cx="{cx}" cy="{cy}" r="{r+10}" fill="{WHT}" stroke="{BLK}" stroke-width="10"/>'
    if a > 1:
        clock += f'<path d="M{cx} {cy} L{cx} {cy-r} A{r} {r} 0 0 1 {ex:.1f} {ey:.1f} Z" fill="{PNK}" opacity="0.85"/>'
    for k in range(12):
        q = math.radians(k * 30)
        clock += f'<line x1="{cx+(r-18)*math.sin(q):.1f}" y1="{cy-(r-18)*math.cos(q):.1f}" x2="{cx+(r-2)*math.sin(q):.1f}" y2="{cy-(r-2)*math.cos(q):.1f}" stroke="{BLK}" stroke-width="6" stroke-linecap="round"/>'
    clock += f'<line x1="{cx}" y1="{cy}" x2="{cx-64}" y2="{cy}" stroke="{BLK}" stroke-width="14" stroke-linecap="round"/>'
    clock += f'<line x1="{cx}" y1="{cy}" x2="{cx+(r-26)*math.sin(ar):.1f}" y2="{cy-(r-26)*math.cos(ar):.1f}" stroke="{BLK}" stroke-width="9" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="12" fill="{BLK}"/>'
    out += grp(cx, cy, pop(t, 0.15), clock)
    out += grp(cx, 935, pop(t, 0.5), txt(cx, 950, "15分おくれ", 44))
    t1 = 0.5 * T
    for k in range(8):
        rr, c = divmod(k, 4)
        x, y = 470 + c * 125, 590 + rr * 125
        if k == 0 and t > t1:
            f = prog(t, t1, 0.4)
            b = (f'<rect x="{x}" y="{y}" width="110" height="110" rx="14" fill="{WHT}" stroke="{BLK}" stroke-width="6" stroke-dasharray="14 10"/>'
                 + txt(x + 55, y + 70, "0円", 42, PNK))
            out += grp(x + 55, y + 55, 0.7 + 0.3 * f, b)
        else:
            out += grp(x + 55, y + 55, pop(t, 0.2 + k * 0.05, 0.25), f'<rect x="{x}" y="{y}" width="110" height="110" rx="14" fill="{GLD}" stroke="{BLK}" stroke-width="6"/>' + txt(x + 55, y + 72, "¥", 50))
    return out + grp(712, 915, pop(t, t1 + 0.5), pill(712, 915, "休んだ時間の分だけ", 40, 440))


def d5(t, T):
    out = head(t, "罰金の引きすぎは", 96, "法律でストップ", 120)
    cy = 700 - 16 * abs(math.sin(t * 5))
    sh = (f'<path d="M540 {cy-140:.1f} L664 {cy-96:.1f} L664 {cy+6:.1f} Q664 {cy+104:.1f} 540 {cy+146:.1f} Q416 {cy+104:.1f} 416 {cy+6:.1f} L416 {cy-96:.1f} Z" '
          f'fill="{BLU}" stroke="{BLK}" stroke-width="9" stroke-linejoin="round"/>' + coin(540, cy, 58))
    out += grp(540, cy, pop(t, 0.2), sh)
    for k, (cx, sg) in enumerate(((215, 1), (865, -1))):
        bx = cx - sg * 26 * abs(math.sin(t * 5 + k))
        out += monster(bx, 720, PUR, t + k * 0.4, 0.45 * pop(t, 0.35 + k * 0.15), rot=-sg * 10)
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["遅刻やミスの罰金。", "給料から引けるのは、1回につき、半日分までです。"], cap="会社の罰金には上限", note="※平均賃金の1日分の半額（労基法91条）", draw=d0,
         sfx=[(0.0, "whoosh"), (0.3, "pop"), ("f0.4", "chomp"), ("f0.4+0.9", "ding")]),
    dict(narr=["これを、減給の制裁といいます。", "就業規則に決まりがないと、できません。"], cap="就業規則に定めが必要", draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.5", "pop"), ("f0.5+0.4", "ding")]),
    dict(narr=["たとえば、1日分が1万円の人なら、1回5000円まで。"], cap="1回5,000円まで", note="※平均賃金の1日分が1万円の例", draw=d2,
         sfx=[(0.0, "whoosh")] + [(f"f0.4+{k*0.2:.1f}", "tick") for k in range(5)] + [("f0.4+1.3", "ding")]),
    dict(narr=["何回あっても、合計は、1回の給料の、じゅうぶんのいちまでです。"], cap="合計は10分の1まで", note="※月給なら月給の10分の1まで", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.22", "pop"), ("f0.4", "pop"), ("f0.58", "pop"), ("f0.76", "ding")]),
    dict(narr=["ただし、遅刻して働かなかった時間の給料が出ないのは、罰金とはべつです。"], cap="働いてない分は別", draw=d4,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.3, "swish"), ("f0.5", "drop"), ("f0.5+0.5", "pop")]),
    dict(narr=["引かれすぎかな、と思ったら、給与明細を確認。", "フォローして学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.35, "pop"), (0.5, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v156_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v156_genkyu.mp4")
