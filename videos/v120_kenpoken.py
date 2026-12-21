"""#120 協会けんぽの健康保険料率は都道府県でちがう
令和8年度の都道府県単位保険料率（令和8年3月分〈4月納付分〉から）：最高 佐賀 10.55%／最低 新潟 9.21%／東京 9.85%。
平均保険料率は令和7年度 10.0% → 令和8年度 9.9%。
料率は都道府県支部ごとに、加入者1人あたりの医療費にもとづいて毎年算出。年齢構成・所得水準の差は都道府県間で調整。
保険料＝標準報酬月額×保険料率、事業主と被保険者が半分ずつ負担。
目安：標準報酬月額30万円 → 佐賀 31,650円（本人 15,825円）／新潟 27,630円（本人 13,815円）→ 本人分の差 月2,010円。
  （介護保険料率1.62%・子ども子育て支援金率0.23%は全国一律なので差には関係しない）
Sources (fetched 2026-12-21):
協会けんぽ 令和8年度都道府県単位保険料率 https://www.kyoukaikenpo.or.jp/about/business/insurance_rate/rate_prefectures/r08/index.html
協会けんぽ 令和8年度保険料率のお知らせ https://www.kyoukaikenpo.or.jp/lp/2026hokenryou/
協会けんぽ 費用の負担 https://www.kyoukaikenpo.or.jp/about/business/overview/001/index.html"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

NOTE = "※協会けんぽ 令和8年度・月給30万円の本人分"
SKIN = "#FFD9B0"


def stack(cx, base, n, t, t0, col=GLD, step=0.12):
    """A pile of n coin slabs appearing one by one from the bottom."""
    g = ""
    for k in range(n):
        s = pop(t, t0 + k * step, 0.25)
        y = base - 16 - k * 32
        g += grp(cx, y, s, f'<rect x="{cx-110}" y="{y-16}" width="220" height="32" rx="14" fill="{col}" stroke="{BLK}" stroke-width="6"/>'
                           f'<line x1="{cx-70}" y1="{y}" x2="{cx+70}" y2="{y}" stroke="{BLK}" stroke-width="3" opacity="0.35"/>')
    return g


def person(cx, cy, col, s=1.0):
    g = (f'<path d="M{cx-52} {cy+70} L{cx-52} {cy+16} Q{cx-52} {cy-22} {cx} {cy-24} Q{cx+52} {cy-22} {cx+52} {cy+16} L{cx+52} {cy+70} Z" fill="{col}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
         f'<circle cx="{cx}" cy="{cy-58}" r="36" fill="{SKIN}" stroke="{BLK}" stroke-width="7"/>')
    return grp(cx, cy, s, g)


def bldg(cx, cy, col, s=1.0):
    g = f'<rect x="{cx-62}" y="{cy-90}" width="124" height="160" rx="8" fill="{col}" stroke="{BLK}" stroke-width="7"/>'
    for r in range(3):
        for c in range(2):
            g += f'<rect x="{cx-40+c*48}" y="{cy-72+r*44}" width="32" height="28" fill="{WHT}" stroke="{BLK}" stroke-width="4"/>'
    return grp(cx, cy, s, g)


def d0(t, T):
    out = head(t, "同じ月給30万円でも", 80, "保険料は月2,010円の差", 80)
    for cx, name, yen, n, t0 in ((300, "新潟", "13,815円", 7, 0.3), (780, "佐賀", "15,825円", 8, 0.3)):
        out += stack(cx, 985, n, t, t0)
        top = 985 - n * 32
        out += grp(cx, 575, pop(t, 0.2), pill(cx, 575, name, 46, 200))
        out += grp(cx, top - 40, pop(t, t0 + n * 0.12 + 0.1), txt(cx, top - 22, yen, 58))
    tp = 0.55 * T
    wob = 1 + 0.05 * math.sin(t * 9)
    out += grp(540, 800, pop(t, tp) * wob, pill(540, 800, "差 2,010円", 40, 244, PNK))
    return out


def d1(t, T):
    out = head(t, "いちばん高い県と低い県", 76, "10.55%と9.21%", 110)
    rows = [("佐賀（いちばん高い）", 10.55, PNK, "10.55%", 0.08 * T), ("東京", 9.85, GLD, "9.85%", 0.4 * T), ("新潟（いちばん低い）", 9.21, BLU, "9.21%", 0.62 * T)]
    for k, (lab, v, col, val, t0) in enumerate(rows):
        y = 545 + k * 148
        w = v * 60
        out += grp(250, y + 20, pop(t, t0, 0.3), txt(130, y + 38, lab, 44, BLK, "start"))
        out += hbar(130, y + 56, w * prog(t, t0 + 0.15, 0.7), col)
        out += grp(130 + w + 100, y + 88, pop(t, t0 + 0.75, 0.3), txt(130 + w + 20, y + 106, val, 52, BLK, "start"))
    return out


def d2(t, T):
    out = head(t, "理由は", 76, "県ごとの医療費", 120)
    for k, (y, n, col, word, t0) in enumerate(((545, 5, PNK, "料率 高い", 0.12 * T), (780, 2, BLU, "料率 低い", 0.55 * T))):
        inner = icon("hospital", 130, y + 30)
        for j in range(n):
            s = pop(t, t0 + 0.25 + j * 0.12, 0.25)
            inner += grp(318 + j * 62, y + 100, s, coin(318 + j * 62, y + 100, 34))
        ax = 318 + 5 * 62 + 4
        p = prog(t, t0 + 0.9, 0.4)
        if p > 0:
            inner += f'<line x1="{ax}" y1="{y+100}" x2="{ax+60*p:.1f}" y2="{y+100}" stroke="{BLK}" stroke-width="12" stroke-linecap="round"/>'
            inner += grp(ax + 70, y + 100, p, f'<polygon points="{ax+60},{y+72} {ax+104},{y+100} {ax+60},{y+128}" fill="{BLK}"/>')
        inner += grp(855, y + 100, pop(t, t0 + 1.2), pill(855, y + 100, word, 40, 220, col))
        out += grp(540, y + 100, pop(t, t0), card(100, y, 880, 200, inner))
    return out


def d3(t, T):
    out = head(t, "ただし", 76, "半分は会社が払う", 110)
    p = prog(t, 0.3 * T, 0.6)
    gap = 26 * p
    out += grp(540, 650, pop(t, 0.2),
               f'<rect x="{140-gap:.1f}" y="590" width="400" height="120" rx="18" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>'
               f'<rect x="{540+gap:.1f}" y="590" width="400" height="120" rx="18" fill="{BLU}" stroke="{BLK}" stroke-width="8"/>'
               + txt(340 - gap, 672, "あなた", 60, WHT) + txt(740 + gap, 672, "会社", 60, WHT))
    out += person(340, 810 - 8 * abs(math.sin(t * 5)), PNK, 0.8 * pop(t, 0.3 * T))
    out += bldg(740, 800, BLU, 0.8 * pop(t, 0.3 * T + 0.2))
    out += grp(540, 800, pop(t, 0.3 * T + 0.4), txt(540, 825, "半分ずつ", 56))
    out += grp(540, 945, pop(t, 0.6 * T), pill(540, 945, "年齢・所得の差は県どうしで調整", 42, 780))
    return out


def d4(t, T):
    out = head(t, "料率は毎年見直し", 80, "3月分から変わる", 110)
    tf = 0.5 * T
    p = prog(t, tf, 0.5)
    # calendar
    cal = (f'<rect x="130" y="580" width="330" height="380" rx="22" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
           f'<path d="M130 670 L130 602 Q130 580 152 580 L438 580 Q460 580 460 602 L460 670 Z" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>'
           f'<rect x="200" y="548" width="22" height="64" rx="10" fill="{BLK}"/><rect x="368" y="548" width="22" height="64" rx="10" fill="{BLK}"/>'
           + txt(295, 652, "毎年", 50, WHT) + txt(295, 870, "3月", 150))
    out += grp(295, 770, pop(t, 0.2), cal, rot=4 * math.sin(t * 3))
    # rate card: old value slides out, new value drops in
    out += grp(730, 600, pop(t, 0.35), pill(730, 600, "平均の料率", 42, 300))
    out += grp(730, 760, pop(t, 0.45) * (1 - p), txt(730, 800, "10.0%", 120), op=1 - p)
    out += grp(730, 760, pop(t, tf, 0.4), txt(730, 800, "9.9%", 140, PNK))
    out += grp(730, 915, pop(t, 0.45), txt(730, 930, "令和7年度" if p < 0.5 else "令和8年度", 48))
    return out


def d5(t, T):
    out = head(t, "給与明細の", 80, "「健康保険」を見よう", 88)
    rows = ""
    for k, lab in enumerate(("基本給", "健康保険", "厚生年金")):
        y = 600 + k * 78
        hl = k == 1
        pulse = 0.5 + 0.5 * math.sin(t * 8)
        if hl:
            rows += f'<rect x="232" y="{y-10}" width="616" height="72" rx="12" fill="{YEL}" stroke="{PNK}" stroke-width="{6+4*pulse:.1f}"/>'
        rows += txt(262, y + 42, lab, 44, BLK, "start")
        rows += f'<rect x="600" y="{y+14}" width="220" height="26" rx="8" fill="{PNK if hl else "#C9CDD2"}"/>'
    sheet = card(210, 540, 660, 300, txt(540, 584, "給与明細", 36) + rows)
    out += grp(540, 690, pop(t, 0.2), sheet)
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["同じ月給30万円でも、健康保険料は県でちがう。", "差は月に2010円。"], cap="健康保険料は県でちがう", note=NOTE, draw=d0,
         sfx=[(0.0, "whoosh"), (0.3, "tick"), (0.7, "tick"), (1.1, "tick"), ("f0.55", "ding")]),
    dict(narr=["協会けんぽの料率は、都道府県ごと。", "佐賀は10.55パーセント、新潟は9.21パーセント。"], cap="令和8年度の協会けんぽ", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.08", "tick"), ("f0.4", "tick"), ("f0.62", "tick")]),
    dict(narr=["理由は医療費。", "医療費が多い県ほど、料率が高くなります。"], cap="医療費が多いと高くなる", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.12", "pop"), ("f0.12+1.2", "drop"), ("f0.55", "pop"), ("f0.55+1.2", "tick")]),
    dict(narr=["ただし、半分は会社が払います。", "年れいや所得の差は、調整されます。"], cap="年齢や所得の差は調整", draw=d3,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.3", "swish"), ("f0.6", "ding")]),
    dict(narr=["料率は毎年、3月分から変わります。"], cap="3月分（4月納付分）から", note="※平均保険料率：令和7年度10.0%→8年度9.9%", draw=d4,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.5", "ding")]),
    dict(narr=["給与明細の健康保険、見てみよう。", "フォローして、お金を学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v120_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v120_kenpoken.mp4")
