"""#109 入院中の食事代（入院時食事療養費の標準負担額）
入院中の食事の費用は、健康保険から支給される入院時食事療養費と、入院患者が支払う標準負担額でまかなわれる。
標準負担額（1食につき）令和8年6月1日〜：一般 550円（令和7年4月〜令和8年5月は510円）
  指定難病・小児慢性特定疾病 330円／住民税非課税世帯 270円（過去1年の入院が90日をこえると220円）
  住民税非課税世帯で所得が一定基準に満たない70歳以上 130円
1日の標準負担額は3食に相当する額が限度。標準負担額は高額療養費の対象から除外。
計算：550円×3食＝1,650円／日、×30日＝49,500円
Sources (fetched 2026-12-17):
協会けんぽ 入院時食事療養費・入院時生活療養費・保険外併用療養費・訪問看護療養費
  https://www.kyoukaikenpo.or.jp/benefit/mynumber_insurance_card/002/index.html
厚生労働省 保発0428第1号（令和8年4月28日）食事療養標準負担額の改正（令和8年6月1日適用）
  https://kouseikyoku.mhlw.go.jp/tokaihokuriku/000483765.pdf"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

BRN, TRAY = "#C98B4B", "#E8E2D0"


def tray(cx, cy, s=1.0, rot=0.0, steam_t=None):
    """Hospital meal tray ~300 wide, 170 tall: rice bowl, soup, side dish."""
    g = f'<rect x="{cx-150}" y="{cy-70}" width="300" height="150" rx="22" fill="{TRAY}" stroke="{BLK}" stroke-width="8"/>'
    g += (f'<path d="M{cx-125} {cy+5} Q{cx-125} {cy+58} {cx-72} {cy+58} Q{cx-20} {cy+58} {cx-20} {cy+5} Z" fill="{BLU}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
          f'<path d="M{cx-120} {cy+5} Q{cx-72} {cy-58} {cx-25} {cy+5} Z" fill="{WHT}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>')
    g += (f'<ellipse cx="{cx+72}" cy="{cy+28}" rx="58" ry="30" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
          f'<ellipse cx="{cx+72}" cy="{cy+24}" rx="36" ry="16" fill="{RED}"/>')
    g += (f'<circle cx="{cx+75}" cy="{cy-36}" r="24" fill="{BRN}" stroke="{BLK}" stroke-width="7"/>'
          f'<circle cx="{cx+10}" cy="{cy-40}" r="16" fill="{GRN}" stroke="{BLK}" stroke-width="6"/>')
    if steam_t is not None:
        for k in range(2):
            ph = (steam_t * 0.8 + k * 0.5) % 1
            x = cx - 92 + k * 40
            g += (f'<path d="M{x} {cy-62-40*ph:.1f} q12 -14 0 -28 q-12 -14 0 -28" fill="none" stroke="{BLK}" stroke-width="6" '
                  f'stroke-linecap="round" opacity="{0.7*(1-ph):.2f}"/>')
    return grp(cx, cy, s, g, rot=rot)


def tag(cx, cy, text, size=64, w=300, col=PNK):
    h = size * 1.7
    return (f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="14" fill="{col}" stroke="{BLK}" stroke-width="7"/>'
            + txt(cx, cy + size * 0.36, text, size, WHT))


def cross(cx, cy, r=60, w=22):
    return (f'<line x1="{cx-r}" y1="{cy-r}" x2="{cx+r}" y2="{cy+r}" stroke="{PNK}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<line x1="{cx+r}" y1="{cy-r}" x2="{cx-r}" y2="{cy+r}" stroke="{PNK}" stroke-width="{w}" stroke-linecap="round"/>')


def umbrella(cx, cy, s=1.0):
    """Umbrella ~360 wide: the 'monthly cap' protection."""
    g = (f'<path d="M{cx-180} {cy} Q{cx-180} {cy-170} {cx} {cy-170} Q{cx+180} {cy-170} {cx+180} {cy} '
         f'Q{cx+120} {cy-40} {cx+60} {cy} Q{cx} {cy-40} {cx-60} {cy} Q{cx-120} {cy-40} {cx-180} {cy} Z" '
         f'fill="{BLU}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<path d="M{cx} {cy-20} L{cx} {cy+150} q0 30 -30 30" fill="none" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>')
    return grp(cx, cy, s, g)


def d0(t, T):
    out = head(t, "入院中のごはん", 110, "1食550円は自己負担", 96)
    out += tray(330, 720 - 6 * abs(math.sin(t * 4)), 1.35, steam_t=t)
    t0 = 0.3 * T
    out += grp(770, 660, pop(t, t0) * (1 + 0.04 * math.sin(t * 9)), tag(770, 660, "550円", 84, 360), rot=-6)
    out += grp(770, 800, pop(t, t0 + 0.3), txt(770, 816, "1食あたり", 50, BLK))
    for k in range(3):
        ph = ((t - t0 - 0.5) * 0.9 - k * 0.33) % 1
        if t > t0 + 0.5:
            out += grp(0, 0, 1, coin(250 + k * 80, 880 + 90 * ph, 34), op=1 - ph)
    return out


def d1(t, T):
    out = head(t, "治療費の3割とは", 100, "べつにかかる", 130)
    ta, tb = 0.15 * T, 0.5 * T
    a = card(100, 570, 380, 340, icon("hospital", 225, 600) + txt(290, 810, "治療費", 54, BLK) + txt(290, 880, "3割", 64, BLU))
    out += grp(290, 740, pop(t, ta), a)
    out += grp(540, 740, pop(t, tb - 0.15), txt(540, 775, "＋", 110, PNK))
    b = card(600, 570, 380, 340) + tray(790, 670, 0.85, steam_t=t) + txt(790, 810, "食事代", 54, BLK) + txt(790, 880, "1食550円", 60, PNK)
    out += grp(790, 740, pop(t, tb) * (1 + 0.02 * math.sin(t * 8)), b)
    return out


def d2(t, T):
    out = head(t, "30日 入院すると", 100, "食事代 49,500円", 104)
    ta, tb = 0.1 * T, 0.5 * T
    for k in range(3):
        out += tray(220 + k * 150, 640, 0.42 * pop(t, ta + k * 0.25))
    out += grp(800, 640, pop(t, ta + 0.8), txt(680, 628, "1日3食", 44, BLK, "start") + txt(680, 700, "1,650円", 72, BLK, "start"))
    p = prog(t, tb, 1.3)
    out += f'<rect x="120" y="760" width="840" height="76" rx="14" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    out += hbar(120, 760, 840 * p, PNK, 76)
    for k in range(1, 6):
        out += f'<line x1="{120+140*k}" y1="764" x2="{120+140*k}" y2="832" stroke="{BLK}" stroke-width="3" opacity="0.35"/>'
    day = int(round(30 * p))
    if p > 0:
        out += txt(130, 935, f"{day}日目", 56, BLK, "start")
        out += txt(950, 950, f"{1650 * day:,}円", 104, PNK if p >= 1 else BLK, "end")
    return out


def d3(t, T):
    out = head(t, "医療費の上限にも", 100, "ふくまれない", 130)
    out += umbrella(330, 730, pop(t, 0.15))
    out += grp(330, 830, pop(t, 0.4), icon("hospital", 265, 770))
    out += grp(330, 600, pop(t, 0.5), txt(330, 640, "高額療養費", 46, WHT))
    for k in range(6):  # rain: blocked over the umbrella side, falls on the tray side
        ph = (t * 1.1 + k * 0.37) % 1
        out += f'<line x1="{640+k*60}" y1="{540+300*ph:.0f}" x2="{630+k*60}" y2="{575+300*ph:.0f}" stroke="{BLU}" stroke-width="8" stroke-linecap="round" opacity="{1-ph:.2f}"/>'
    t0 = 0.45 * T
    out += tray(790, 860, 0.8 * pop(t, t0))
    out += grp(790, 700, pop(t, t0 + 0.4) * (1 + 0.04 * math.sin(t * 8)), pill(790, 700, "対象外", 60, 300, PNK))
    return out


def d4(t, T):
    out = head(t, "ただし 住民税が", 96, "かからない世帯は270円", 82)
    rows = [("一般", 550, BLK, 0.12 * T), ("住民税非課税世帯", 270, GRN, 0.5 * T)]
    for k, (lab, v, col, t0) in enumerate(rows):
        y = 560 + k * 210
        out += grp(300, y + 20, pop(t, t0, 0.3), txt(130, y + 40, lab, 50, BLK, "start"))
        w = v * 1.05
        out += hbar(130, y + 62, w * prog(t, t0 + 0.15, 0.7), col, 84)
        out += grp(130 + w + 130, y + 104, pop(t, t0 + 0.7, 0.3), txt(130 + w + 24, y + 128, f"{v}円", 76, col if k else BLK, "start"))
    return out


def d5(t, T):
    out = head(t, "入院の費用は", 100, "食事代も見ておこう", 92)
    out += tray(300, 700 - 14 * abs(math.sin(t * 5)), pop(t, 0.2), rot=3 * math.sin(t * 3), steam_t=t)
    for k in range(3):
        cx = 600 + k * 130
        y = 700 - 22 * abs(math.sin(t * 6 + k * 0.8))
        out += grp(cx, y, pop(t, 0.35 + k * 0.12), coin(cx, y, 52))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["入院中のごはん、1食550円は、自分で払います。"], cap="入院の食事代は自己負担", csize=58, note="※令和8年6月から・一般の場合", draw=d0,
         sfx=[(0.0, "whoosh"), ("f0.3", "pop"), ("f0.3+0.5", "drop")]),
    dict(narr=["治療費の3割負担とは、べつにかかるお金です。"], cap="治療費＋食事代", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.15", "pop"), ("f0.5", "pop")]),
    dict(narr=["1日3食で、1,650円。", "30日入院すると、49,500円です。"], cap="1日1,650円×30日", note="※1食550円×3食で計算", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.1", "pop"), ("f0.1+0.25", "pop"), ("f0.1+0.5", "pop"), ("f0.5", "drop"), ("f0.5+1.3", "ding")]),
    dict(narr=["しかも、医療費の上限を決める高額療養費には、ふくまれません。"], cap="高額療養費の対象外", draw=d3,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.45", "pop"), ("f0.45+0.4", "tick")]),
    dict(narr=["ただし、住民税がかからない世帯は、1食270円などに下がります。"], cap="所得で金額が変わる", note="※入院90日以内の場合", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.12", "tick"), ("f0.5", "tick"), ("f0.5+0.7", "ding")]),
    dict(narr=["入院の費用は、食事代も見ておこう。", "フォローして、お金のしくみを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.35, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v109_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v109_nyuinshokuji.mp4")
