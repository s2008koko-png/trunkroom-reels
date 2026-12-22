"""#125 通院の交通費と医療費控除
医療費控除の対象：医師等による診療等を受けるための通院費で通常必要なもの（電車賃・バス賃など）。
タクシー代：電車やバスなどの公共交通機関が利用できない場合を除き、対象に含まれない。
自家用車で通院する場合のガソリン代・駐車場の料金：対象に含まれない。
医療費控除の額＝（その年1/1〜12/31に支払った医療費の合計−保険金などで補てんされる金額）−10万円
  （総所得金額等が200万円未満の人は総所得金額等の5%）・最高200万円。確定申告書に医療費控除の明細書を添付。
Sources (fetched 2026-12-22):
国税庁 No.1122 医療費控除の対象となる医療費 https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1122.htm
国税庁 質疑応答事例 自家用車で通院する場合のガソリン代等 https://www.nta.go.jp/law/shitsugi/shotoku/05/50.htm
国税庁 No.1120 医療費を支払ったとき（医療費控除） https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1120.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403


def wheels(xs, y, t, r=26):
    g = ""
    for x in xs:
        a = t * 8
        g += (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{BLK}"/><circle cx="{x}" cy="{y}" r="{r*0.4:.0f}" fill="{WHT}"/>'
              f'<line x1="{x}" y1="{y}" x2="{x+r*0.8*math.cos(a):.1f}" y2="{y+r*0.8*math.sin(a):.1f}" stroke="{WHT}" stroke-width="5"/>')
    return g


def train(cx, cy, t, s=1.0, col=GRN):
    g = f'<rect x="{cx-150}" y="{cy-80}" width="300" height="140" rx="26" fill="{col}" stroke="{BLK}" stroke-width="8"/>'
    for k in range(3):
        g += f'<rect x="{cx-122+k*88}" y="{cy-54}" width="68" height="56" rx="8" fill="{WHT}" stroke="{BLK}" stroke-width="5"/>'
    g += f'<rect x="{cx-150}" y="{cy+18}" width="300" height="16" fill="{WHT}" opacity="0.8"/>'
    return grp(cx, cy, s, g + wheels((cx - 90, cx + 90), cy + 66, t, 24))


def bus(cx, cy, t, s=1.0):
    g = f'<rect x="{cx-140}" y="{cy-90}" width="280" height="150" rx="18" fill="{BLU}" stroke="{BLK}" stroke-width="8"/>'
    for k in range(4):
        g += f'<rect x="{cx-122+k*64}" y="{cy-68}" width="50" height="50" rx="6" fill="{WHT}" stroke="{BLK}" stroke-width="5"/>'
    g += f'<rect x="{cx+90}" y="{cy-4}" width="36" height="64" fill="{WHT}" stroke="{BLK}" stroke-width="5"/>'
    return grp(cx, cy, s, g + wheels((cx - 80, cx + 60), cy + 66, t))


def car(cx, cy, t, s=1.0, col=RED, taxi=False):
    g = (f'<path d="M{cx-90} {cy-20} L{cx-60} {cy-84} L{cx+56} {cy-84} L{cx+96} {cy-20} Z" fill="{col}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<path d="M{cx-58} {cy-24} L{cx-40} {cy-66} L{cx-6} {cy-66} L{cx-6} {cy-24} Z" fill="{WHT}" stroke="{BLK}" stroke-width="5"/>'
         f'<path d="M{cx+10} {cy-24} L{cx+10} {cy-66} L{cx+44} {cy-66} L{cx+66} {cy-24} Z" fill="{WHT}" stroke="{BLK}" stroke-width="5"/>'
         f'<rect x="{cx-150}" y="{cy-24}" width="300" height="74" rx="24" fill="{col}" stroke="{BLK}" stroke-width="8"/>')
    if taxi:
        g += f'<rect x="{cx-36}" y="{cy-116}" width="72" height="34" rx="8" fill="{WHT}" stroke="{BLK}" stroke-width="6"/>' + txt(cx, cy - 90, "TAXI", 22)
    return grp(cx, cy, s, g + wheels((cx - 86, cx + 86), cy + 52, t))


def maru(cx, cy, r=46):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{WHT}" stroke="{GRN}" stroke-width="18"/>'


def batsu(cx, cy, r=42):
    return (f'<line x1="{cx-r}" y1="{cy-r}" x2="{cx+r}" y2="{cy+r}" stroke="{PNK}" stroke-width="22" stroke-linecap="round"/>'
            f'<line x1="{cx+r}" y1="{cy-r}" x2="{cx-r}" y2="{cy+r}" stroke="{PNK}" stroke-width="22" stroke-linecap="round"/>')


def road(y=930):
    return f'<line x1="90" y1="{y}" x2="990" y2="{y}" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>'


def hosp(x, y, s=1.0):
    return grp(x + 65, y + 70, s, icon("hospital", x, y))


def d0(t, T):
    out = head(t, "病院までの電車賃も", 76, "医療費控除に入る", 104)
    out += road() + hosp(800, 640, 1.5)
    p = prog(t, 0.3, 0.55 * T)
    out += train(120 + 370 * p, 840 + 3 * math.sin(t * 20) * (1 - p), t * (1 - p))
    out += grp(490, 660, pop(t, 0.3 + 0.55 * T) * (1 + 0.05 * math.sin(t * 9)), maru(490, 660, 56))
    return out


def d1(t, T):
    out = head(t, "対象は", 76, "電車やバス", 130)
    for k, (x, lab, t0) in enumerate(((100, "電車", 0.15 * T), (560, "バス", 0.4 * T))):
        veh = train(x + 210, 700, t, 0.8) if k == 0 else bus(x + 210, 700, t, 0.85)
        out += grp(x + 210, 760, pop(t, t0), card(x, 560, 420, 330, veh + txt(x + 150, 860, lab, 64)))
        out += grp(x + 330, 836, pop(t, t0 + 0.35), maru(x + 330, 836, 34))
    out += grp(540, 950, pop(t, 0.65 * T), pill(540, 950, "治療のために ふつうに必要な分", 42, 760))
    return out


def d2(t, T):
    out = head(t, "自分の車の", 76, "ガソリン代は入らない", 84)
    out += road(800)
    p = prog(t, 0.2, 0.9)
    out += car(-200 + 500 * p, 720 + 3 * math.sin(t * 20) * (1 - p), t * (1 - p))
    items = [("ガソリン代", 0.3 * T), ("駐車場代", 0.6 * T)]
    for k, (lab, t0) in enumerate(items):
        y = 600 + k * 150
        out += grp(740, y, pop(t, t0), pill(740, y, lab, 50, 380, WHT, BLK) + f'<rect x="550" y="{y-47.5}" width="380" height="95" rx="47.5" fill="none" stroke="{BLK}" stroke-width="7"/>')
        out += grp(930, y, pop(t, t0 + 0.4), batsu(930, y, 34))
    out += grp(540, 920, pop(t, 0.6 * T + 0.6), txt(540, 940, "医療費控除の対象外", 60, PNK))
    return out


def d3(t, T):
    out = head(t, "タクシー代は", 76, "原則 入らない", 110)
    out += road(790)
    out += car(300, 710 + 2 * math.sin(t * 20), t, 1.0, GLD, taxi=True)
    out += grp(300, 700, pop(t, 0.2 * T), batsu(300, 700, 70))
    tb = 0.5 * T
    inner = txt(650, 668, "電車・バスが", 46) + txt(650, 728, "使えないとき", 46)
    out += grp(700, 690, pop(t, tb), card(480, 600, 500, 170, inner + maru(900, 690, 36)))
    out += grp(540, 900, pop(t, tb + 0.5) * (1 + 0.03 * math.sin(t * 9)), pill(540, 900, "そのときだけ対象", 50, 520, GRN))
    return out


def d4(t, T):
    out = head(t, "ただし控除は", 76, "年10万円をこえた分", 96)
    x0, y, w = 120, 640, 840
    line = x0 + w * 10 / 14
    # medical-cost bar grows: 診療・薬代 then 通院の交通費 pushes it past the 10万円 line
    p1, p2 = prog(t, 0.3, 0.9), prog(t, 0.4 * T, 0.8)
    w1, w2 = w * 9.4 / 14 * p1, w * 1.8 / 14 * p2
    out += f'<rect x="{x0}" y="{y}" width="{w}" height="120" rx="16" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    out += hbar(x0, y, w1, BLU, h=120) + (hbar(x0 + w1, y, w2, GRN, h=120) if p2 > 0 else "")
    out += f'<line x1="{line:.0f}" y1="{y-40}" x2="{line:.0f}" y2="{y+160}" stroke="{PNK}" stroke-width="10" stroke-dasharray="20 12"/>'
    out += grp(line, 580, pop(t, 0.2), pill(line, 572, "10万円", 44, 220, PNK))
    out += grp(330, 850, pop(t, 0.5), pill(330, 850, "診療・薬代", 42, 300, BLU))
    out += grp(700, 850, pop(t, 0.4 * T), pill(700, 850, "通院の交通費", 42, 340, GRN))
    out += grp(540, 955, pop(t, 0.4 * T + 0.8), txt(540, 975, "こえた分だけ 所得から引く", 52))
    return out


def d5(t, T):
    out = head(t, "通院の日と金額を", 76, "メモしておこう", 110)
    memo = (f'<rect x="150" y="560" width="300" height="280" rx="14" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
            f'<rect x="150" y="560" width="300" height="56" rx="14" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>')
    for k in range(3):
        ww = 220 * prog(t, 0.5 + k * 0.35, 0.3)
        memo += f'<line x1="190" y1="{672+k*58}" x2="{190+ww:.1f}" y2="{672+k*58}" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>' if ww > 0 else ""
    out += grp(300, 700, pop(t, 0.2), memo, rot=-4)
    out += train(760, 700 - 8 * abs(math.sin(t * 5)), t, 0.8 * pop(t, 0.35))
    return out + follow(t, 0.5 * T)


SCENES = [
    dict(narr=["病院までの電車賃。", "じつは、医療費控除に入ります。"], cap="通院の電車・バス代", note="※診療を受けるために通常必要なもの", draw=d0,
         sfx=[(0.0, "whoosh"), (0.3, "swish"), ("f0.55+0.3", "ding")]),
    dict(narr=["対象は、電車やバスなど。", "治療のために、ふつうに必要な分です。"], cap="電車賃・バス代は対象", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.15", "pop"), ("f0.4", "pop"), ("f0.65", "tick")]),
    dict(narr=["でも、自分の車のガソリン代は入りません。", "ちゅうしゃじょう代も、はいりません。"], cap="ガソリン・駐車場は対象外", draw=d2,
         sfx=[(0.0, "whoosh"), (0.2, "swish"), ("f0.3+0.4", "drop"), ("f0.6+0.4", "drop")]),
    dict(narr=["タクシー代も、原則、はいりません。", "電車やバスが使えないときだけ、入ります。"], cap="タクシーは原則 対象外", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.2", "drop"), ("f0.5", "pop"), ("f0.5+0.5", "ding")]),
    dict(narr=["ただし、引けるのは、医療費の合計が、年間10万円をこえた分。", "確定申告で申告します。"], cap="1年分の医療費を合計", note="※所得200万円未満の人は所得の5%が基準", draw=d4,
         sfx=[(0.0, "whoosh"), (0.3, "tick"), ("f0.4", "pop"), ("f0.4+0.8", "ding")]),
    dict(narr=["電車やバスは、領収書が出ないことも。", "日付と金額を、メモしておこう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.5, "tick"), (0.85, "tick"), (1.2, "tick"), ("f0.5", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v125_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v125_tsuinhi.mp4")
