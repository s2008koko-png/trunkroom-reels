"""#130 子の看護等休暇
育児・介護休業法16条の2・16条の3。小学校第3学年修了までの子を養育する労働者が事業主に申し出て取得（2025年4月1日から対象拡大・名称変更）。
日数：1年度に5日まで（対象の子が2人以上なら10日まで）。1日単位または時間単位。年次有給休暇とは別に与える必要がある。
取得事由：①病気・けがをした子の看護 ②予防接種・健康診断 ③感染症に伴う学級閉鎖等 ④入園式・卒園式・入学式への参列（③④は2025年4月追加）。
休暇中の給与の有無は会社の定めによる。日々雇用は対象外。労使協定で対象外にできるのは週の所定労働日数が2日以下の労働者。
Sources (fetched 2026-12-24 JST):
厚生労働省 育児休業制度特設サイト 子の看護等休暇 https://www.mhlw.go.jp/seisakunitsuite/bunya/koyou_roudou/koyoukintou/ryouritsu/ikuji/nursing/
厚生労働省 育児・介護休業法のあらまし Ⅳ 子の看護等休暇制度 https://www.mhlw.go.jp/content/11909000/000355367.pdf
厚生労働省 働く女性の心とからだの応援サイト 用語辞典 子の看護等休暇 https://www.bosei-navi.mhlw.go.jp/glossary/returntowork04.html"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#BDBDBD"
SKIN = "#FFD9B0"


def kid(cx, cy, s=1.0, fever=False, t=0.0, hair="#5B3A1E"):
    """Round child face, ~150px wide at s=1."""
    g = (f'<circle cx="{cx}" cy="{cy}" r="72" fill="{SKIN}" stroke="{BLK}" stroke-width="7"/>'
         f'<path d="M{cx-70} {cy-18} Q{cx-60} {cy-86} {cx} {cy-80} Q{cx+60} {cy-86} {cx+70} {cy-18} Q{cx+30} {cy-52} {cx} {cy-44} Q{cx-30} {cy-52} {cx-70} {cy-18} Z" fill="{hair}" stroke="{BLK}" stroke-width="6" stroke-linejoin="round"/>')
    if fever:
        g += (f'<circle cx="{cx-40}" cy="{cy+22}" r="17" fill="{PNK}" opacity="{0.55+0.3*math.sin(t*6):.2f}"/><circle cx="{cx+40}" cy="{cy+22}" r="17" fill="{PNK}" opacity="{0.55+0.3*math.sin(t*6):.2f}"/>'
              f'<path d="M{cx-36} {cy-2} l20 8" stroke="{BLK}" stroke-width="6" stroke-linecap="round"/><path d="M{cx+36} {cy-2} l-20 8" stroke="{BLK}" stroke-width="6" stroke-linecap="round"/>'
              f'<path d="M{cx-18} {cy+44} Q{cx} {cy+32} {cx+18} {cy+44}" fill="none" stroke="{BLK}" stroke-width="6" stroke-linecap="round"/>'
              # thermometer
              f'<g transform="rotate(-28 {cx+30} {cy+50})"><rect x="{cx+22}" y="{cy+40}" width="96" height="20" rx="10" fill="{WHT}" stroke="{BLK}" stroke-width="5"/>'
              f'<rect x="{cx+30}" y="{cy+46}" width="{40+20*abs(math.sin(t*3)):.1f}" height="8" rx="4" fill="{RED}"/></g>')
    else:
        g += (f'<circle cx="{cx-26}" cy="{cy+2}" r="8" fill="{BLK}"/><circle cx="{cx+26}" cy="{cy+2}" r="8" fill="{BLK}"/>'
              f'<path d="M{cx-22} {cy+30} Q{cx} {cy+52} {cx+22} {cy+30}" fill="none" stroke="{BLK}" stroke-width="6" stroke-linecap="round"/>')
    return grp(cx, cy, s, g)


def daybox(x, y, on, s=1.0, c=64):
    g = f'<rect x="{x}" y="{y}" width="{c}" height="{c}" rx="10" fill="{PNK if on else WHT}" stroke="{BLK}" stroke-width="6"/>'
    if on:
        g += f'<path d="M{x+c*0.22} {y+c*0.52} l{c*0.2} {c*0.2} l{c*0.36} {-c*0.42}" fill="none" stroke="{WHT}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    return grp(x + c / 2, y + c / 2, s, g)


def d0(t, T):
    out = head(t, "子どもが熱を出した", 80, "有給とは別に年5日", 100)
    out += kid(270 + 6 * math.sin(t * 14) * (1 if t < 1.2 else 0.3), 760, 1.7, True, t)
    # calendar with 5 days ticking on
    out += card(560, 580, 400, 330, f'<rect x="560" y="580" width="400" height="70" rx="20" fill="{BLK}"/>' + txt(760, 632, "休める日", 44, WHT))
    t1 = 0.45 * T
    for k in range(5):
        x, y = (590 + k * 120, 680) if k < 3 else (650 + (k - 3) * 120, 780)
        out += daybox(x, y, t > t1 + k * 0.25, 1 + 0.25 * max(0, 1 - abs(t - t1 - k * 0.25 - 0.08) / 0.12), c=84)
    out += grp(760, 955, pop(t, t1 + 1.3), pill(760, 955, "年5日", 56, 280, PNK))
    return out


def d1(t, T):
    out = head(t, "子の看護等休暇", 90, "小学3年生の終わりまで", 84)
    x0, x1, y = 150, 930, 830
    p = prog(t, 0.3, 0.55 * T)
    out += f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>'
    out += f'<rect x="{x0}" y="{y-14}" width="{(x1-x0)*p:.1f}" height="28" rx="14" fill="{PNK}" stroke="{BLK}" stroke-width="6"/>'
    for fx, lab in ((0.0, "0歳"), (0.62, "入学"), (1.0, "小3の終わり")):
        x = x0 + (x1 - x0) * fx
        on = p >= fx - 0.01
        out += f'<circle cx="{x}" cy="{y}" r="20" fill="{PNK if on else WHT}" stroke="{BLK}" stroke-width="6"/>'
        out += grp(x, y + 70, pop(t, 0.3 + fx * 0.55 * T - 0.1 if fx else 0.2, 0.3), txt(min(max(x, 190), 850), y + 84, lab, 42, BLK))
    kx = x0 + (x1 - x0) * p
    out += kid(kx, y - 110 - 40 * p - 8 * abs(math.sin(t * 7)) * (1 if p < 0.99 else 0), 0.6 + 0.5 * p)
    out += grp(380, 600, pop(t, 0.3 + 0.55 * T), pill(380, 600, "ここまで対象", 46, 380, PNK))
    return out


def d2(t, T):
    out = head(t, "子ども1人で年5日", 84, "2人以上なら10日", 100)
    rows = [(1, 5, 0.25), (2, 10, 0.42 * T)]
    for r, (nk, nd, t0) in enumerate(rows):
        y = 570 + r * 150
        for k in range(nk):
            out += kid(150 + k * 90, y + 50, 0.55 * pop(t, t0 + k * 0.12), hair="#5B3A1E" if k == 0 else BLK)
        for k in range(nd):
            tk = t0 + 0.3 + k * 0.09
            out += daybox(330 + k * 54, y + 26, True, pop(t, tk, 0.2), c=48)
        lx = 330 + nd * 54 + 8
        out += grp(lx + 50, y + 50, pop(t, t0 + 0.3 + nd * 0.09), txt(lx, y + 66, f"{nd}日", 46, PNK, "start"))
    t2 = 0.75 * T
    # clock
    cx, cy = 250, 930
    a = t * 2.5
    clock = (f'<circle cx="{cx}" cy="{cy}" r="52" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
             f'<line x1="{cx}" y1="{cy}" x2="{cx+34*math.sin(a):.1f}" y2="{cy-34*math.cos(a):.1f}" stroke="{PNK}" stroke-width="7" stroke-linecap="round"/>'
             f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy-24}" stroke="{BLK}" stroke-width="7" stroke-linecap="round"/>')
    out += grp(cx, cy, pop(t, t2), clock)
    out += grp(630, 930, pop(t, t2 + 0.15), pill(630, 930, "1時間単位でもOK", 46, 560))
    return out


def d3(t, T):
    out = head(t, "使える理由は", 80, "看病だけじゃない", 104)
    items = [("病気・けが", 0.08 * T), ("予防接種・健診", 0.3 * T), ("学級閉鎖", 0.48 * T), ("入園式・入学式", 0.68 * T)]
    for k, (lab, t0) in enumerate(items):
        x, y = 100 + (k % 2) * 450, 545 + (k // 2) * 228
        cx, iy = x + 215, y + 78
        if k == 0:  # bandage cross
            ic = f'<rect x="{cx-18}" y="{iy-50}" width="36" height="100" rx="8" fill="{PNK}"/><rect x="{cx-50}" y="{iy-18}" width="100" height="36" rx="8" fill="{PNK}"/>'
        elif k == 1:  # syringe
            ic = (f'<g transform="rotate(-35 {cx} {iy})"><rect x="{cx-50}" y="{iy-16}" width="90" height="32" rx="6" fill="{WHT}" stroke="{BLK}" stroke-width="6"/>'
                  f'<rect x="{cx-44}" y="{iy-10}" width="{40+16*math.sin(t*4):.1f}" height="20" fill="{BLU}"/>'
                  f'<line x1="{cx+40}" y1="{iy}" x2="{cx+84}" y2="{iy}" stroke="{BLK}" stroke-width="6" stroke-linecap="round"/>'
                  f'<line x1="{cx-50}" y1="{iy}" x2="{cx-78}" y2="{iy}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/><line x1="{cx-78}" y1="{iy-18}" x2="{cx-78}" y2="{iy+18}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/></g>')
        elif k == 2:  # closed school
            ic = grp(cx, iy, 0.72, icon("school", cx - 65, iy - 70)) + f'<line x1="{cx-56}" y1="{iy-48}" x2="{cx+56}" y2="{iy+52}" stroke="{PNK}" stroke-width="12" stroke-linecap="round"/><line x1="{cx+56}" y1="{iy-48}" x2="{cx-56}" y2="{iy+52}" stroke="{PNK}" stroke-width="12" stroke-linecap="round"/>'
        else:  # flower
            ic = "".join(f'<circle cx="{cx+30*math.cos(a+t):.1f}" cy="{iy+30*math.sin(a+t):.1f}" r="22" fill="{PNK}" stroke="{BLK}" stroke-width="5"/>' for a in (0, 1.257, 2.513, 3.77, 5.027)) + f'<circle cx="{cx}" cy="{iy}" r="18" fill="{GLD}" stroke="{BLK}" stroke-width="5"/>'
        out += grp(cx, y + 105, pop(t, t0), card(x, y, 430, 210, ic + txt(cx, y + 186, lab, 46)))
    return out


def building(cx, cy, col, s=1.0):
    g = f'<rect x="{cx-100}" y="{cy-130}" width="200" height="260" fill="{col}" stroke="{BLK}" stroke-width="7"/>'
    for r in range(3):
        for c in range(3):
            g += f'<rect x="{cx-76+c*56}" y="{cy-106+r*58}" width="40" height="38" fill="{WHT}" stroke="{BLK}" stroke-width="5"/>'
    g += f'<rect x="{cx-22}" y="{cy+72}" width="44" height="58" fill="{BLK}"/>'
    return grp(cx, cy, s, g)


def d4(t, T):
    out = head(t, "ただし 給料が出るかは", 76, "会社のルールしだい", 96)
    out += building(260, 730, BLU, pop(t, 0.2)) + building(820, 730, GRY, pop(t, 0.4))
    t1 = 0.35 * T
    out += grp(260, 560, pop(t, t1) * (1 + 0.05 * math.sin(t * 9)), coin(260, 560, 40))
    out += grp(260, 930, pop(t, t1 + 0.15), pill(260, 930, "給料あり", 46, 280, PNK))
    t2 = 0.6 * T
    out += grp(820, 930, pop(t, t2), pill(820, 930, "給料なし", 46, 280))
    out += grp(540, 740, pop(t, 0.5), txt(540, 790, "？", 170, PNK), rot=12 * math.sin(t * 3))
    return out


def d5(t, T):
    out = head(t, "会社の就業規則を", 80, "見てみよう", 130)
    # rule book with pages flipping
    bx, by = 400, 700
    fl = abs(math.sin(t * 2.5))
    book = (f'<rect x="{bx-150}" y="{by-110}" width="300" height="220" rx="12" fill="{BLU}" stroke="{BLK}" stroke-width="8"/>'
            f'<rect x="{bx-134}" y="{by-98}" width="134" height="196" fill="{WHT}" stroke="{BLK}" stroke-width="5"/>'
            f'<rect x="{bx}" y="{by-98}" width="{134*fl:.1f}" height="196" fill="{WHT}" stroke="{BLK}" stroke-width="5"/>')
    for k in range(4):
        book += f'<line x1="{bx-118}" y1="{by-66+k*40}" x2="{bx-18}" y2="{by-66+k*40}" stroke="{BLK}" stroke-width="6" stroke-linecap="round"/>'
    out += grp(bx, by, pop(t, 0.2), book)
    out += kid(760, 700 - 14 * abs(math.sin(t * 5)), 1.1 * pop(t, 0.4))
    return out + follow(t, 0.5 * T)


SCENES = [
    dict(narr=["子どもが熱を出した。", "そんなとき、有給休暇とは別に、ねん5日休めます。"], cap="有給とは別に 年5日", note="※給与が出るかは会社の定めによる", draw=d0,
         sfx=[(0.0, "whoosh")] + [(f"f0.45+{k*0.25:.2f}", "tick") for k in range(5)] + [("f0.45+1.3", "ding")]),
    dict(narr=["名前は、子の看護等休暇。", "小学3年生の終わりまでの子が対象です。"], cap="小3の終わりまでが対象", draw=d1,
         sfx=[(0.0, "whoosh"), (0.3, "swish"), ("f0.55+0.3", "ding")]),
    dict(narr=["子どもが1人なら、ねん5日。2人以上なら10日。", "1時間単位でも取れます。"], cap="2人以上なら年10日", note="※1年度あたりの日数", draw=d2,
         sfx=[(0.0, "whoosh"), (0.25, "pop"), ("f0.42", "pop"), ("f0.75", "tick"), ("f0.75+0.15", "ding")]),
    dict(narr=["病気やけがの世話、予防接種、学級閉鎖。", "入園式や入学式でも使えます。"], cap="入学式でも使える", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.08", "pop"), ("f0.3", "pop"), ("f0.48", "pop"), ("f0.68", "ding")]),
    dict(narr=["ただし、休んだ日の給料が出るかは、会社しだい。"], cap="給料の有無は会社しだい", csize=58, draw=d4,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.4, "pop"), ("f0.35", "ding"), ("f0.6", "tick")]),
    dict(narr=["会社の就業規則を、見てみよう。", "フォローして、お金の仕組みを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.4, "pop"), ("f0.5", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v130_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v130_kangokyuka.mp4")
