"""#096 パートでも入る雇用保険 — 雇用保険の加入条件：①1週間の所定労働時間が20時間以上 ②31日以上の雇用見込み。
パート・アルバイトなど雇用形態にかかわらず、事業主や労働者の加入希望の有無にかかわらず、要件に該当すれば加入。
昼間学生などは原則として被保険者にならない。令和8年度の雇用保険料率（一般の事業）：労働者負担 5/1,000（前年度5.5/1,000）。
給付：基本手当（失業）・育児休業等給付・教育訓練給付など。（参考：令和10年10月1日から週10時間以上に拡大予定。動画では述べていない）
Sources (fetched 2026-12-13):
厚労省 雇用保険制度 Q&A〜事業主の皆様へ
  https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/0000140565.html
厚労省 令和8年度の雇用保険料率
  https://www.mhlw.go.jp/content/001692566.pdf
山梨労働局 雇用保険のしおり（R8.4）〈被保険者にならない者：昼間学生／給付の種類〉
  https://jsite.mhlw.go.jp/yamanashi-roudoukyoku/content/contents/000324916.pdf
厚労省 令和6年雇用保険法改正の概要〈週10時間・令和10年10月1日〉
  https://www.mhlw.go.jp/content/11600000/001255172.pdf"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

SKY = "#BFE3FF"


def clock(cx, cy, r, ang, frac=0.0):
    """Clock face; pink wedge shows `frac` of a turn; hand at `ang` degrees."""
    g = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{WHT}" stroke="{BLK}" stroke-width="10"/>'
    if frac > 0.002:
        a = min(frac, 0.999) * 2 * math.pi
        ex, ey = cx + (r - 14) * math.sin(a), cy - (r - 14) * math.cos(a)
        g += f'<path d="M{cx} {cy} L{cx} {cy-r+14} A{r-14} {r-14} 0 {1 if frac > 0.5 else 0} 1 {ex:.1f} {ey:.1f} Z" fill="{PNK}" opacity="0.85"/>'
    for k in range(12):
        a = k * math.pi / 6
        g += (f'<line x1="{cx+(r-34)*math.sin(a):.1f}" y1="{cy-(r-34)*math.cos(a):.1f}" x2="{cx+(r-14)*math.sin(a):.1f}" y2="{cy-(r-14)*math.cos(a):.1f}" '
              f'stroke="{BLK}" stroke-width="{9 if k % 3 == 0 else 5}" stroke-linecap="round"/>')
    a = math.radians(ang)
    g += f'<line x1="{cx}" y1="{cy}" x2="{cx+(r-50)*math.sin(a):.1f}" y2="{cy-(r-50)*math.cos(a):.1f}" stroke="{BLK}" stroke-width="12" stroke-linecap="round"/>'
    return g + f'<circle cx="{cx}" cy="{cy}" r="14" fill="{BLK}"/>'


def check(cx, cy, r=56, col=GRN):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" stroke="{BLK}" stroke-width="7"/>'
            f'<path d="M{cx-r*0.45:.1f} {cy+r*0.02:.1f} L{cx-r*0.1:.1f} {cy+r*0.36:.1f} L{cx+r*0.48:.1f} {cy-r*0.32:.1f}" fill="none" stroke="{WHT}" stroke-width="{r*0.22:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')


def lock(cx, cy, s=1.0):
    g = (f'<path d="M{cx-34} {cy-10} L{cx-34} {cy-44} A34 34 0 0 1 {cx+34} {cy-44} L{cx+34} {cy-10}" fill="none" stroke="{BLK}" stroke-width="16" stroke-linecap="round"/>'
         f'<rect x="{cx-62}" y="{cy-14}" width="124" height="100" rx="16" fill="{GLD}" stroke="{BLK}" stroke-width="8"/>'
         f'<circle cx="{cx}" cy="{cy+28}" r="13" fill="{BLK}"/><rect x="{cx-5}" y="{cy+30}" width="10" height="30" fill="{BLK}"/>')
    return grp(cx, cy, s, g)


def umbrella(cx, cy, w=780, h=150, col=BLU):
    """Open umbrella canopy (top at cy-h) with a short handle."""
    x0, x1 = cx - w / 2, cx + w / 2
    g = f'<path d="M{x0} {cy} Q{x0} {cy-h*1.9} {cx} {cy-h} Q{x1} {cy-h*1.9} {x1} {cy} '
    n = 4
    for k in range(n):
        xa, xb = x1 - k * w / n, x1 - (k + 1) * w / n
        g += f'Q{(xa+xb)/2} {cy-36} {xb} {cy} '
    g += f'Z" fill="{col}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
    return g + f'<line x1="{cx}" y1="{cy-h-4}" x2="{cx}" y2="{cy-h-34}" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>'


def d0(t, T):
    out = head(t, "パートでも週20時間で", 84, "雇用保険に入る", 120)
    te = 0.42 * T
    p = clamp((t - 0.3) / (te - 0.3))
    pe = 1 - (1 - p) ** 2
    out += grp(270, 770, pop(t, 0.15), clock(270, 770, 165, 360 * 2 * pe, pe * 20 / 24))
    val = int(round(20 * pe))
    out += grp(720, 600, pop(t, 0.25), pill(720, 600, "1週間に", 50, 300))
    sh = 8 * math.sin(t * 40) * (1 - clamp((t - te) / 0.5)) if t > te else 0
    out += grp(720, 790, pop(t, 0.3), txt(720 + sh, 845, f"{val}時間", 136, PNK if p >= 1 else BLK))
    out += grp(720, 940, pop(t, te + 0.2) * (1 + 0.03 * math.sin(t * 8)), pill(720, 940, "これ以上で加入", 50, 440, PNK))
    return out


def d1(t, T):
    out = head(t, "入る条件は", 88, "この2つ", 130)
    for k, (lab, t0) in enumerate((("週20時間以上はたらく", 0.2 * T), ("31日以上はたらく見込み", 0.55 * T))):
        y = 560 + k * 225
        c = card(100, y, 880, 190, txt(250, y + 118, lab, 60 if k == 0 else 56, BLK, "start"))
        out += grp(540, y + 95, pop(t, t0), c)
        out += grp(175, y + 95, pop(t, t0 + 0.35, 0.3), check(175, y + 95))
    return out


def d2(t, T):
    out = head(t, "入る・入らないは", 88, "自分で選べない", 120)
    ts = 0.4 * T
    p = prog(t, ts, 0.5)
    col = GRN if p > 0.5 else "#BBBBBB"
    track = f'<rect x="250" y="620" width="580" height="200" rx="100" fill="{col}" stroke="{BLK}" stroke-width="10"/>'
    kx = 350 + 380 * p
    track += f'<circle cx="{kx:.1f}" cy="720" r="84" fill="{WHT}" stroke="{BLK}" stroke-width="10"/>'
    if p > 0.6:
        track += txt(440, 752, "加入", 90, WHT)
    out += grp(540, 720, pop(t, 0.15), track)
    out += lock(870, 630, pop(t, ts + 0.6) * (1 + 0.04 * math.sin(t * 8)))
    out += grp(540, 925, pop(t, ts + 0.3), pill(540, 925, "条件に合えば加入", 56, 620))
    return out


def d3(t, T):
    out = head(t, "保険料は給料の", 88, "0.5%", 150)
    out += grp(180, 585, pop(t, 0.15, 0.3), txt(120, 600, "給料 月20万円", 50, BLK, "start"))
    out += hbar(120, 625, 840 * prog(t, 0.25, 0.7), GLD, 90)
    tm = 0.5 * T
    if t > tm:
        out += f'<rect x="952" y="628" width="8" height="84" fill="{GRN}"/>'
        out += f'<line x1="956" y1="716" x2="800" y2="{716+40*prog(t, tm, 0.3):.1f}" stroke="{BLK}" stroke-width="6" stroke-dasharray="10 8"/>'
    mag = (f'<line x1="620" y1="930" x2="560" y2="985" stroke="{BLK}" stroke-width="22" stroke-linecap="round"/>'
           f'<circle cx="730" cy="850" r="145" fill="{WHT}" stroke="{BLK}" stroke-width="12"/>' + txt(730, 838, "雇用保険料", 44, GRN) + txt(730, 908, "1,000円", 60, PNK))
    out += grp(730, 850, pop(t, tm + 0.15), mag)
    out += monster(300, 850 - 8 * abs(math.sin(t * 5)), GRN, t, 0.55 * pop(t, 0.3), chomp=t > tm)
    return out


def d4(t, T):
    out = head(t, "引かれるだけじゃない", 84, "こまったとき支える", 96)
    out += grp(540, 640, pop(t, 0.15, 0.45), umbrella(540, 690, 840, 100))
    for k, (lab, sub) in enumerate((("失業", "したとき"), ("育休", "のとき"), ("学び直し", "のとき"))):
        t0 = 0.08 * T + k * 0.2 * T + 0.3
        x = 110 + k * 295
        c = card(x, 735, 270, 240, txt(x + 135, 840, lab, 76 if k < 2 else 60, PNK) + txt(x + 135, 920, sub, 46))
        out += grp(x + 135, 845, pop(t, t0), c)
    return out


def d5(t, T):
    out = head(t, "パートでもバイトでも", 84, "雇用保険は味方", 120)
    by = 14 * abs(math.sin(t * 5))
    out += grp(540, 700, pop(t, 0.2, 0.45), umbrella(540, 760 - by, 560, 110, PNK))
    out += grp(540, 790, pop(t, 0.35), f'<line x1="540" y1="{655-by:.1f}" x2="540" y2="{835-by:.1f}" stroke="{BLK}" stroke-width="12" stroke-linecap="round"/>')
    for k, x in enumerate((330, 750)):
        out += grp(x, 800, pop(t, 0.4 + k * 0.15), coin(x, 800 - 10 * abs(math.sin(t * 6 + k)), 40))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["パートやアルバイトでも、週20時間以上はたらくと、雇用保険に入ります。"], cap="週20時間以上で加入", note="※昼間の学生などは原則 対象外", draw=d0,
         sfx=[(0.0, "whoosh"), (0.3, "swish"), ("f0.42", "ding"), ("f0.42+0.2", "pop")]),
    dict(narr=["条件は2つ。", "週20時間以上で、31日以上はたらく見込みがあること。"], cap="加入の条件は2つ", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.2", "pop"), ("f0.2+0.35", "tick"), ("f0.55", "pop"), ("f0.55+0.35", "tick")]),
    dict(narr=["本人や会社の希望に関係なく、条件に合えば入ります。"], cap="希望に関係なく加入", draw=d2,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.4", "swish"), ("f0.4+0.6", "ding")]),
    dict(narr=["保険料は、給料の0.5パーセント。", "月20万円なら、1000円です。"], cap="月20万円なら1,000円", note="※令和8年度・一般の事業の本人負担", draw=d3,
         sfx=[(0.0, "whoosh"), (0.25, "tick"), ("f0.5+0.15", "pop"), ("f0.5+0.5", "chomp")]),
    dict(narr=["失業したとき、育休のとき、学び直すとき。", "雇用保険から、お金が出ます。"], cap="雇用保険から給付がある", draw=d4,
         sfx=[(0.0, "whoosh"), (0.15, "swish"), ("f0.08+0.3", "pop"), ("f0.28+0.3", "pop"), ("f0.48+0.3", "pop")]),
    dict(narr=["パートでも、雇用保険は味方です。", "フォローして、お金の仕組みを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.4, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v096_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v096_koyohoken.mp4")
