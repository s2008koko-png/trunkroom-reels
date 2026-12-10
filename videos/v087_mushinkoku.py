"""#087 無申告加算税 — 確定申告（翌年2月16日〜3月15日）を期限までにしないと、納める税金のほかに無申告加算税。
税務署の調査を受けた後の期限後申告・決定：納付税額50万円までの部分15%・50万円超300万円までの部分20%・300万円超の部分30%（令和5年分以降）。
調査の通知の前に自主的に期限後申告：5%。法定申告期限から1か月以内に自主的に申告し、納付税額を法定納期限までに全額納付している等の条件を満たせば課されない。
納付がおくれた分は延滞税も別に必要。気づいたらできるだけ早く申告。
Sources (fetched 2026-12-10):
国税庁 No.2024 確定申告を忘れたとき（令和8年4月1日現在法令等）
  https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2024.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403


def paper(cx, cy, label, s=1.0, rot=0.0):
    """Original sheet of paper ~170x210 with a title and lines."""
    g = f'<rect x="{cx-85}" y="{cy-105}" width="170" height="210" rx="10" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>' + txt(cx, cy - 48, label, 40)
    for k in range(3):
        g += f'<line x1="{cx-55}" y1="{cy-10+k*34}" x2="{cx+55}" y2="{cy-10+k*34}" stroke="{BLK}" stroke-width="6" stroke-linecap="round" opacity="0.4"/>'
    return grp(cx, cy, s, g, rot=rot)


def stack(t, top_h, top_col=PNK, s=1.0):
    """The tax bill: a gold base block (the real tax) with an extra block sitting on top (the penalty)."""
    g = (f'<rect x="150" y="720" width="330" height="250" rx="14" fill="{GLD}" stroke="{BLK}" stroke-width="8"/>'
         + txt(315, 835, "本来の", 54) + txt(315, 905, "税金", 60))
    if top_h > 2:
        g += f'<rect x="150" y="{712-top_h:.1f}" width="330" height="{top_h:.1f}" rx="10" fill="{top_col}" stroke="{BLK}" stroke-width="8"/>'
    return grp(315, 800, s, g)


def d0(t, T):
    out = head(t, "確定申告を忘れると", 88, "税金に15%以上の上乗せ", 80)
    tf = 0.42 * T
    p = prog(t, tf, 0.6)
    out += stack(t, 110 * p, s=pop(t, 0.15))
    shake = 8 * math.sin(t * 40) * (1 - clamp((t - tf - 0.6) / 0.5)) if t > tf + 0.6 else 0
    out += grp(740, 760, pop(t, tf + 0.2), txt(740 + shake, 800, "+15%", 170, PNK) + txt(740, 900, "以上", 80))
    return out


def d1(t, T):
    out = head(t, "名前は", 80, "無申告加算税", 124)
    rows = [(15, "50万円まで", 0.2 * T), (20, "300万円まで", 0.45 * T), (30, "300万円超", 0.65 * T)]
    out += f'<line x1="170" y1="914" x2="910" y2="914" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    for k, (v, lab, t0) in enumerate(rows):
        x = 200 + k * 245
        h = v * 9.2 * prog(t, t0, 0.5)
        col = PNK if k == 2 else BLK
        if h > 1:
            out += f'<rect x="{x}" y="{910-h:.1f}" width="190" height="{h:.1f}" rx="8" fill="{col}"/>'
        out += grp(x + 95, 880 - v * 9.2, pop(t, t0 + 0.4, 0.25), txt(x + 95, 895 - v * 9.2, f"{v}%", 70, col))
        out += grp(x + 95, 960, pop(t, t0, 0.25), txt(x + 95, 972, lab, 36))
    return out


def d2(t, T):
    out = head(t, "自分から出せば", 88, "5%になる", 130)
    tf = 0.45 * T
    p = prog(t, tf, 0.8)
    done = p >= 1
    out += stack(t, 110 - 73 * p, GRN if done else PNK, s=pop(t, 0.15))
    val = int(round(15 - 10 * p))
    out += grp(740, 790, pop(t, 0.3), txt(740, 850, f"+{val}%", 180, GRN if done else PNK))
    out += grp(740, 610, pop(t, 0.2), pill(740, 610, "調査の連絡の前に", 44, 430))
    return out


def d3(t, T):
    out = head(t, "1か月以内なら", 88, "かからない場合も", 100)
    out += f'<line x1="130" y1="800" x2="950" y2="800" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>'
    flag = (f'<line x1="240" y1="620" x2="240" y2="800" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>'
            f'<polygon points="240,620 380,655 240,695" fill="{PNK}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>') + txt(240, 600, "期限", 50)
    out += grp(240, 710, pop(t, 0.15), flag)
    w = 440 * prog(t, 0.3 * T, 0.9)
    if w > 4:
        out += f'<rect x="246" y="712" width="{w:.1f}" height="84" rx="8" fill="{GRN}" stroke="{BLK}" stroke-width="6"/>'
    out += grp(466, 755, pop(t, 0.3 * T + 0.7, 0.3), txt(466, 773, "1か月以内", 54, WHT))
    out += paper(246 + 300 * prog(t, 0.3 * T, 1.0), 905, "申告", 0.72 * pop(t, 0.3 * T, 0.25), rot=-6)
    out += grp(830, 690, pop(t, 0.62 * T), f'<circle cx="830" cy="690" r="112" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>' + txt(830, 735, "0%", 120, PNK))
    return out


def d4(t, T):
    out = head(t, "おくれた日数分", 88, "延滞税も別にかかる", 92)
    a = t * 150
    clock = (f'<circle cx="290" cy="770" r="150" fill="{WHT}" stroke="{BLK}" stroke-width="10"/>'
             + "".join(f'<line x1="290" y1="640" x2="290" y2="662" stroke="{BLK}" stroke-width="8" transform="rotate({k*30} 290 770)"/>' for k in range(12))
             + f'<line x1="290" y1="770" x2="290" y2="665" stroke="{PNK}" stroke-width="12" stroke-linecap="round" transform="rotate({a:.1f} 290 770)"/>'
             + f'<line x1="290" y1="770" x2="290" y2="700" stroke="{BLK}" stroke-width="14" stroke-linecap="round" transform="rotate({a/12:.1f} 290 770)"/>'
             + f'<circle cx="290" cy="770" r="14" fill="{BLK}"/>')
    out += grp(290, 770, pop(t, 0.15), clock)
    out += grp(730, 600, pop(t, 0.3), pill(730, 600, "延滞税", 54, 280, PNK))
    for k in range(6):
        t0 = 0.25 * T + k * 0.1 * T
        x, y = 560 + (k % 3) * 170, 920 - (k // 3) * 140
        out += grp(x, y, pop(t, t0, 0.3), coin(x, y, 60))
    return out


def d5(t, T):
    out = head(t, "気づいたら", 88, "すぐ申告", 130)
    p = prog(t, 0.2 * T, 0.9)
    office = card(650, 560, 290, 270, f'<rect x="690" y="640" width="210" height="190" fill="{BLU}"/><rect x="765" y="730" width="60" height="100" fill="{BLK}"/>'
                  f'<rect x="650" y="560" width="290" height="270" rx="20" fill="none" stroke="{BLK}" stroke-width="8"/>' + txt(795, 622, "税務署", 50))
    out += grp(795, 695, pop(t, 0.2), office)
    out += paper(230 + 330 * p, 700 - 70 * math.sin(math.pi * p) - 10 * abs(math.sin(t * 6)), "申告", 0.8 * pop(t, 0.15), rot=-8 + 8 * p)
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["確定申告を忘れて、調査を受けると。", "税金に、15パーセント以上が上乗せされます。"], cap="忘れると上乗せ", note="※無申告加算税・調査を受けた後の場合", draw=d0,
         sfx=[(0.0, "whoosh"), ("f0.42", "drop"), ("f0.42+0.6", "ding")]),
    dict(narr=["名前は、無申告加算税。", "税額が大きい部分は、最大30パーセントです。"], cap="税額が大きいほど高い", note="※納める税額のうち、その部分にかかる率", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.2", "tick"), ("f0.45", "tick"), ("f0.65", "tick"), ("f0.65+0.4", "pop")]),
    dict(narr=["調査の連絡が来る前に、自分から出せば、5パーセントです。"], cap="自分から出せば5%", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.45", "drop"), ("f0.45+0.8", "ding")]),
    dict(narr=["期限から1か月以内に、自分から出すなど。", "条件を満たせば、かかりません。"], cap="1か月以内の特例", note="※税金を期限までに全額納めている等の条件あり", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.3", "swish"), ("f0.62", "ding")]),
    dict(narr=["納めるのがおくれた分は、延滞税も別にかかります。"], cap="延滞税は日数で増える", draw=d4,
         sfx=[(0.0, "whoosh")] + [(f"f{0.25+k*0.1:.2f}", "tick") for k in range(6)]),
    dict(narr=["忘れたと気づいたら、できるだけ早く申告。", "フォローして、お金の仕組みを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), ("f0.2", "swish"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v087_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v087_mushinkoku.mp4")
