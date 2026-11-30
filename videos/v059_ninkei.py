"""#059 退職後の健康保険（協会けんぽの任意継続）。
在職中の保険料は被保険者と事業主の折半 → 任意継続は全額自己負担（退職前に控除されていた保険料の2倍・上限あり）。
加入条件：資格喪失日の前日までに継続して2か月以上の被保険者期間／資格喪失日（退職日の翌日等）から20日以内に申出。
加入期間：任意継続被保険者となってから2年間（最長2年）。
保険料は退職時の標準報酬月額で決定。令和8年度の任意継続被保険者の標準報酬月額の上限は32万円。
退職後の選択肢：協会けんぽの任意継続／国民健康保険／ご家族の健康保険（被扶養者）。保険料や給付内容を比較検討して選ぶ。
国民健康保険の保険料は市区町村により異なる。
Sources (fetched 2026-11-30): 協会けんぽ 任意継続の加入条件について
https://www.kyoukaikenpo.or.jp/faq/voluntary_continuation/002/index.html /
令和8年度の任意継続被保険者の標準報酬月額の上限について https://www.kyoukaikenpo.or.jp/news/r07_dec/1259.html /
宮城支部 会社を退職するとき https://www.kyoukaikenpo.or.jp/shibu/miyagi/public_relations/018/ /
岡山支部 退職後の健康保険のご案内 https://www.kyoukaikenpo.or.jp/shibu/okayama/public_relations/007/ /
高知支部 退職後の健康保険加入のご案内 https://www.kyoukaikenpo.or.jp/shibu/kochi/assets/R7ninkei.pdf"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

SK = f'stroke="{BLK}" stroke-width="8" stroke-linejoin="round"'
NOTE = "※協会けんぽの任意継続の場合・上限あり"


def person(cx, cy, col, s=1.0):
    """Original simple person: round head + body."""
    b = (f'<path d="M{cx-60} {cy+90} Q{cx-60} {cy} {cx} {cy} Q{cx+60} {cy} {cx+60} {cy+90} Z" fill="{col}" {SK}/>'
         f'<circle cx="{cx}" cy="{cy-45}" r="42" fill="#FFD9B0" {SK}/>')
    return grp(cx, cy, s, b)


def d0(t, T):
    out = head(t, "退職後の健康保険料", 90, "天引きの2倍に？", 104)
    t0 = 0.45 * T
    p = prog(t, t0, 0.9)
    out += txt(120, 600, "在職中の天引き", 46, BLK, "start") + hbar(120, 620, 330, GRN, 80)
    out += txt(120, 800, "退職後", 46, BLK, "start")
    sh = 8 * math.sin(t * 40) * (1 - clamp((t - t0 - 0.9) / 0.5)) if t > t0 + 0.9 else 0
    out += hbar(120 + sh, 820, 330 + 330 * p, PNK if p > 0.05 else GRN, 80)
    out += f'<line x1="450" y1="610" x2="450" y2="910" stroke="{BLK}" stroke-width="5" stroke-dasharray="14 10"/>'
    out += grp(880, 700, pop(t, t0 + 0.9), txt(880, 745, "×2", 130, PNK), rot=-8)
    return out


def d1(t, T):
    out = head(t, "理由は", 76, "会社の半分が消える", 96)
    t0 = 0.5 * T
    p = prog(t, t0, 0.8)
    out += grp(540, 590, pop(t, 0.15), pill(540, 590, "健康保険料", 50, 380))
    wA = 410 * (1 - p)
    if wA > 12:
        out += f'<rect x="130" y="670" width="{wA:.1f}" height="170" rx="12" fill="{BLU}" stroke="{BLK}" stroke-width="8" opacity="{1-p:.2f}"/>'
        if p < 0.4:
            out += txt(335, 778, "会社", 70, WHT)
    xb = 540 - 410 * p
    out += f'<rect x="{xb:.1f}" y="670" width="{950-xb:.1f}" height="170" rx="12" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>'
    out += txt((xb + 950) / 2, 778, "本人", 70, WHT)
    out += grp(540, 930, pop(t, t0 + 0.8), txt(540, 955, "全額が自分の負担", 76, PNK))
    if p <= 0:
        out += grp(540, 930, pop(t, 0.4), txt(540, 950, "半分ずつ", 60, BLK))
    return out


def d2(t, T):
    out = head(t, "任意継続とは", 100, "最長2年つづけられる", 90)
    out += grp(540, 590, pop(t, 0.15), pill(540, 590, "退職後も同じ健康保険", 46, 560))
    n = 0
    for r in range(2):
        out += txt(110, 728 + r * 120, f"{r+1}年目", 44, BLK, "start")
        for c in range(12):
            k = r * 12 + c
            t0 = 0.25 * T + k * (0.5 * T / 24)
            x, y = 268 + c * 58, 680 + r * 120
            out += f'<rect x="{x}" y="{y}" width="48" height="70" rx="8" fill="{WHT}" stroke="{BLK}" stroke-width="5"/>'
            s = pop(t, t0, 0.2)
            if s > 0:
                out += grp(x + 24, y + 35, s, f'<rect x="{x}" y="{y}" width="48" height="70" rx="8" fill="{GRN}" stroke="{BLK}" stroke-width="5"/>')
                n = k + 1
    out += grp(540, 950, pop(t, 0.2), txt(540, 970, f"{n}か月", 70, PNK if n == 24 else BLK))
    return out


def d3(t, T):
    out = head(t, "保険料には上限", 100, "月給32万円で計算", 100)
    base, unit = 970, 7.6  # 1万円 = 7.6px → 50万円 = 380px
    p = prog(t, 0.12 * T, 0.9)
    h = 50 * unit * p
    cap = 32 * unit
    cut = prog(t, 0.55 * T, 0.6)
    out += f'<line x1="130" y1="{base+4}" x2="520" y2="{base+4}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    low = min(h, cap)
    out += f'<rect x="210" y="{base-low:.1f}" width="220" height="{low:.1f}" rx="8" fill="{GLD}" stroke="{BLK}" stroke-width="6"/>'
    if h > cap:
        out += grp(320, base - cap - (h - cap) / 2, 1,
                   f'<rect x="210" y="{base-h-70*cut:.1f}" width="220" height="{h-cap:.1f}" rx="8" fill="{PNK}" stroke="{BLK}" stroke-width="6"/>',
                   op=1 - 0.8 * cut)
    out += grp(320, 560, pop(t, 0.12 * T + 0.9) * (1 - cut), txt(320, 572, "月給50万円", 44, BLK))
    s = pop(t, 0.4 * T)
    out += grp(540, base - cap, s, f'<line x1="150" y1="{base-cap:.1f}" x2="940" y2="{base-cap:.1f}" stroke="{BLK}" stroke-width="8" stroke-dasharray="22 14"/>')
    out += grp(740, base - cap - 60, s, pill(740, base - cap - 60, "上限 32万円", 54, 400, PNK))
    out += grp(740, 880, pop(t, 0.55 * T + 0.5), txt(740, 870, "こえた分は", 50, BLK) + txt(740, 940, "計算に入れない", 50, BLK))
    return out


def d4(t, T):
    out = head(t, "選択肢は3つ", 110, "くらべて選ぶ", 120)
    items = [("任意継続", GRN), ("国民健康保険", BLU), ("家族の扶養", PNK)]
    sel = int(t / 0.7) % 3
    for k, (lab, col) in enumerate(items):
        x = 105 + k * 300
        inner = person(x + 135, 690, col) + txt(x + 135, 860, lab, 40 if len(lab) > 5 else 50, BLK)
        if k == 2:
            inner += person(x + 205, 720, GLD, 0.6)
        up = -18 if (sel == k and t > 0.4 * T) else 0
        out += grp(x + 135, 740 + up, pop(t, 0.15 + k * 0.25), card(x, 570 + up, 270, 340, f'<g transform="translate(0,{up})">{inner}</g>'))
    if t > 0.4 * T:
        ax = 240 + sel * 300
        out += f'<polygon points="{ax-34},{985} {ax+34},{985} {ax},{935}" fill="{BLK}"/>'
    return out


def d5(t, T):
    out = head(t, "任意継続の申出は", 96, "退職の翌日から20日", 92)
    n = 1 + int(19 * prog(t, 0.15 * T, 1.2) + 0.001)
    cal = (f'<rect x="400" y="545" width="280" height="290" rx="20" fill="{WHT}" {SK}/>'
           f'<path d="M400 625 L400 565 Q400 545 420 545 L660 545 Q680 545 680 565 L680 625 Z" fill="{PNK}" {SK}/>'
           f'<circle cx="460" cy="585" r="13" fill="{WHT}"/><circle cx="620" cy="585" r="13" fill="{WHT}"/>'
           + txt(540, 790, str(n), 150, PNK if n == 20 else BLK))
    out += grp(540, 690, pop(t, 0.1), cal)
    out += grp(820, 700, pop(t, 0.15 * T + 1.2), txt(820, 725, "日以内", 70, BLK))
    return out + follow(t, 0.5 * T)


SCENES = [
    dict(narr=["退職後の健康保険料。", "天引きの2倍になることがあります。"], cap="退職後は保険料が2倍？", note=NOTE, draw=d0,
         sfx=[(0.0, "whoosh"), ("f0.45", "drop"), ("f0.45+0.9", "ding")]),
    dict(narr=["在職中は、会社が半分負担。", "辞めると、全額が自分の負担です。"], cap="会社の負担がなくなる", draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.5", "swish"), ("f0.5+0.8", "pop")]),
    dict(narr=["任意継続は、退職後も、同じ健康保険に最長2年、はいれる制度です。"], cap="同じ保険に最長2年", note="※加入期間が継続して2か月以上の人が対象", draw=d2,
         sfx=[(0.0, "whoosh"), (0.15, "pop")] + [(f"f{0.25+k*0.125:.3f}", "tick") for k in range(4)] + [("f0.75", "ding")]),
    dict(narr=["ただし、上限あり。", "月給のめやす32万円までで計算します。"], cap="月給32万円までで計算", note="※協会けんぽ・令和8年度の標準報酬月額の上限", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.12", "drop"), ("f0.4", "pop"), ("f0.55", "swish")]),
    dict(narr=["国民健康保険や、家族の扶養もあります。", "くらべて選びましょう。"], cap="ほかの道とくらべる", note="※国保の保険料は市区町村で異なります", draw=d4,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.4, "pop"), (0.65, "pop"), ("f0.4", "tick")]),
    dict(narr=["任意継続のもうしでは、退職の翌日から20日以内。", "フォローして学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), ("f0.15+1.2", "ding"), ("f0.5", "pop")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v059_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v059_ninkei.mp4")
