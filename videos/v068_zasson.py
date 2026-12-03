"""#068 雑損控除 — 災害・盗難・横領で生活に必要な資産に損害を受けたら所得から引ける（詐欺・恐喝は対象外）。
Source (fetched 2026-12-03): 国税庁 No.1110 災害や盗難などで資産に損害を受けたとき（雑損控除）（令和8年4月1日現在法令等）
https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1110.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY, DRK = "#BBBBBB", "#555555"


def cloud(cx, cy, s=1.0, bolt=True, t=0.0):
    g = ""
    if bolt:
        g += f'<polygon points="{cx+6},{cy+30} {cx-34},{cy+112} {cx-4},{cy+112} {cx-22},{cy+178} {cx+44},{cy+84} {cx+12},{cy+84} {cx+36},{cy+30}" fill="{GLD}" stroke="{BLK}" stroke-width="6" stroke-linejoin="round" opacity="{0.35 + 0.65 * (int(t * 6) % 2):.2f}"/>'
    g += (f'<path d="M{cx-110} {cy+40} Q{cx-150} {cy+40} {cx-150} {cy} Q{cx-150} {cy-44} {cx-100} {cy-44} Q{cx-80} {cy-100} {cx-10} {cy-90} '
          f'Q{cx+50} {cy-120} {cx+90} {cy-56} Q{cx+150} {cy-50} {cx+150} {cy} Q{cx+150} {cy+40} {cx+110} {cy+40} Z" fill="{DRK}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>')
    return grp(cx, cy, s, g)


def bag(cx, cy, s=1.0):
    """A money bag being carried off (theft)."""
    g = (f'<path d="M{cx-30} {cy-58} Q{cx-96} {cy+10} {cx-70} {cy+72} Q{cx} {cy+104} {cx+70} {cy+72} Q{cx+96} {cy+10} {cx+30} {cy-58} Z" fill="#8B5A2B" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<rect x="{cx-40}" y="{cy-78}" width="80" height="26" rx="10" fill="{BLK}"/>' + txt(cx, cy + 46, "¥", 86, GLD))
    return grp(cx, cy, s, g)


def cross(cx, cy, s):
    g = (f'<line x1="{cx-70}" y1="{cy-70}" x2="{cx+70}" y2="{cy+70}" stroke="{PNK}" stroke-width="26" stroke-linecap="round"/>'
         f'<line x1="{cx+70}" y1="{cy-70}" x2="{cx-70}" y2="{cy+70}" stroke="{PNK}" stroke-width="26" stroke-linecap="round"/>')
    return grp(cx, cy, s, g)


def d0(t, T):
    out = head(t, "空き巣・台風の被害で", 80, "税金が軽くなる", 116)
    sh = 6 * math.sin(t * 30) * (1 - clamp((t - 1.2) / 0.6))
    out += grp(300, 850, 1.5 * pop(t, 0.1), icon("house", 235 + sh, 780))
    out += cloud(300, 640, 0.9 * pop(t, 0.25), True, t)
    for k in range(5):
        y = 700 + ((t * 260 + k * 47) % 130)
        out += f'<line x1="{150+k*70}" y1="{y:.0f}" x2="{138+k*70}" y2="{y+34:.0f}" stroke="{BLU}" stroke-width="7" stroke-linecap="round"/>'
    s = 1.0 - 0.42 * prog(t, 0.5 * T, 1.0)
    out += monster(770, 760 + 60 * (1 - s), RED, t, s * pop(t, 0.4), chomp=False)
    return out + grp(770, 575, pop(t, 0.5), pill(770, 575, "所得税", 46, 240))


def d1(t, T):
    out = head(t, "対象になるのは", 84, "災害・盗難・横領", 104)
    for k, lab in enumerate(("災害", "盗難", "横領")):
        x, t0 = 95 + k * 310, 0.25 + k * 0.28 * T
        cx = x + 135
        if k == 0:
            ic = cloud(cx, 690, 0.62, True, t)
        elif k == 1:
            ic = bag(cx + 10 * math.sin(t * 5), 715, 0.85)
        else:
            dx = 50 * (0.5 + 0.5 * math.sin(t * 4))
            ic = card(cx - 105, 670, 110, 110) + coin(cx + 30 + dx, 725, 32)
        out += grp(cx, 760, pop(t, t0), card(x, 590, 270, 380, ic + txt(cx, 925, lab, 84)))
    return out


def d2(t, T):
    out = head(t, "引ける金額の目安は", 84, "損害−保険金−所得の1割", 76)
    x0, y, w, h = 140, 640, 800, 110
    t1, t2, t3 = 0.28 * T, 0.5 * T, 0.72 * T
    out += grp(540, y + 55, pop(t, 0.15), f'<rect x="{x0}" y="{y}" width="{w}" height="{h}" rx="12" fill="{GLD}" stroke="{BLK}" stroke-width="8"/>')
    out += grp(540, 590, pop(t, 0.25), txt(540, 608, "損害 100万円", 52))
    a = prog(t, t1, 0.5)
    if a > 0:
        out += f'<rect x="{x0+4}" y="{y+4}" width="{156*a:.1f}" height="{h-8}" rx="8" fill="{GRY}"/>'
        out += grp(x0 + 80, y + 60, pop(t, t1 + 0.3, 0.25), txt(x0 + 80, y + 48, "保険金", 36) + txt(x0 + 80, y + 94, "20万", 40))
    b = prog(t, t2, 0.5)
    if b > 0:
        out += f'<rect x="{x0+160}" y="{y+4}" width="{320*b:.1f}" height="{h-8}" fill="{BLU}"/>'
        out += grp(x0 + 320, y + 60, pop(t, t2 + 0.3, 0.25), txt(x0 + 320, y + 48, "所得の1割", 36, WHT) + txt(x0 + 320, y + 94, "40万", 40, WHT))
    c = pop(t, t3)
    if c > 0:
        out += f'<rect x="{x0+480}" y="{y+4}" width="316" height="{h-8}" rx="8" fill="{PNK}"/>' + txt(x0 + 640, y + 72, "のこり", 46, WHT)
        out += grp(640, 880, c, txt(640, 930, "40万円を控除", 100, PNK))
    return out


def d3(t, T):
    out = head(t, "引ききれない分は", 84, "3年くり越せる", 116)
    xs = (230, 540, 850)
    for k, cx in enumerate(xs):
        box = (card(cx - 120, 690, 240, 230) + f'<rect x="{cx-120}" y="690" width="240" height="70" rx="20" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>'
               + txt(cx, 742, f"{k+1}年後", 46, WHT))
        out += grp(cx, 805, pop(t, 0.2 + k * 0.2), box)
    seg = clamp((t - 0.25 * T) / (0.55 * T)) * 2
    k, f = min(1, int(seg)), seg - min(1, int(seg))
    f = 1 - (1 - clamp(f)) ** 2
    x = xs[k] + (xs[k + 1] - xs[k]) * f
    yy = 845 - 190 * math.sin(math.pi * f) * (1 if seg < 2 else 0)
    return out + grp(x, yy, pop(t, 0.5), coin(x, yy, 50))


def d4(t, T):
    out = head(t, "対象外もある", 84, "詐欺・恐喝・ぜいたく品", 80)
    for k, (lab, size) in enumerate((("詐欺", 84), ("恐喝", 84), ("別荘など", 58))):
        x, t0 = 95 + k * 310, 0.2 + k * 0.2
        cx = x + 135
        out += grp(cx, 760, pop(t, t0), card(x, 590, 270, 380, txt(cx, 905 + size * 0.1, lab, size)))
        out += cross(cx, 720, 0.95 * pop(t, 0.3 * T + k * 0.2 * T, 0.3))
    return out


def d5(t, T):
    out = head(t, "被害にあったら", 84, "確定申告で申し出る", 96)
    doc = card(430, 560, 220, 270) + f'<rect x="430" y="560" width="220" height="64" rx="20" fill="{BLU}" stroke="{BLK}" stroke-width="8"/>' + txt(540, 607, "確定申告", 42, WHT)
    for k in range(3):
        doc += f'<line x1="462" y1="{668+k*50}" x2="{618 - 40 * (k == 2)}" y2="{668+k*50}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    out += grp(540, 695 - 14 * abs(math.sin(t * 5)), pop(t, 0.25), doc, rot=3 * math.sin(t * 3))
    out += grp(230, 700, 1.3 * pop(t, 0.35), icon("house", 165, 630))
    out += grp(850, 700, pop(t, 0.45), card(770, 610, 160, 190, txt(850, 690, "領収書", 40) + coin(850, 745, 30)))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["空き巣や台風で、家に被害。", "所得税が軽くなる制度があります。"], cap="雑損控除というしくみ", draw=d0,
         sfx=[(0.0, "whoosh"), (0.25, "pop"), ("f0.5", "drop"), ("f0.5+1.0", "ding")]),
    dict(narr=["対象は、災害、盗難、横領。", "生活に必要なものの損害です。"], cap="生活に必要な資産の損害", draw=d1,
         sfx=[(0.0, "whoosh"), (0.25, "pop"), ("f0.28+0.25", "pop"), ("f0.56+0.25", "pop")]),
    dict(narr=["損害から、保険金と、所得の1割を引きます。", "残りが、所得から引かれます。"], cap="残った分を所得から引く",
         note="※所得400万円・損害100万円・保険金20万円の例", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.28", "tick"), ("f0.5", "tick"), ("f0.72", "ding")]),
    dict(narr=["引ききれない分は、3年間くり越せます。"], cap="翌年から3年くり越し",
         note="※控除額は2つの計算式の多いほう", draw=d3, sfx=[(0.0, "whoosh"), (0.5, "pop"), ("f0.25", "swish"), ("f0.52", "swish"), ("f0.8", "ding")]),
    dict(narr=["ただし、詐欺や恐喝は対象外。", "別荘や、30万円をこえる貴金属なども対象外です。"], cap="詐欺の被害は対象外", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.3", "pop"), ("f0.5", "pop"), ("f0.7", "pop")]),
    dict(narr=["被害にあったら、確定申告で。", "フォローして、お金のしくみを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.25, "pop"), (0.45, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v068_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v068_zasson.mp4")
