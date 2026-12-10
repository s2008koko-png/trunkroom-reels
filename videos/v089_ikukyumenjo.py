"""#089 産休・育休中の社会保険料免除 — 産前産後休業期間（産前42日〈多胎98日〉〜産後56日）と、満3歳未満の子を養育するための育児休業等期間は、
健康保険・厚生年金保険の保険料が被保険者・事業主の両方とも免除（事業主が年金事務所へ申出）。免除期間は年金額の計算で「保険料を納めた期間」として扱われる。
毎月の保険料：育休を開始した月〜終了日の翌日が属する月の前月まで免除。開始月と終了日の翌日の月が同じでも、その月に14日以上の育休なら免除（令和4年10月1日以降開始）。
賞与の保険料：賞与月の末日を含む連続1か月をこえる育休のときに限り免除（令和4年10月1日以降開始）。
Sources (fetched 2026-12-10):
日本年金機構 厚生年金保険料等の免除（産前産後休業・育児休業等期間）（更新日 2026年10月5日）
  https://www.nenkin.go.jp/service/kounen/hokenryo/menjo/20140122-01.html
日本年金機構 従業員が育児休業等を取得・延長したときの手続き（更新日 2026年10月5日）
  https://www.nenkin.go.jp/service/kounen/hokenryo/menjo/ikuji-menjo/20140327-05.html
日本年金機構 育児休業中の厚生年金保険の保険料はどうなるのですか。
  https://www.nenkin.go.jp/section/faq/kounen/hokenryo/20140912.html"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403


def baby(cx, cy, s=1.0):
    """Original baby face ~180px."""
    g = (f'<circle cx="{cx}" cy="{cy}" r="88" fill="#FFD9B0" stroke="{BLK}" stroke-width="8"/>'
         f'<path d="M{cx-8} {cy-88} Q{cx+34} {cy-128} {cx+14} {cy-70}" fill="none" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
         f'<circle cx="{cx-30}" cy="{cy-8}" r="9" fill="{BLK}"/><circle cx="{cx+30}" cy="{cy-8}" r="9" fill="{BLK}"/>'
         f'<circle cx="{cx-52}" cy="{cy+22}" r="14" fill="{PNK}" opacity="0.6"/><circle cx="{cx+52}" cy="{cy+22}" r="14" fill="{PNK}" opacity="0.6"/>'
         f'<path d="M{cx-18} {cy+30} Q{cx} {cy+50} {cx+18} {cy+30}" fill="none" stroke="{BLK}" stroke-width="7" stroke-linecap="round"/>')
    return grp(cx, cy, s, g)


def person(cx, cy):
    return (f'<circle cx="{cx}" cy="{cy-46}" r="36" fill="{BLK}"/>'
            f'<path d="M{cx-62} {cy+70} Q{cx-62} {cy-2} {cx} {cy-2} Q{cx+62} {cy-2} {cx+62} {cy+70} Z" fill="{BLK}"/>')


def office(cx, cy):
    g = f'<rect x="{cx-58}" y="{cy-80}" width="116" height="150" fill="{BLU}" stroke="{BLK}" stroke-width="7"/>'
    for r in range(3):
        for c in range(2):
            g += f'<rect x="{cx-38+c*46}" y="{cy-62+r*42}" width="30" height="26" fill="{WHT}"/>'
    return g


def d0(t, T):
    out = head(t, "産休・育休のあいだ", 84, "社会保険料は0円", 104)
    tf = 0.45 * T
    p = prog(t, tf, 0.7)
    asleep = t > tf
    out += monster(280, 770 + 40 * p, GRN, t, pop(t, 0.15) * (0.95 - 0.4 * p), chomp=not asleep)
    if asleep:
        for k in range(3):
            ph = (t * 0.6 + k * 0.33) % 1
            out += grp(390 + 60 * ph, 640 - 90 * ph, 0.6 + 0.6 * ph, txt(390 + 60 * ph, 640 - 90 * ph, "z", 60, BLK), op=1 - ph)
    for k in range(4):
        x = 560 + k * 115
        pull = (1 - p) * 14 * math.sin(t * 9 + k)
        out += grp(x, 630, pop(t, 0.2 + k * 0.06, 0.25), coin(x + pull, 630, 46))
    out += grp(730, 850, pop(t, tf + 0.5), txt(730, 920, "0円", 220, PNK))
    return out


def d1(t, T):
    out = head(t, "本人の分も", 88, "会社の分も免除", 104)
    for k, (lab, ic, t0) in enumerate((("本人", person, 0.1 * T), ("会社", office, 0.4 * T))):
        x = 110 + k * 450
        c = card(x, 560, 410, 400, ic(x + 205, 690) + txt(x + 205, 850, lab, 76))
        out += grp(x + 205, 760, pop(t, t0), c)
        st = (f'<rect x="{x+85}" y="870" width="240" height="96" rx="16" fill="{WHT}" stroke="{PNK}" stroke-width="10"/>' + txt(x + 205, 940, "免除", 68, PNK))
        ts = t0 + 0.2 * T
        out += grp(x + 205, 918, pop(t, ts, 0.3) * (1 + 0.6 * (1 - prog(t, ts, 0.3))), st, rot=-7)
    return out


def d2(t, T):
    out = head(t, "しかも年金は", 88, "払った扱い", 124)
    out += grp(540, 575, pop(t, 0.15, 0.3), txt(114, 590, "年金の記録（月ごと）", 44, BLK, "start"))
    n_fill = int(4 * clamp((t - 0.4 * T) / 1.0) + 0.001)
    for k in range(10):
        x = 114 + k * 86
        mid = 3 <= k < 7
        if not mid:
            b = f'<rect x="{x}" y="620" width="78" height="120" rx="10" fill="{GLD}" stroke="{BLK}" stroke-width="6"/>' + txt(x + 39, 700, "¥", 50)
        elif k - 3 < n_fill:
            b = f'<rect x="{x}" y="620" width="78" height="120" rx="10" fill="{GRN}" stroke="{BLK}" stroke-width="6"/>' + txt(x + 39, 700, "○", 50, WHT)
        else:
            b = f'<rect x="{x}" y="620" width="78" height="120" rx="10" fill="{WHT}" stroke="{BLK}" stroke-width="6" stroke-dasharray="12 10"/>'
        out += grp(x + 39, 680, pop(t, 0.15 + k * 0.04, 0.25), b)
    br = f'<path d="M376 760 L376 785 L712 785 L712 760" fill="none" stroke="{BLK}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>' + txt(544, 845, "育休の月", 50)
    out += grp(544, 800, pop(t, 0.25 * T), br)
    out += grp(540, 940, pop(t, 0.4 * T + 1.0), pill(540, 940, "納めた期間として計算", 50, 620, PNK))
    return out


def d3(t, T):
    out = head(t, "短い育休でも", 88, "14日以上で免除", 104)
    n_on = int(14 * clamp((t - 0.3 * T) / 1.4) + 0.001)
    for k in range(28):
        x, y = 166 + (k % 7) * 108, 550 + (k // 7) * 86
        on = 7 <= k < 7 + n_on
        c = f'<rect x="{x}" y="{y}" width="100" height="76" rx="10" fill="{BLU if on else WHT}" stroke="{BLK}" stroke-width="6"/>' + txt(x + 50, y + 54, str(k + 1), 40, WHT if on else BLK)
        out += grp(x + 50, y + 38, pop(t, 0.1 + k * 0.012, 0.2), c)
    out += grp(540, 950, pop(t, 0.3 * T + 1.4), txt(540, 975, f"同じ月に{max(n_on, 1)}日 → 免除", 66, PNK))
    return out


def d4(t, T):
    out = head(t, "ただしボーナス分は", 84, "1か月をこえる育休だけ", 80)
    lx = 560
    out += f'<line x1="{lx}" y1="560" x2="{lx}" y2="900" stroke="{PNK}" stroke-width="10" stroke-dasharray="18 12"/>' + grp(lx, 950, pop(t, 0.15), txt(lx, 962, "1か月", 50, PNK))
    rows = [("育休2週間", 190, "×", BLK, 0.15 * T), ("育休2か月", 640, "○", GRN, 0.5 * T)]
    for k, (lab, w, mark, col, t0) in enumerate(rows):
        y = 575 + k * 170
        out += grp(250, y + 20, pop(t, t0, 0.3), txt(130, y + 38, lab, 48, BLK, "start"))
        out += hbar(130, y + 56, w * prog(t, t0 + 0.15, 0.7), BLU if k else "#BBBBBB", 74)
        mx = 130 + w + 70
        m = f'<circle cx="{mx}" cy="{y+93}" r="46" fill="{col}" stroke="{BLK}" stroke-width="6"/>' + txt(mx, y + 116, mark, 64, WHT)
        out += grp(mx, y + 93, pop(t, t0 + 0.85, 0.3), m)
    return out


def d5(t, T):
    out = head(t, "手続きは", 88, "会社を通して", 120)
    out += baby(300, 700 - 16 * abs(math.sin(t * 5)), 0.95 * pop(t, 0.2))
    for k in range(3):
        x = 520 + k * 130
        out += grp(x, 700, pop(t, 0.35 + k * 0.12, 0.3), coin(x, 700 - 16 * abs(math.sin(t * 5 + k * 0.7 + 1)), 52))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["産休と育休のあいだ、健康保険と厚生年金の保険料は、ゼロ円になります。"], cap="休業中は保険料が免除", draw=d0,
         sfx=[(0.0, "whoosh"), (0.2, "chomp"), ("f0.45", "drop"), ("f0.45+0.5", "ding")]),
    dict(narr=["本人の分も、会社の分も、両方が免除です。"], cap="本人も会社も免除", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.1", "pop"), ("f0.3", "tick"), ("f0.4", "pop"), ("f0.6", "tick")]),
    dict(narr=["しかも将来の年金は、保険料を納めたものとして計算されます。"], cap="年金は払った扱い", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.4", "swish"), ("f0.4+1.0", "ding")]),
    dict(narr=["月をまたがない短い育休でも、14日以上とれば、その月は免除。"], cap="同じ月に14日以上", note="※令和4年10月以後に始めた育休", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.3", "swish"), ("f0.3+1.4", "ding")]),
    dict(narr=["ただしボーナスの保険料は、1か月をこえる育休のときだけ免除です。"], cap="ボーナスは1か月超", note="※賞与月の末日をふくむ連続1か月超の育休", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.15", "tick"), ("f0.15+0.85", "pop"), ("f0.5", "tick"), ("f0.5+0.85", "ding")]),
    dict(narr=["手続きは、会社を通して出します。", "フォローして、お金の仕組みを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.45, "pop"), (0.6, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v089_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v089_ikukyumenjo.mp4")
