"""#082 休業手当 — 会社の都合（使用者の責に帰すべき事由）で休みになった日は 平均賃金の60%以上の休業手当（労働基準法26条）・60%をこえる額を就業規則などで決めるのは会社の自由・平均賃金＝直前3か月の賃金総額÷その期間の総日数（労基法12条／日給・時給などは最低保障あり）・注文が少ない／資材が届かない／機械の故障は対象・パート／アルバイト／派遣／有期契約も対象・地震などの天災（不可抗力）は対象外。
Sources (fetched 2026-12-08):
厚生労働省 確かめよう労働条件 Q&A「会社都合で休みをとらされましたが、給料なしは労基法上ありですか？」
  https://www.check-roudou.mhlw.go.jp/qa/roudousya/chingin/q6.html
厚生労働省 群馬労働局 休業手当とは（平均賃金の6割以上・パート／アルバイト／派遣／有期契約も対象・平均賃金の計算と最低保障）
  https://jsite.mhlw.go.jp/gunma-roudoukyoku/content/contents/000801416.pdf"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#BBBBBB"


def shop(t, t0):
    """Original small workplace 380x330 whose shutter comes down from t0."""
    p = prog(t, t0, 0.9)
    g = f'<rect x="110" y="600" width="380" height="290" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    g += f'<rect x="150" y="670" width="300" height="220" fill="#3A3A3A" stroke="{BLK}" stroke-width="7"/>'
    h = 220 * p
    if h > 2:
        g += f'<rect x="150" y="670" width="300" height="{h:.1f}" fill="{GRY}" stroke="{BLK}" stroke-width="7"/>'
        for k in range(1, 8):
            yy = 670 + k * 28
            if yy < 670 + h - 4:
                g += f'<line x1="154" y1="{yy}" x2="446" y2="{yy}" stroke="{BLK}" stroke-width="4" opacity="0.5"/>'
    for k in range(5):
        g += f'<rect x="{96+k*82}" y="560" width="82" height="70" fill="{PNK if k % 2 == 0 else WHT}" stroke="{BLK}" stroke-width="7"/>'
    return g


def envelope(x, y, lab):
    """Original pay envelope 240x150."""
    return (f'<rect x="{x}" y="{y}" width="240" height="150" rx="12" fill="#F4E3C1" stroke="{BLK}" stroke-width="8"/>'
            f'<path d="M{x} {y+6} L{x+120} {y+70} L{x+240} {y+6}" fill="none" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
            + coin(x + 120, y + 92, 34) + txt(x + 120, y + 205, lab, 42))


def gear(cx, cy, rot):
    g = ""
    for k in range(8):
        g += f'<rect x="{cx-13}" y="{cy-62}" width="26" height="30" rx="5" fill="{GRY}" stroke="{BLK}" stroke-width="6" transform="rotate({k*45+rot:.1f} {cx} {cy})"/>'
    return g + f'<circle cx="{cx}" cy="{cy}" r="42" fill="{GRY}" stroke="{BLK}" stroke-width="7"/><circle cx="{cx}" cy="{cy}" r="15" fill="{WHT}" stroke="{BLK}" stroke-width="6"/>'


def d0(t, T):
    out = head(t, "会社の都合で休みの日", 80, "6割以上の手当が出る", 92)
    out += grp(300, 745, pop(t, 0.15), shop(t, 0.2 * T))
    out += grp(300, 780, pop(t, 0.2 * T + 0.8), pill(300, 780, "休み", 50, 200, PNK), rot=-6)
    out += grp(745, 615, pop(t, 0.3), pill(745, 615, "会社の都合なら", 40, 400))
    out += grp(745, 740, pop(t, 0.5 * T) * (1 + 0.04 * math.sin(t * 7)), txt(745, 780, "6割以上", 110, PNK))
    for k in range(10):
        x = 547 + k * 44
        on = k < 6 or t < 0.5 * T + 0.5 + (k - 6) * 0.12
        out += grp(x, 905, pop(t, 0.5 + k * 0.05, 0.25), coin(x, 905, 19, GLD if on else GRY))
    return out


def d1(t, T):
    out = head(t, "休業手当は", 84, "平均賃金の60%以上", 92)
    out += grp(300, 575, pop(t, 0.15, 0.3), txt(130, 592, "ふだんの平均賃金", 44, BLK, "start"))
    out += hbar(130, 612, 800 * prog(t, 0.2, 0.6), BLK, 84)
    out += grp(860, 655, pop(t, 0.7, 0.3), txt(905, 672, "100%", 50, WHT, "end"))
    t0 = 0.35 * T
    out += grp(220, 755, pop(t, t0, 0.3), txt(130, 772, "休業手当", 44, BLK, "start"))
    if t > t0:
        out += f'<rect x="130" y="792" width="800" height="84" rx="8" fill="none" stroke="{BLK}" stroke-width="5" stroke-dasharray="16 12"/>'
    out += hbar(130, 792, 480 * prog(t, t0 + 0.15, 0.7), PNK, 84)
    out += grp(770, 835, pop(t, t0 + 0.8, 0.3), txt(770, 857, "60%以上", 62, PNK))
    out += grp(540, 950, pop(t, 0.75 * T), pill(540, 950, "上乗せは会社の自由", 40, 500))
    return out


def d2(t, T):
    out = head(t, "平均賃金とは", 84, "直前3か月の平均", 110)
    for k, lab in enumerate(("3か月前", "2か月前", "先月")):
        x = 120 + k * 300
        out += grp(x + 120, 640, pop(t, 0.15 + k * 0.3), envelope(x, 545, lab))
    out += grp(540, 838, pop(t, 0.5 * T), pill(540, 838, "÷ その期間の日数", 42, 520))
    out += grp(540, 945, pop(t, 0.75 * T) * (1 + 0.03 * math.sin(t * 7)), txt(540, 966, "＝1日あたりの金額", 64, PNK))
    return out


def d3(t, T):
    out = head(t, "こんな休みが対象", 84, "会社側の事情", 120)
    labs = (("注文が少ない", 40), ("材料が届かない", 36), ("機械の故障", 40))
    for k, (lab, size) in enumerate(labs):
        x, t0 = 95 + k * 310, 0.1 * T + k * 0.3 * T * 0.8
        c = card(x, 560, 270, 290)
        cx = x + 135
        if k == 0:
            c += (f'<path d="M{x+50} 590 V760 H{x+225}" fill="none" stroke="{BLK}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
                  f'<path d="M{x+70} 620 L{x+115} 665 L{x+150} 650 L{x+205} 730" fill="none" stroke="{PNK}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
                  f'<polygon points="{x+215},{745} {x+178},{728} {x+212},{702}" fill="{PNK}"/>')
        elif k == 1:
            c += (f'<rect x="{cx-70}" y="615" width="140" height="130" rx="10" fill="none" stroke="{BLK}" stroke-width="8" stroke-dasharray="18 14"/>'
                  + txt(cx, 715, "？", 90, PNK))
        else:
            sh = 6 * math.sin(t * 40) if t0 + 0.6 < t < t0 + 1.2 else 0
            c += gear(cx + sh, 680, min(t - t0, 0.6) * 200 if t > t0 else 0)
            c += f'<polygon points="{cx+62},{598} {cx+40},{648} {cx+60},{648} {cx+44},{700} {cx+90},{634} {cx+68},{634} {cx+84},{598}" fill="{YEL}" stroke="{BLK}" stroke-width="6" stroke-linejoin="round"/>'
        c += txt(cx, 822, lab, size)
        out += grp(cx, 705, pop(t, t0), c)
    out += grp(540, 935, pop(t, 0.72 * T), pill(540, 935, "パート・アルバイトも対象", 44, 640, PNK))
    return out


def d4(t, T):
    out = head(t, "ただし", 84, "天災は対象外", 120)
    sh = 9 * math.sin(t * 38) * clamp(1.6 - t * 0.5, 0.25, 1)
    out += grp(540, 775, pop(t, 0.15) * 1.9, f'<g transform="translate({sh:.1f},0)">' + icon("house", 475, 690) + '</g>')
    z = "M100 893 "
    for k in range(1, 12):
        z += f'L{100+k*80} {893 + (22 if k % 2 else -22) + (6 * math.sin(t * 30 + k) if t > 0.3 else 0):.1f} '
    out += f'<path d="{z}" fill="none" stroke="{BLK}" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"/>'
    for k, x in enumerate((190, 890)):
        b = f'<polygon points="{x+22},{580} {x-20},{680} {x+6},{680} {x-18},{770} {x+44},{650} {x+14},{650} {x+40},{580}" fill="{WHT}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
        out += grp(x, 675, pop(t, 0.3 + k * 0.25) * (1 + 0.08 * math.sin(t * 12 + k)), b)
    out += grp(540, 965, pop(t, 0.55 * T), pill(540, 966, "休業手当の対象外", 38, 430, PNK))
    return out


def d5(t, T):
    out = head(t, "会社都合の休みは", 84, "6割以上と覚えよう", 100)
    rays = ""
    for k in range(12):
        a = math.radians(k * 30 + t * 40)
        rays += f'<line x1="{540+165*math.cos(a):.1f}" y1="{690+165*math.sin(a):.1f}" x2="{540+200*math.cos(a):.1f}" y2="{690+200*math.sin(a):.1f}" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>'
    out += grp(540, 690, clamp(pop(t, 0.3), 0, 1), rays)
    b = f'<circle cx="540" cy="690" r="145" fill="{PNK}" stroke="{BLK}" stroke-width="9"/>' + txt(540, 690, "6割", 110, WHT) + txt(540, 770, "以上", 60, WHT)
    out += grp(540, 690, pop(t, 0.2) * (1 + 0.04 * math.sin(t * 7)), b)
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["会社の都合で、休みになった日。", "じつは、お金が出る決まりがあります。"], cap="休業手当というルール", draw=d0,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.2", "drop"), ("f0.5", "ding")]),
    dict(narr=["これが、休業手当。", "会社は、平均賃金の6割以上を、払う決まりです。"], cap="労働基準法26条の決まり", note="※6割をこえる額を決めるのは会社の自由", draw=d1,
         sfx=[(0.0, "whoosh"), (0.2, "tick"), ("f0.35", "tick"), ("f0.35+0.8", "ding"), ("f0.75", "pop")]),
    dict(narr=["平均賃金は、直前3か月の給料を、日数で割った、1日あたりの金額。"], cap="3か月の給料÷日数", note="※日給・時給の人は最低保障あり", draw=d2,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.45, "pop"), (0.75, "pop"), ("f0.5", "tick"), ("f0.75", "ding")]),
    dict(narr=["注文が少ない、材料が届かない、機械の故障。", "パートやアルバイトも、対象です。"], cap="パート・アルバイトも", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.1", "pop"), ("f0.34", "pop"), ("f0.58", "pop"), ("f0.72", "ding")]),
    dict(narr=["ただし、地震などの天災による休みは、対象外です。"], cap="不可抗力の休みは対象外", draw=d4,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.3, "chomp"), ("f0.55", "drop")]),
    dict(narr=["会社都合の休みは、6割以上。", "フォローして、学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v082_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v082_kyugyoteate.mp4")
