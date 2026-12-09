"""#085 紹介状なしで大病院 — 紹介状なしで対象の大病院を受診すると「特別の料金」：初診 医科7,000円以上（歯科5,000円以上）・再診 医科3,000円以上（他の医療機関への紹介の申出を受けたのに受診を続けた場合）・ふだんの診察代とは別・対象は特定機能病院／一般病床200床以上の地域医療支援病院／一般病床200床以上の紹介受診重点医療機関・救急の患者などは対象外・一部の病院への外来患者の集中（待ち時間・勤務医の負担）をへらすための制度・令和8年度診療報酬改定では変更なし。
Sources (fetched 2026-12-09):
厚生労働省 紹介状を持たずに特定の病院を受診する場合等の「特別の料金」の見直しについて（令和4年10月1日〜）
  https://www.mhlw.go.jp/content/12400000/000963828.pdf
厚生労働省 令和8年度診療報酬改定 7.外来医療の機能分化・強化等（紹介状なし受診時の定額負担：今改定では変更なし）
  https://www.mhlw.go.jp/content/12400000/001681336.pdf"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#BBBBBB"


def bldg(x, base, w, h, col=WHT, cross=True):
    """Original hospital building: bottom-left (x, base), size w x h, window grid + cross sign."""
    g = f'<rect x="{x}" y="{base-h}" width="{w}" height="{h}" rx="10" fill="{col}" stroke="{BLK}" stroke-width="8"/>'
    cols, rows = max(2, int(w // 70)), max(1, int((h - 110) // 62))
    gx = (w - cols * 40) / (cols + 1)
    for r in range(rows):
        for c in range(cols):
            g += f'<rect x="{x+gx+c*(40+gx):.1f}" y="{base-h+78+r*62}" width="40" height="38" rx="5" fill="{BLU}" stroke="{BLK}" stroke-width="5"/>'
    if cross:
        cx, cy = x + w / 2, base - h + 40
        g += f'<rect x="{cx-10}" y="{cy-26}" width="20" height="52" fill="{PNK}"/><rect x="{cx-26}" y="{cy-10}" width="52" height="20" fill="{PNK}"/>'
    g += f'<rect x="{x+w/2-24}" y="{base-58}" width="48" height="58" fill="{BLK}"/>'
    return g


def letter(cx, cy, s=1.0):
    """Original referral letter (paper with lines) 120x150."""
    x, y = cx - 60, cy - 75
    g = f'<rect x="{x}" y="{y}" width="120" height="150" rx="8" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
    for k in range(4):
        g += f'<line x1="{x+20}" y1="{y+34+k*28}" x2="{x+100-(20 if k == 3 else 0)}" y2="{y+34+k*28}" stroke="{BLK}" stroke-width="6" stroke-linecap="round"/>'
    return grp(cx, cy, s, g)


def person(cx, cy, col=BLK):
    return f'<circle cx="{cx:.1f}" cy="{cy-58:.1f}" r="26" fill="{col}"/><rect x="{cx-30:.1f}" y="{cy-28:.1f}" width="60" height="78" rx="22" fill="{col}"/>'


def ambulance(x, y, t):
    """Original ambulance 300x150 at (x, y) top-left."""
    lamp = PNK if int(t / 0.2) % 2 == 0 else RED
    return (f'<rect x="{x+130:.1f}" y="{y-22}" width="40" height="24" rx="8" fill="{lamp}" stroke="{BLK}" stroke-width="6"/>'
            f'<rect x="{x:.1f}" y="{y}" width="300" height="130" rx="18" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
            f'<rect x="{x+210:.1f}" y="{y+18}" width="70" height="50" rx="8" fill="{BLU}" stroke="{BLK}" stroke-width="6"/>'
            f'<rect x="{x+88:.1f}" y="{y+28}" width="22" height="70" fill="{PNK}"/><rect x="{x+64:.1f}" y="{y+52}" width="70" height="22" fill="{PNK}"/>'
            f'<circle cx="{x+70:.1f}" cy="{y+134}" r="30" fill="{BLK}"/><circle cx="{x+70:.1f}" cy="{y+134}" r="11" fill="{GRY}"/>'
            f'<circle cx="{x+232:.1f}" cy="{y+134}" r="30" fill="{BLK}"/><circle cx="{x+232:.1f}" cy="{y+134}" r="11" fill="{GRY}"/>')


def d0(t, T):
    out = head(t, "紹介状なしで大病院", 88, "プラス7,000円以上", 90)
    out += grp(290, 780, pop(t, 0.15), bldg(120, 990, 340, 420))
    p = prog(t, 0.35 * T, 1.0)
    val = int(round(7000 * p / 100.0)) * 100
    out += grp(735, 620, pop(t, 0.3), pill(735, 620, "診察代とは別に", 42, 400))
    out += grp(735, 780, pop(t, 0.35 * T, 0.3), txt(735, 800, f"+{val:,}円", 104, PNK if p >= 1 else BLK))
    out += grp(735, 910, pop(t, 0.35 * T + 1.0) * (1 + 0.05 * math.sin(t * 8)), pill(735, 910, "以上", 60, 220, PNK))
    return out


def d1(t, T):
    out = head(t, "名前は", 88, "特別の料金", 124)
    rc = f'<rect x="150" y="545" width="560" height="440" rx="16" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    rc += txt(430, 615, "病院の会計", 46) + f'<line x1="180" y1="640" x2="680" y2="640" stroke="{BLK}" stroke-width="5" stroke-dasharray="14 10"/>'
    out += grp(430, 765, pop(t, 0.15), rc)
    out += grp(430, 710, pop(t, 0.2 * T, 0.3), txt(185, 725, "診察代", 50, BLK, "start") + txt(675, 725, "3割など", 46, BLK, "end"))
    row = (f'<rect x="170" y="765" width="520" height="190" rx="14" fill="#FFD0DE" stroke="{PNK}" stroke-width="7"/>'
           + txt(430, 835, "特別の料金", 56, PNK) + txt(430, 925, "7,000円以上", 72, BLK))
    out += grp(430, 860, pop(t, 0.5 * T), row)
    out += grp(850, 700, pop(t, 0.5 * T + 0.3) * (1 + 0.05 * math.sin(t * 8)), txt(850, 750, "＋", 170, PNK))
    out += grp(850, 880, pop(t, 0.5 * T + 0.5), pill(850, 880, "別ばらい", 44, 250))
    return out


def d2(t, T):
    out = head(t, "対象は", 88, "決められた大病院", 108)
    out += f'<line x1="100" y1="994" x2="980" y2="994" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    out += grp(190, 900, pop(t, 0.15), bldg(120, 990, 150, 180, cross=False) + txt(195, 780, "診療所", 40))
    out += grp(420, 850, pop(t, 0.3), bldg(320, 990, 210, 270) + txt(425, 690, "中くらい", 40))
    big = bldg(590, 990, 370, 340, YEL if t > 0.5 * T else WHT)
    out += grp(775, 800, pop(t, 0.45) * (1 + (0.03 * math.sin(t * 8) if t > 0.5 * T else 0)), big)
    out += grp(775, 585, pop(t, 0.5 * T), pill(775, 585, "ここが対象", 48, 330, PNK))
    return out


def d3(t, T):
    out = head(t, "通いつづけると", 88, "再診でも3,000円以上", 84)
    out += f'<line x1="100" y1="994" x2="980" y2="994" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    out += grp(250, 850, pop(t, 0.15), bldg(110, 990, 260, 300))
    out += grp(850, 900, pop(t, 0.25), bldg(800, 990, 150, 190, cross=False) + txt(875, 775, "近くの病院", 38))
    a = prog(t, 0.15 * T, 0.5)
    if a > 0:
        out += f'<line x1="400" y1="640" x2="{400+380*a:.1f}" y2="640" stroke="{BLK}" stroke-width="12" stroke-linecap="round" stroke-dasharray="30 18"/>'
        out += grp(590, 575, pop(t, 0.15 * T + 0.3, 0.3), pill(590, 575, "紹介します", 40, 280))
    b = prog(t, 0.5 * T, 0.7)
    px = 700 - 250 * b
    out += grp(px, 930, pop(t, 0.3), person(px, 930 - 14 * abs(math.sin(t * 9)) * (1 if 0 < b < 1 else 0), PNK))
    out += grp(585, 760, pop(t, 0.5 * T + 0.7) * (1 + 0.05 * math.sin(t * 8)), txt(585, 780, "+3,000円〜", 56, PNK))
    return out


def d4(t, T):
    out = head(t, "ただし", 88, "救急などは対象外", 108)
    out += f'<line x1="100" y1="994" x2="980" y2="994" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    out += grp(790, 820, pop(t, 0.15), bldg(640, 990, 320, 360))
    p = prog(t, 0.1 * T, 1.0)
    x = -220 + 520 * p
    out += ambulance(x, 826 + 4 * math.sin(t * 30) * (1 - p), t)
    out += grp(360, 640, pop(t, 0.1 * T + 1.0), pill(360, 640, "特別の料金なし", 46, 420, GRN))
    out += grp(360, 745, pop(t, 0.55 * T), txt(360, 760, "混雑をへらすルール", 44))
    return out


def d5(t, T):
    out = head(t, "大病院の前に", 88, "紹介状があるか", 116)
    out += grp(200, 700, pop(t, 0.2), bldg(125, 800, 150, 180, cross=False))
    out += grp(860, 680, pop(t, 0.3), bldg(760, 800, 200, 240))
    p = (t * 0.6) % 1.0
    lx = 330 + 370 * p
    out += f'<line x1="300" y1="740" x2="740" y2="740" stroke="{BLK}" stroke-width="10" stroke-linecap="round" stroke-dasharray="26 18"/>'
    out += grp(lx, 680, pop(t, 0.4), letter(lx, 680, 0.8))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["紹介状なしで大きな病院に行くと、7,000円以上、よぶんにかかります。"], cap="初診は7,000円以上", note="※医科の初診の場合", draw=d0,
         sfx=[(0.0, "whoosh"), ("f0.35", "drop"), ("f0.35+1.0", "ding")]),
    dict(narr=["名前は、特別の料金。", "ふだんの診察代とは、別に払います。"], cap="診察代とは別の料金", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.2", "tick"), ("f0.5", "pop"), ("f0.5+0.3", "ding")]),
    dict(narr=["対象は、大学病院など、決められた大きな病院です。"], cap="どの病院でもではない", note="※特定機能病院・200床以上の地域医療支援病院等", draw=d2,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.3, "pop"), (0.45, "pop"), ("f0.5", "ding")]),
    dict(narr=["ほかの病院を紹介されたあとも通いつづけると、再診でも3,000円以上。"], cap="再診は3,000円以上", note="※医科の場合", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.15", "swish"), ("f0.5+0.7", "ding")]),
    dict(narr=["ただし、救急の患者などは対象外。", "大きな病院の混雑を、へらすためのルールです。"], cap="救急などは対象外", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.1", "swish"), ("f0.1+1.0", "ding"), ("f0.55", "pop")]),
    dict(narr=["大きな病院に行く前に、紹介状があるか、たしかめよう。", "フォローして、お金の仕組みを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.3, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v085_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v085_shokaijo.mp4")
