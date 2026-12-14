"""#099 国民年金の第3号被保険者 — 厚生年金に加入する配偶者（第2号被保険者）に扶養されている、日本国内に住む
20歳以上60歳未満の配偶者で、原則として年収130万円未満（かつ配偶者の年収の2分の1未満）の人。
保険料は第2号被保険者全体で負担するため、自分で納める必要はない。第3号被保険者の期間は老齢基礎年金の
「保険料納付済期間」に含まれる。年収130万円未満でも厚生年金保険の加入要件に当てはまる人は第3号に該当しない。
届出は配偶者が勤務する事業所を通じて行う。
Sources (fetched 2026-12-14):
日本年金機構 国民年金第3号被保険者の保険料について
  https://www.nenkin.go.jp/service/kokunen/hokenryo/sango.html
日本年金機構 年金用語集 第3号被保険者
  https://www.nenkin.go.jp/service/yougo/tagyo/dai3hihokensha.html
日本年金機構 国民年金に加入するための手続き
  https://www.nenkin.go.jp/service/kokunen/kanyu/20140710-04.html
日本年金機構 老齢基礎年金の受給要件・支給開始時期・年金額
  https://www.nenkin.go.jp/service/jukyu/seido/roureinenkin/jukyu-yoken/20150401-02.html
厚生労働省 年金制度の仕組みと考え方 第2 公的年金制度の体系
  https://www.mhlw.go.jp/stf/nenkin_shikumi_002.html"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

SKIN, PUR = "#FFD9B0", "#8E6BFF"


def person(cx, cy, col=PUR, s=1.0):
    """Simple person ~200 wide, ~310 tall; cy = centre of the head."""
    g = (f'<path d="M{cx-100} {cy+230} L{cx-100} {cy+150} Q{cx-100} {cy+70} {cx} {cy+66} Q{cx+100} {cy+70} {cx+100} {cy+150} L{cx+100} {cy+230} Z" fill="{col}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<circle cx="{cx}" cy="{cy}" r="74" fill="{SKIN}" stroke="{BLK}" stroke-width="8"/>'
         f'<path d="M{cx-74} {cy-8} Q{cx-70} {cy-86} {cx} {cy-82} Q{cx+70} {cy-86} {cx+74} {cy-8} Q{cx+30} {cy-46} {cx-74} {cy-8} Z" fill="{BLK}"/>'
         f'<circle cx="{cx-26}" cy="{cy+8}" r="8" fill="{BLK}"/><circle cx="{cx+26}" cy="{cy+8}" r="8" fill="{BLK}"/>'
         f'<path d="M{cx-24} {cy+34} Q{cx} {cy+56} {cx+24} {cy+34}" fill="none" stroke="{BLK}" stroke-width="7" stroke-linecap="round"/>')
    return grp(cx, cy + 80, s, g)


def mini(cx, cy, col):
    """Small worker: head + body, ~70 wide."""
    return (f'<rect x="{cx-34}" y="{cy+22}" width="68" height="70" rx="22" fill="{col}" stroke="{BLK}" stroke-width="6"/>'
            f'<circle cx="{cx}" cy="{cy}" r="28" fill="{SKIN}" stroke="{BLK}" stroke-width="6"/>')


def stamp(cx, cy, text, size=76, w=440):
    h = size * 1.7
    return (f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="16" fill="{WHT}" stroke="{PNK}" stroke-width="12"/>'
            + txt(cx, cy + size * 0.36, text, size, PNK))


def office(x, y, lab, col=BLU):
    g = f'<rect x="{x}" y="{y+56}" width="240" height="170" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    g += f'<rect x="{x-14}" y="{y}" width="268" height="60" rx="10" fill="{col}" stroke="{BLK}" stroke-width="8"/>'
    for k in range(3):
        g += f'<rect x="{x+28+k*68}" y="{y+86}" width="44" height="50" fill="{col}" opacity="0.55"/>'
    g += f'<rect x="{x+96}" y="{y+160}" width="48" height="66" fill="{BLK}"/>'
    return g + txt(x + 120, y + 44, lab, 40, WHT)


def paper(x, y, title, w=280, h=330):
    g = card(x, y, w, h) + txt(x + w / 2, y + 72, title, 40, BLK)
    for k in range(4):
        g += f'<line x1="{x+36}" y1="{y+124+k*48}" x2="{x+w-36-(60 if k == 3 else 0)}" y2="{y+124+k*48}" stroke="{BLK}" stroke-width="8" opacity="0.35" stroke-linecap="round"/>'
    return g


def d0(t, T):
    out = head(t, "会社員の妻・夫の年金", 84, "自分で払う保険料0円", 90)
    out += person(230, 640 - 8 * abs(math.sin(t * 5)), PUR, pop(t, 0.15))
    out += grp(230, 955, pop(t, 0.3), pill(230, 955, "妻・夫", 46, 230))
    # pension book card with a coin that tries to leave and comes back
    out += grp(680, 660, pop(t, 0.25), card(470, 560, 420, 200, txt(680, 640, "国民年金", 64, BLK) + txt(680, 720, "保険料", 52, BLK)))
    ts = 0.5 * T
    q = prog(t, ts, 0.4)
    cy = 660 + 30 * math.sin(t * 7) * (1 - q)
    out += grp(940, cy, pop(t, 0.4) * (1 - 0.999 * q), coin(940, cy, 44))
    out += grp(680, 890, pop(t, ts) * (1 + 0.03 * math.sin(t * 8)), stamp(680, 890, "自分で 0円", 80, 500), rot=-5)
    return out


def d1(t, T):
    out = head(t, "対象になるのは", 92, "20歳から59歳の配偶者", 84)
    out += person(290, 700, BLU, 0.75 * pop(t, 0.15))
    out += person(790, 700 - 6 * abs(math.sin(t * 5)), PUR, 0.75 * pop(t, 0.3))
    out += grp(290, 950, pop(t, 0.2), pill(290, 950, "会社員など", 44, 290, BLU))
    out += grp(790, 950, pop(t, 0.35), pill(790, 950, "配偶者", 44, 230))
    tu = 0.3 * T
    p = prog(t, tu, 0.7)
    x1 = 250 + 580 * p
    if p > 0.02:
        can = (f'<path d="M250 650 Q{(250+x1)/2:.1f} {650-170*p:.1f} {x1:.1f} 650 Z" fill="{PNK}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>')
        out += can
    out += grp(540, 620, pop(t, tu + 0.6, 0.3), txt(540, 636, "扶養", 50, WHT))
    out += grp(540, 800, pop(t, 0.62 * T) * (1 + 0.03 * math.sin(t * 8)), pill(540, 800, "20〜59歳", 52, 320, PNK))
    return out


def d2(t, T):
    out = head(t, "条件は年収が", 92, "原則130万円未満", 104)
    x0, w, y, h = 130, 820, 690, 100
    lim = x0 + 640
    out += f'<rect x="{x0}" y="{y}" width="{w}" height="{h}" rx="18" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    p = prog(t, 0.25 * T, 1.3)
    ww = 560 * p + 8 * math.sin(t * 6) * (p >= 1)
    if ww > 12:
        out += f'<rect x="{x0+4}" y="{y+4}" width="{ww:.1f}" height="{h-8}" rx="14" fill="{GLD}"/>'
    out += grp(x0 + ww, y + 50, pop(t, 0.25 * T, 0.25), coin(x0 + max(ww, 0), y + 50, 40))
    out += grp(lim, y - 30, pop(t, 0.15), f'<line x1="{lim}" y1="{y-26}" x2="{lim}" y2="{y+h+26}" stroke="{PNK}" stroke-width="12" stroke-linecap="round" stroke-dasharray="20 16"/>'
               + pill(lim, y - 72, "130万円", 46, 250, PNK))
    out += grp(250, 630, pop(t, 0.2, 0.3), txt(130, 650, "年収", 50, BLK, "start"))
    out += grp(540, 900, pop(t, 0.25 * T + 1.3) * (1 + 0.03 * math.sin(t * 8)), stamp(540, 900, "未満なら対象", 72, 540), rot=-3)
    return out


def d3(t, T):
    out = head(t, "保険料は", 92, "加入者みんなで負担", 96)
    cols = [BLU, GRN, RED, PUR, BLU]
    # pot
    pot = (f'<path d="M660 660 L900 660 L880 880 Q780 910 680 880 Z" fill="{WHT}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
           f'<rect x="640" y="630" width="280" height="44" rx="14" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>' + txt(780, 800, "年金", 64, BLK))
    out += grp(780, 760, pop(t, 0.2), pot)
    for k, col in enumerate(cols):
        cx = 140 + k * 96
        out += grp(cx, 760, pop(t, 0.15 + k * 0.1, 0.3), mini(cx, 740 - 6 * abs(math.sin(t * 5 + k)), col))
        ph = ((t - 0.5 - k * 0.22) % 1.4) / 1.0
        if t > 0.5 + k * 0.22 and ph < 1:
            x = cx + (780 - cx) * ph
            y = 700 - 150 * math.sin(math.pi * ph) + 0 * ph
            out += coin(x, y - 40 * (1 - ph), 26)
    out += grp(350, 925, pop(t, 0.55 * T) * (1 + 0.03 * math.sin(t * 8)), pill(350, 925, "納めた期間に数える", 44, 500, PNK))
    return out


def d4(t, T):
    out = head(t, "ただし自分が", 92, "厚生年金に入ると対象外", 80)
    out += grp(810, 730, pop(t, 0.2), office(690, 620, "勤め先"))
    tm = 0.35 * T
    p = prog(t, tm, 1.2)
    x = 220 + 300 * p
    out += person(x, 700 - 8 * abs(math.sin(t * 6)), PUR, 0.7 * pop(t, 0.15))
    lab, col = ("第3号", PNK) if p < 0.7 else ("第2号", BLU)
    sw = 1 + 0.25 * math.sin(math.pi * clamp((p - 0.7) / 0.2)) if p >= 0.7 else 1
    out += grp(x, 580, pop(t, 0.3) * sw, pill(x, 580, lab, 50, 220, col))
    out += grp(540, 945, pop(t, tm + 1.0) * (1 + 0.03 * math.sin(t * 8)), stamp(540, 945, "第3号ではなくなる", 56, 580), rot=-3)
    return out


def d5(t, T):
    out = head(t, "届け出は", 92, "配偶者の勤め先を通じて", 80)
    out += grp(770, 690, pop(t, 0.2), grp(770, 690, 0.9, office(650, 580, "勤め先")))
    p = prog(t, 0.3, 1.2)
    x = 170 + 250 * p
    out += grp(x + 140, 700, pop(t, 0.15) * (0.74 - 0.14 * p), paper(x, 535, "届け出"), rot=-8 + 8 * p)
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["会社員に扶養される妻や夫は、年金の保険料を、自分では納めません。"], cap="国民年金の第3号被保険者", csize=58, draw=d0,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.4, "pop"), ("f0.5", "ding")]),
    dict(narr=["対象は、厚生年金に入っている人に扶養される、はたちから59歳の配偶者。"], cap="20歳以上60歳未満", note="※日本国内に住んでいることが原則", draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.3, "pop"), ("f0.3", "swish"), ("f0.62", "ding")]),
    dict(narr=["条件は、年収が原則130万円未満であること。"], cap="年収130万円未満が原則", note="※かつ配偶者の年収の2分の1未満", draw=d2,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.25", "swish"), ("f0.25+1.3", "ding")]),
    dict(narr=["保険料は、厚生年金の加入者みんなで負担。", "この期間も、納めた期間に数えます。"], cap="納付済期間に数える", draw=d3,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.5, "tick"), (0.72, "tick"), (0.94, "tick"), (1.16, "tick"), ("f0.55", "ding")]),
    dict(narr=["ただし、自分が勤め先で厚生年金に入ると、対象外です。"], cap="自分が加入すると対象外", draw=d4,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.35", "swish"), ("f0.35+1.0", "drop")]),
    dict(narr=["届け出は、配偶者の勤め先を通じて。", "フォローして、お金の仕組みを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.3, "swish"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v099_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v099_daisangou.mp4")
