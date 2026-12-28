"""#142 歯の治療・歯列矯正と医療費控除
国税庁 No.1128 医療費控除の対象となる歯の治療費の具体例（令和8年4月1日現在法令等）:
・歯科医師による診療または治療の対価で、病状などに応じて一般的に支出される水準を著しく超えない部分の金額は、医療費控除の対象。
・金やポーセレンは歯の治療材料として一般的に使用されているといえるから、これらを使った治療の対価は対象。
・発育段階にある子供の成長を阻害しないようにするために行う不正咬合の歯列矯正のように、年齢や矯正の目的などからみて
  歯列矯正が必要と認められる場合の費用は対象。容ぼうを美化するための費用は対象外。
・治療のための通院費も対象（小さい子の通院に付添が必要なときは付添人の交通費も含む）。
  自家用車で通院したときのガソリン代や駐車場代等は対象外。
国税庁 質疑応答事例「歯列を矯正するための費用」:
・将来の就職や結婚を考慮しての歯列矯正は、一般的に容姿を美化し又は容貌を変えるためのものと認められ、対象とならない。
Sources (fetched 2026-12-28 JST):
国税庁 No.1128 https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1128.htm
国税庁 質疑応答事例 歯列を矯正するための費用 https://www.nta.go.jp/law/shitsugi/shotoku/05/08.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#B8B8B8"
SKIN = "#FFD9B0"
NOTE = "※国税庁 No.1128（令和8年4月1日現在）"


def tooth(cx, cy, s=1.0, fill=WHT, braces=1.0, face=True, rot=0.0):
    """Tooth about 160 wide x 225 tall at s=1. braces = 0..1 how much of the wire is drawn (0 = none)."""
    g = (f'<path d="M{cx-70} {cy-60} Q{cx-80} {cy-112} {cx-35} {cy-100} Q{cx} {cy-86} {cx+35} {cy-100} Q{cx+80} {cy-112} {cx+70} {cy-60} '
         f'Q{cx+62} {cy+10} {cx+45} {cy+90} Q{cx+35} {cy+118} {cx+22} {cy+60} Q{cx} {cy+12} {cx-22} {cy+60} Q{cx-35} {cy+118} {cx-45} {cy+90} '
         f'Q{cx-62} {cy+10} {cx-70} {cy-60} Z" fill="{fill}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>')
    if face:
        g += f'<circle cx="{cx-24}" cy="{cy-58}" r="8" fill="{BLK}"/><circle cx="{cx+24}" cy="{cy-58}" r="8" fill="{BLK}"/>'
    if braces > 0:
        x2 = cx - 66 + 132 * braces
        g += f'<line x1="{cx-66}" y1="{cy-14}" x2="{x2:.1f}" y2="{cy-14}" stroke="{GRY}" stroke-width="8" stroke-linecap="round"/>'
        for dx in (-40, 0, 40):
            if cx + dx <= x2:
                g += f'<rect x="{cx+dx-11}" y="{cy-25}" width="22" height="22" rx="4" fill="{WHT}" stroke="{BLK}" stroke-width="5"/>'
    elif face:
        g += f'<path d="M{cx-18} {cy-30} Q{cx} {cy-14} {cx+18} {cy-30}" fill="none" stroke="{BLK}" stroke-width="6" stroke-linecap="round"/>'
    return grp(cx, cy, s, g, rot=rot)


def maru(cx, cy, r=80, sw=26):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GRN}" stroke-width="{sw}"/>'


def batsu(cx, cy, r=80, sw=30):
    return (f'<line x1="{cx-r}" y1="{cy-r}" x2="{cx+r}" y2="{cy+r}" stroke="{PNK}" stroke-width="{sw}" stroke-linecap="round"/>'
            f'<line x1="{cx+r}" y1="{cy-r}" x2="{cx-r}" y2="{cy+r}" stroke="{PNK}" stroke-width="{sw}" stroke-linecap="round"/>')


def star(cx, cy, r, col=WHT):
    q = r * 0.28
    return (f'<polygon points="{cx},{cy-r} {cx+q},{cy-q} {cx+r},{cy} {cx+q},{cy+q} {cx},{cy+r} {cx-q},{cy+q} {cx-r},{cy} {cx-q},{cy-q}" '
            f'fill="{col}" stroke="{BLK}" stroke-width="5" stroke-linejoin="round"/>')


def d0(t, T):
    out = head(t, "歯の矯正の費用は", 80, "医療費控除に入る？", 96)
    out += tooth(540, 735 - 10 * abs(math.sin(t * 5)), 1.3 * pop(t, 0.1), braces=prog(t, 0.5, 0.8))
    for k, cx in enumerate((230, 850)):
        out += grp(cx, 700, pop(t, 0.3 + k * 0.2), txt(cx, 760, "？", 170, PNK), rot=(-10 + 20 * k) + 8 * math.sin(t * 4 + k))
    out += grp(540, 955, pop(t, 0.6 * T), pill(540, 955, "答えは「目的」で決まる", 44, 560))
    return out


def d1(t, T):
    out = head(t, "子どもの成長のために", 76, "必要な矯正は対象", 104)
    cy = 715 - 8 * abs(math.sin(t * 5))
    kid = (f'<circle cx="270" cy="{cy}" r="100" fill="{SKIN}" stroke="{BLK}" stroke-width="8"/>'
           f'<path d="M180 {cy-48} Q270 {cy-150} 360 {cy-48} Q270 {cy-88} 180 {cy-48} Z" fill="{BLK}"/>'
           f'<circle cx="236" cy="{cy-12}" r="9" fill="{BLK}"/><circle cx="304" cy="{cy-12}" r="9" fill="{BLK}"/>'
           f'<circle cx="212" cy="{cy+22}" r="13" fill="{PNK}" opacity="0.5"/><circle cx="328" cy="{cy+22}" r="13" fill="{PNK}" opacity="0.5"/>'
           f'<rect x="226" y="{cy+28}" width="88" height="40" rx="12" fill="{WHT}" stroke="{BLK}" stroke-width="6"/>'
           f'<line x1="232" y1="{cy+48}" x2="308" y2="{cy+48}" stroke="{GRY}" stroke-width="6"/>'
           f'<line x1="255" y1="{cy+30}" x2="255" y2="{cy+66}" stroke="{BLK}" stroke-width="3"/><line x1="285" y1="{cy+30}" x2="285" y2="{cy+66}" stroke="{BLK}" stroke-width="3"/>')
    out += grp(270, 715, pop(t, 0.15), kid)
    out += grp(270, 905, pop(t, 0.3), pill(270, 905, "成長のため", 44, 300))
    out += tooth(560, 720 + 6 * math.sin(t * 6), 0.9 * pop(t, 0.3), braces=prog(t, 0.6, 0.8))
    t2 = 0.55 * T
    out += grp(830, 715, pop(t, t2), maru(830, 715, 86))
    out += grp(830, 905, pop(t, t2 + 0.25), pill(830, 905, "対象", 50, 220, GRN))
    return out


def d2(t, T):
    out = head(t, "見た目をよくする", 80, "ための矯正は対象外", 96)
    out += tooth(300, 720 + 6 * math.sin(t * 5), 1.05 * pop(t, 0.15), braces=1.0)
    for k, (sx, sy, r) in enumerate(((150, 610, 34), (450, 600, 44), (470, 800, 30), (140, 800, 26))):
        tw = 0.6 + 0.4 * math.sin(t * 7 + k * 1.7)
        out += grp(sx, sy, pop(t, 0.3 + k * 0.1) * tw, star(sx, sy, r), rot=t * 40)
    t2 = 0.3 * T
    out += grp(790, 670, pop(t, t2), batsu(790, 670, 76))
    out += grp(790, 845, pop(t, t2 + 0.25), pill(790, 845, "対象外", 50, 250, PNK))
    out += grp(540, 965, pop(t, 0.55 * T), pill(540, 965, "たとえば 就職や結婚にそなえて", 38, 640))
    return out


def d3(t, T):
    out = head(t, "金やポーセレンの", 80, "治療も対象", 130)
    for k, (cx, fill, lab) in enumerate(((270, GLD, "金"), (810, "#EAF6FF", "ポーセレン"))):
        t0 = 0.15 + k * 0.35
        out += tooth(cx, 690 - 10 * abs(math.sin(t * 5 + k)), 0.95 * pop(t, t0), fill=fill, braces=0)
        sh = (t * 0.9 + k * 0.5) % 1.6
        if 0 < sh < 1:
            out += grp(cx + 70, 590 + 40 * sh, pop(t, t0 + 0.3), star(cx + 70, 590 + 40 * sh, 26 * math.sin(sh * math.pi)))
        out += grp(cx, 850, pop(t, t0 + 0.2), pill(cx, 850, lab, 44, 300))
    t2 = 0.6 * T
    out += grp(540, 690, pop(t, t2), maru(540, 690, 74))
    out += grp(540, 955, pop(t, 0.35 * T), pill(540, 955, "ポーセレン＝陶器のような材料", 38, 620, PNK))
    return out


def d4(t, T):
    out = head(t, "通院費も対象", 96, "車のガソリン代は×", 96)
    bx = 310 + 14 * math.sin(t * 3)
    train = (f'<rect x="{bx-120:.1f}" y="610" width="240" height="130" rx="26" fill="{BLU}" stroke="{BLK}" stroke-width="8"/>'
             f'<rect x="{bx-96:.1f}" y="632" width="80" height="52" rx="8" fill="{WHT}" stroke="{BLK}" stroke-width="5"/>'
             f'<rect x="{bx+16:.1f}" y="632" width="80" height="52" rx="8" fill="{WHT}" stroke="{BLK}" stroke-width="5"/>'
             f'<circle cx="{bx-64:.1f}" cy="750" r="20" fill="{BLK}"/><circle cx="{bx+64:.1f}" cy="750" r="20" fill="{BLK}"/>'
             f'<line x1="140" y1="774" x2="480" y2="774" stroke="{BLK}" stroke-width="7" stroke-linecap="round"/>')
    out += grp(310, 725, pop(t, 0.15), card(110, 560, 400, 330, train + txt(310, 856, "通院費", 54)))
    out += grp(450, 600, pop(t, 0.15 * T + 0.4), maru(450, 600, 46, 18))
    t2 = 0.42 * T
    cx = 770 + 10 * math.sin(t * 3 + 1)
    car = (f'<path d="M{cx-130:.1f} 740 L{cx-130:.1f} 690 Q{cx-126:.1f} 668 {cx-96:.1f} 664 L{cx-60:.1f} 618 Q{cx-52:.1f} 608 {cx-36:.1f} 608 L{cx+50:.1f} 608 Q{cx+66:.1f} 608 {cx+76:.1f} 620 L{cx+104:.1f} 664 Q{cx+130:.1f} 668 {cx+130:.1f} 696 L{cx+130:.1f} 740 Z" fill="{RED}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
           f'<polygon points="{cx-50:.1f},626 {cx+48:.1f},626 {cx+74:.1f},664 {cx-78:.1f},664" fill="{WHT}" stroke="{BLK}" stroke-width="5" stroke-linejoin="round"/>'
           f'<circle cx="{cx-70:.1f}" cy="744" r="26" fill="{BLK}"/><circle cx="{cx+70:.1f}" cy="744" r="26" fill="{BLK}"/>'
           f'<circle cx="{cx-70:.1f}" cy="744" r="10" fill="{WHT}"/><circle cx="{cx+70:.1f}" cy="744" r="10" fill="{WHT}"/>')
    out += grp(770, 725, pop(t, t2), card(570, 560, 400, 330, car + txt(770, 856, "ガソリン・駐車場", 44)))
    out += grp(910, 600, pop(t, t2 + 0.5), batsu(910, 600, 40, 18))
    out += grp(310, 950, pop(t, 0.15 * T + 0.6), pill(310, 950, "対象", 46, 220, GRN))
    out += grp(770, 950, pop(t, t2 + 0.7), pill(770, 950, "対象外", 46, 240, PNK))
    return out


def d5(t, T):
    out = head(t, "歯の矯正が対象かは", 80, "目的で決まる", 130)
    out += tooth(540, 690 - 18 * abs(math.sin(t * 6)), 0.85 * pop(t, 0.2), braces=1.0)
    out += grp(270, 690, pop(t, 0.35), maru(270, 690 + 8 * math.sin(t * 6), 60, 22))
    out += grp(810, 690, pop(t, 0.5), batsu(810, 690 + 8 * math.sin(t * 6 + 2), 56, 24))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["歯の矯正は、医療費控除に入る？", "答えは、目的で決まります。"], cap="歯の矯正と医療費控除", note=NOTE, draw=d0,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), (0.3, "pop"), (0.5, "pop"), ("f0.6", "ding")]),
    dict(narr=["子どもの成長のために必要な矯正は、対象。"], cap="必要な矯正は対象", draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.3, "pop"), ("f0.55", "ding")]),
    dict(narr=["見た目をよくするための矯正は、対象外です。", "たとえば、就職や結婚にそなえた矯正。"], cap="見た目のためは対象外", draw=d2,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.3", "drop"), ("f0.55", "pop")]),
    dict(narr=["きんやポーセレンなど、ふつうに使われる材料の治療も、対象。"], cap="金やポーセレンも対象", note="※一般的な水準を大きくこえる部分は対象外", draw=d3,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.5, "pop"), ("f0.35", "pop"), ("f0.6", "ding")]),
    dict(narr=["通院費も対象。", "でも、自分の車のガソリン代や駐車場代は、対象外です。"], cap="車のガソリン代は対象外", draw=d4,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.15+0.4", "ding"), ("f0.42", "pop"), ("f0.42+0.5", "drop")]),
    dict(narr=["歯の矯正は、目的で決まる。", "フォローして、お金を学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.35, "pop"), (0.5, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v142_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v142_hanochiryo.mp4")
