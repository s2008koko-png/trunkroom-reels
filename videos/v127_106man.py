"""#127 「106万円の壁」の撤廃（短時間労働者の社会保険・賃金要件）
2026（令和8）年10月1日、短時間労働者が社会保険（健康保険・厚生年金保険）に加入する要件のうち
  賃金要件（所定内賃金 月額8.8万円以上＝いわゆる「年収106万円の壁」）が撤廃された。
残る要件：週の所定労働時間20時間以上／従業員数51人以上の企業／学生ではない（2か月をこえる雇用の見込み）。
企業規模要件：2027年10月からは従業員36〜50人の事業所にも拡大（その後も段階的に縮小・撤廃）。
加入すると：基礎年金に加えて厚生年金を受け取れる／病気・けが・出産で会社を休んだとき収入が保障される（傷病手当金・出産手当金）。
  社会保険料は基本的に労使折半（事業主と本人が半分ずつ）。
Sources (fetched 2026-12-23 JST):
日本年金機構 2026（令和8）年10月に社会保険の短時間労働者に係る賃金要件が撤廃されました https://www.nenkin.go.jp/oshirase/taisetu/jigyosho/2026/202610/100104.html
厚生労働省 社会保険の加入対象の拡大について https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/0000147284_00021.html
厚生労働省 社会保険適用拡大特設サイト 適用拡大Q&A https://www.mhlw.go.jp/tekiyoukakudai/qa/"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

BRICK = "#C8553D"


def batsu(cx, cy, r=42):
    return (f'<line x1="{cx-r}" y1="{cy-r}" x2="{cx+r}" y2="{cy+r}" stroke="{PNK}" stroke-width="22" stroke-linecap="round"/>'
            f'<line x1="{cx+r}" y1="{cy-r}" x2="{cx-r}" y2="{cy+r}" stroke="{PNK}" stroke-width="22" stroke-linecap="round"/>')


def clock(cx, cy, r, t, speed=2.0):
    a = t * speed - math.pi / 2
    g = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{WHT}" stroke="{BLK}" stroke-width="{max(6, r*0.09):.0f}"/>'
    for k in range(12):
        b = k * math.pi / 6
        g += f'<line x1="{cx+r*0.8*math.cos(b):.1f}" y1="{cy+r*0.8*math.sin(b):.1f}" x2="{cx+r*0.9*math.cos(b):.1f}" y2="{cy+r*0.9*math.sin(b):.1f}" stroke="{BLK}" stroke-width="{max(3, r*0.04):.0f}"/>'
    g += f'<line x1="{cx}" y1="{cy}" x2="{cx+r*0.7*math.cos(a):.1f}" y2="{cy+r*0.7*math.sin(a):.1f}" stroke="{PNK}" stroke-width="{max(6, r*0.08):.0f}" stroke-linecap="round"/>'
    g += f'<line x1="{cx}" y1="{cy}" x2="{cx+r*0.45*math.cos(a/12):.1f}" y2="{cy+r*0.45*math.sin(a/12):.1f}" stroke="{BLK}" stroke-width="{max(7, r*0.1):.0f}" stroke-linecap="round"/>'
    return g + f'<circle cx="{cx}" cy="{cy}" r="{r*0.08:.0f}" fill="{BLK}"/>'


def building(x, y, w, h, col=WHT, lit=True):
    g = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{col}" stroke="{BLK}" stroke-width="8"/>'
    cols = max(2, int(w // 62))
    rows = max(2, int((h - 60) // 62))
    gx = (w - cols * 36) / (cols + 1)
    for r in range(rows):
        for c in range(cols):
            g += f'<rect x="{x+gx+c*(36+gx):.1f}" y="{y+22+r*58}" width="36" height="36" rx="4" fill="{GLD if lit else "#BBB"}" stroke="{BLK}" stroke-width="4"/>'
    return g + f'<rect x="{x+w/2-18}" y="{y+h-46}" width="36" height="46" fill="{BLK}"/>'


def person(cx, cy, col=BLU):
    return (f'<circle cx="{cx}" cy="{cy-34}" r="18" fill="{col}" stroke="{BLK}" stroke-width="5"/>'
            f'<path d="M{cx-24} {cy+26} Q{cx-24} {cy-12} {cx} {cy-12} Q{cx+24} {cy-12} {cx+24} {cy+26} Z" fill="{col}" stroke="{BLK}" stroke-width="5" stroke-linejoin="round"/>')


def d0(t, T):
    out = head(t, "パートの「106万円の壁」", 72, "10月になくなった", 104)
    tb = 0.5 * T
    tt = max(0.0, t - tb)
    out += f'<line x1="150" y1="964" x2="930" y2="964" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>'
    for r in range(5):
        for c in range(5):
            bx = 240 + c * 120 + (60 if r % 2 else 0) - 30
            by = 660 + r * 60
            k = r * 5 + c
            delay = (4 - r) * 0.04 + (c % 3) * 0.03
            u = max(0.0, tt - delay)
            dx = (c - 2) * 45 * u * (1 + 0.2 * (k % 3))
            dy = -160 * u * (0.5 + 0.1 * (k % 4)) + 900 * u * u
            fall = min(dy, 964 - 60 - by + 0.0) if dy > 0 else dy
            rot = (k % 5 - 2) * 70 * u if fall == dy else (k % 5 - 2) * 8
            op = 1 - clamp((u - 0.9) / 0.6)
            b = f'<rect x="{bx}" y="{by}" width="116" height="56" rx="6" fill="{BRICK}" stroke="{BLK}" stroke-width="6"/>'
            out += f'<g opacity="{op:.2f}" transform="translate({dx:.1f},{fall:.1f}) rotate({rot:.1f},{bx+58},{by+28})">{b}</g>' if op > 0 else ""
    lab_op = 1 - clamp(tt / 0.25)
    out += grp(540, 600, 1, pill(540, 596, "年収106万円", 54, 420), op=lab_op)
    out += grp(540, 760, pop(t, tb + 0.9) * (1 + 0.04 * math.sin(t * 9)), txt(540, 790, "なくなった！", 110, PNK))
    return out


def d1(t, T):
    out = head(t, "これまでの条件", 80, "月8.8万円以上", 116)
    x0, y, w, h = 120, 650, 840, 120
    line = x0 + w * 0.62
    out += f'<rect x="{x0}" y="{y}" width="{w}" height="{h}" rx="16" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    p = prog(t, 0.3, 1.1)
    out += hbar(x0, y, w * 0.74 * p, GLD, h=h)
    out += grp(250, 600, pop(t, 0.2), txt(130, 616, "月の給料", 46, BLK, "start"))
    tx = 0.55 * T
    gone = clamp((t - tx) / 0.4)
    op = 1 - 0.75 * gone
    out += (f'<g opacity="{op:.2f}"><line x1="{line:.0f}" y1="{y-50}" x2="{line:.0f}" y2="{y+h+40}" stroke="{PNK}" stroke-width="10" stroke-dasharray="20 12"/>'
            + pill(line, y + h + 80, "月8.8万円", 46, 300, PNK) + "</g>")
    out += grp(line + 170, y - 30, pop(t, 0.3 * T), pill(line + 150, y - 52, "社会保険に加入", 38, 320))
    out += grp(line, y + h + 80, pop(t, tx), batsu(line, y + h + 80, 50))
    out += grp(540, 960, pop(t, tx + 0.5), txt(540, 980, "金額の条件は なくなった", 56, PNK))
    return out


def d2(t, T):
    out = head(t, "いまの条件は", 80, "この3つ", 130)
    t0s = (0.22 * T, 0.42 * T, 0.7 * T)
    labs = (("週20時間", "以上"), ("従業員", "51人以上"), ("学生では", "ない"))
    for k in range(3):
        x = 100 + k * 300
        cx = x + 140
        if k == 0:
            ic = clock(cx, 665, 70, t, 3.0)
        elif k == 1:
            ic = building(cx - 62, 592, 124, 150)
        else:
            ic = person(cx, 690, GRN) + f'<polygon points="{cx-52},{cy_cap(0)} {cx},{cy_cap(-24)} {cx+52},{cy_cap(0)} {cx},{cy_cap(24)}" fill="{BLK}"/>' + batsu(cx + 64, 640, 20)
        inner = ic + txt(cx, 812, labs[k][0], 46) + txt(cx, 868, labs[k][1], 46, PNK)
        out += grp(cx, 740, pop(t, t0s[k]), card(x, 570, 280, 330, inner))
        out += grp(x + 30, 590, pop(t, t0s[k] + 0.2), f'<circle cx="{x+30}" cy="590" r="34" fill="{PNK}" stroke="{BLK}" stroke-width="6"/>' + txt(x + 30, 608, str(k + 1), 46, WHT))
    out += grp(540, 955, pop(t, 0.85 * T), pill(540, 955, "ぜんぶ当てはまると加入", 44, 620))
    return out


def cy_cap(d):
    return 632 + d


def d3(t, T):
    out = head(t, "2027年10月からは", 80, "36人以上の会社も", 104)
    out += f'<line x1="110" y1="900" x2="970" y2="900" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>'
    out += grp(270, 740, pop(t, 0.2), building(160, 580, 220, 320))
    out += grp(270, 955, pop(t, 0.4), pill(270, 955, "51人以上", 44, 300))
    t2 = 0.45 * T
    lit = t > t2 + 0.5
    out += grp(760, 790, pop(t, t2), building(670, 690, 180, 210, lit=lit))
    out += grp(760, 955, pop(t, t2 + 0.5), pill(760, 955, "36人以上", 44, 300, PNK))
    # arrow sliding from the big building to the medium one
    pa = prog(t, t2 - 0.3, 0.8)
    if pa > 0:
        ax = 410 + 130 * pa + 8 * math.sin(t * 8)
        out += f'<polygon points="{ax:.0f},770 {ax+70:.0f},770 {ax+70:.0f},740 {ax+130:.0f},795 {ax+70:.0f},850 {ax+70:.0f},820 {ax:.0f},820" fill="{PNK}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
    out += grp(760, 630, pop(t, t2 + 0.6), txt(760, 650, "ひろがる", 54, PNK))
    for k in range(3):
        out += grp(690 + k * 70, 640, 0, "")
    return out


def d4(t, T):
    out = head(t, "入ると 保険料は引かれる", 72, "でも 保障がふえる", 100)
    ta, tb = 0.12 * T, 0.5 * T
    tilt = -12 * prog(t, ta, 0.6) + 12 * prog(t, tb + 0.3, 0.8)
    cx, cy, L = 540, 640, 300
    a = math.radians(tilt)
    lx, ly = cx - L * math.cos(a), cy - L * math.sin(a)
    rx, ry = cx + L * math.cos(a), cy + L * math.sin(a)
    out += (f'<polygon points="{cx-50},960 {cx+50},960 {cx+14},{cy} {cx-14},{cy}" fill="{BLK}"/>'
            f'<line x1="{lx:.1f}" y1="{ly:.1f}" x2="{rx:.1f}" y2="{ry:.1f}" stroke="{BLK}" stroke-width="16" stroke-linecap="round"/>'
            f'<circle cx="{cx}" cy="{cy}" r="20" fill="{GLD}" stroke="{BLK}" stroke-width="7"/>')
    for (px, py) in ((lx, ly), (rx, ry)):
        out += (f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{px-110:.1f}" y2="{py+170:.1f}" stroke="{BLK}" stroke-width="6"/>'
                f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{px+110:.1f}" y2="{py+170:.1f}" stroke="{BLK}" stroke-width="6"/>'
                f'<rect x="{px-130:.1f}" y="{py+166:.1f}" width="260" height="22" rx="11" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>')
    out += monster(lx, ly + 105, GRN, t, 0.42 * pop(t, ta), chomp=False)
    out += grp(lx, ly + 230, pop(t, ta + 0.3), pill(lx, ly + 232, "保険料", 42, 220, GRN))
    out += grp(rx, ly + 0, 0, "")
    out += grp(rx, ry + 110, pop(t, tb), pill(rx, ry + 108, "年金がふえる", 36, 270, BLU))
    out += grp(rx, ry + 232, pop(t, tb + 0.45), pill(rx, ry + 232, "休んだときの手当", 34, 310, PNK))
    return out


def d5(t, T):
    out = head(t, "これからは 金額より", 76, "働く時間", 130)
    out += grp(300, 700, pop(t, 0.2), clock(300, 700, 125, t, 4.0))
    out += grp(700, 700, pop(t, 0.45) * (1 + 0.03 * math.sin(t * 9)), txt(700, 690, "週20時間", 92) + txt(700, 790, "がポイント", 64, PNK))
    return out + follow(t, 0.5 * T)


SCENES = [
    dict(narr=["パートの、106万円の壁。", "10月に、なくなりました。"], cap="106万円の壁がなくなった", csize=58,
         note="※2026年10月 社会保険の賃金要件を撤廃", draw=d0,
         sfx=[(0.0, "whoosh"), ("f0.5", "chomp"), ("f0.5+0.3", "drop"), ("f0.5+0.9", "ding")]),
    dict(narr=["これまでは、月8万8千円以上が条件でした。", "それが、なくなりました。"],
         cap="月8.8万円の条件がなくなった", csize=54, draw=d1,
         sfx=[(0.0, "whoosh"), (0.3, "tick"), ("f0.3", "pop"), ("f0.55", "drop"), ("f0.55+0.5", "ding")]),
    dict(narr=["条件は3つ。", "週20時間以上、従業員51人以上、学生ではないこと。"], cap="いまの加入条件は3つ",
         note="※2か月をこえて働く見込みも必要", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.22", "pop"), ("f0.42", "pop"), ("f0.7", "pop"), ("f0.85", "tick")]),
    dict(narr=["2027年10月からは、36人以上の会社にも広がります。"], cap="対象の会社がひろがる", draw=d3,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.45", "pop"), ("f0.45+0.5", "ding")]),
    dict(narr=["入ると、保険料が引かれます。", "でも、年金がふえ、休んだときの手当も。"], cap="負担と保障はセット",
         note="※保険料は基本 会社と半分ずつ負担", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.12", "drop"), ("f0.5", "pop"), ("f0.5+0.45", "pop"), ("f0.5+1.1", "ding")]),
    dict(narr=["ポイントは、働く時間。", "フォローして、お金の仕組みを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.45, "pop"), ("f0.5", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v127_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v127_106man.mp4")
