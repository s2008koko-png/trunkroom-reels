"""#117 金（金地金）を売ったときの税金
金地金を売ったときの所得は、原則、譲渡所得として給与所得など他の所得と合わせて総合課税。
  譲渡益 = 譲渡価額 −（取得費＋譲渡費用）
  ｛金地金の譲渡益＋その年の金地金以外の総合課税の譲渡益｝− 特別控除50万円
  所有期間5年以内（短期）：そのまま／5年超（長期）：その2分の1が課税される金額。
例（この動画の計算）：100万円で買った金を300万円で売る・5年超・ほかに総合課税の譲渡益なし
  → もうけ200万円 − 50万円 = 150万円 → ×1/2 = 75万円 が給与などと合算される。
Sources (fetched 2026-12-20; 令和8年4月1日現在法令等):
国税庁 No.3161 金地金の譲渡による所得
  https://www.nta.go.jp/taxes/shiraberu/taxanswer/joto/3161.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#C9CDD2"
GLD_D = "#C98F00"


def goldbar(cx, cy, s=1.0, rot=0.0):
    """Original gold-ingot shape ~260x110."""
    g = (f'<polygon points="{cx-130},{cy+55} {cx-90},{cy-55} {cx+90},{cy-55} {cx+130},{cy+55}" fill="{GLD}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<polygon points="{cx-84},{cy-30} {cx+84},{cy-30} {cx+74},{cy-48} {cx-74},{cy-48}" fill="#FFE98A"/>'
         f'<polygon points="{cx-118},{cy+47} {cx+118},{cy+47} {cx+110},{cy+25} {cx-110},{cy+25}" fill="{GLD_D}" opacity="0.7"/>')
    return grp(cx, cy, s, g, rot=rot)


def spark(cx, cy, r, t):
    k = 0.6 + 0.4 * math.sin(t * 9)
    r *= k
    return (f'<polygon points="{cx},{cy-r:.1f} {cx+r*0.25:.1f},{cy-r*0.25:.1f} {cx+r:.1f},{cy} {cx+r*0.25:.1f},{cy+r*0.25:.1f} '
            f'{cx},{cy+r:.1f} {cx-r*0.25:.1f},{cy+r*0.25:.1f} {cx-r:.1f},{cy} {cx-r*0.25:.1f},{cy-r*0.25:.1f}" fill="{WHT}" stroke="{BLK}" stroke-width="4" stroke-linejoin="round"/>')


def d0(t, T):
    out = head(t, "金を売ったもうけ", 104, "年50万円まで 税金0円", 80)
    b = 8 * abs(math.sin(t * 4))
    out += goldbar(220, 880, pop(t, 0.1)) + goldbar(400, 880, pop(t, 0.2)) + goldbar(310, 770 - b, pop(t, 0.3))
    out += grp(400, 640, pop(t, 0.5), spark(450, 660, 44, t)) + grp(150, 700, pop(t, 0.6), spark(150, 720, 30, t + 1))
    t0 = 0.35 * T
    out += grp(760, 690, pop(t, t0), txt(760, 730, "50万円", 120, BLK))
    out += grp(760, 800, pop(t, t0 + 0.2), txt(760, 815, "まで", 60, BLK))
    out += grp(760, 925, pop(t, t0 + 0.6) * (1 + 0.04 * math.sin(t * 8)), pill(760, 925, "税金 0円", 62, 400, PNK))
    return out


def d1(t, T):
    out = head(t, "もうけ ＝", 96, "売った金額 − 買った金額", 72)
    rows = [("売った金額", "300万円", 600, GLD, 0.1 * T), ("買った金額＋手数料", "100万円", 200, GRY, 0.4 * T), ("もうけ", "200万円", 400, PNK, 0.72 * T)]
    for k, (lab, val, w, col, t0) in enumerate(rows):
        y = 545 + k * 150
        out += grp(300, y + 22, pop(t, t0, 0.3), txt(130, y + 38, lab, 44, BLK, "start"))
        out += hbar(130, y + 54, w * prog(t, t0 + 0.15, 0.6), col)
        out += grp(130 + w + 110, y + 86, pop(t, t0 + 0.6, 0.3), txt(130 + w + 22, y + 104, val, 54, PNK if k == 2 else BLK, "start"))
    return out


def d2(t, T):
    out = head(t, "そこから", 96, "50万円を引く", 130)
    x, y, h = 140, 700, 130
    t0 = 0.3 * T
    p = prog(t, t0, 0.8)
    out += grp(540, 765, pop(t, 0.15), hbar(x, y, 600, PNK, h) + hbar(x + 600, y - 150 * p, 200, GRN if p > 0.5 else PNK, h))
    out += grp(x + 700, y - 150 + 65, pop(t, t0 + 0.6), txt(x + 700, y - 150 + 85, "−50万", 58, WHT))
    out += grp(x + 300, y + 65, pop(t, t0 + 0.9), txt(x + 300, y + 88, "150万円", 76, WHT))
    out += grp(250, 610, pop(t, 0.3), txt(140, 625, "もうけ 200万円", 46, BLK, "start"))
    out += grp(540, 925, pop(t, t0 + 1.2) * (1 + 0.03 * math.sin(t * 8)), pill(540, 925, "のこり 150万円", 54, 520, BLK, YEL))
    return out


def d3(t, T):
    out = head(t, "5年をこえて持っていたら", 76, "さらに半分", 130)
    x, y, h = 140, 700, 130
    t0 = 0.4 * T
    p = prog(t, t0, 1.0)
    out += grp(440, 600, pop(t, 0.2), pill(330, 605, "持っていた期間 5年超", 42, 480, BLK, YEL))
    out += f'<rect x="{x}" y="{y}" width="600" height="{h}" rx="8" fill="none" stroke="{BLK}" stroke-width="6" stroke-dasharray="16 12" opacity="{pop(t, 0.15):.2f}"/>' if t > 0.15 else ""
    out += grp(440, 765, pop(t, 0.15), hbar(x, y, 600 - 300 * p, PNK, h))
    val = int(round(150 - 75 * p))
    out += grp(290, 765, pop(t, 0.3), txt(290, 790, f"{val}万円", 70, WHT))
    out += grp(860, 765, pop(t, t0) * (1 + 0.05 * math.sin(t * 8)), f'<circle cx="860" cy="765" r="92" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>' + txt(860, 790, "×1/2", 66, PNK))
    out += grp(540, 930, pop(t, t0 + 1.1), pill(540, 930, "150万円 → 75万円", 54, 600, PNK))
    return out


def d4(t, T):
    out = head(t, "ただし のこりは", 92, "給料と合わせて計算", 92)
    t0 = 0.3 * T
    p = prog(t, t0, 0.8)
    xa, xb = 120 + 60 * p, 520 - 60 * p
    out += grp(xa + 130, 670, pop(t, 0.1), card(xa, 580, 260, 180, txt(xa + 130, 695, "給料", 80, BLU)))
    out += grp(xb + 130, 670, pop(t, 0.25), card(xb, 580, 260, 180, goldbar(xb + 130, 650, 0.6) + txt(xb + 130, 742, "金の分", 44)))
    if p < 0.9:
        out += grp(450, 670, pop(t, 0.3) * (1 - p), txt(450, 700, "＋", 90))
    out += monster(860, 700 - 10 * abs(math.sin(t * 5)), RED, t, 0.7 * pop(t, t0 + 0.6))
    out += grp(860, 600, pop(t, t0 + 0.8), "")
    out += grp(430, 900, pop(t, 0.6 * T) * (1 + 0.03 * math.sin(t * 8)), pill(430, 900, "確定申告が必要なことも", 46, 620, PNK))
    return out


def d5(t, T):
    out = head(t, "金のもうけには", 110, "50万円の特別控除", 100)
    b = 14 * abs(math.sin(t * 5))
    out += goldbar(250, 720 - b, 0.95 * pop(t, 0.2), rot=-6) + goldbar(830, 720 - b, 0.95 * pop(t, 0.3), rot=6)
    out += grp(540, 690, pop(t, 0.35), spark(540, 690, 60, t))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["きんを売ったもうけ、ねん50万円までは、税金がかかりません。"], cap="金を売ったときの税金", note="※ほかに総合課税の譲渡益がない場合", draw=d0,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), (0.3, "pop"), ("f0.35", "ding")]),
    dict(narr=["もうけは、売った金額から、買った金額と手数料を引いたもの。"], cap="売値−買値＝もうけ", note="※例：100万円で買い300万円で売る", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.1", "tick"), ("f0.4", "tick"), ("f0.72", "ding")]),
    dict(narr=["そこから、50万円を引きます。", "のこりが、税金の計算に入ります。"], cap="もうけ−50万円", note="※譲渡所得の特別控除", draw=d2,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.3", "swish"), ("f0.3+1.2", "ding")]),
    dict(narr=["5年をこえて持っていた、きんなら、さらに半分になります。"], cap="5年超なら さらに半分", note="※5年以内なら半分にならない", draw=d3,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.4", "drop"), ("f0.4+1.1", "ding")]),
    dict(narr=["ただし、のこった分は、給料と合わせて税金を計算。", "確定申告が必要なこともあります。"], cap="給料と合わせて計算", note="※総合課税の譲渡所得", draw=d4,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), (0.25, "pop"), ("f0.3", "swish"), ("f0.3+0.6", "chomp"), ("f0.6", "pop")]),
    dict(narr=["きんのもうけには、50万円の控除がある。", "フォローして、お金のしくみを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.3, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v117_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v117_kin.mp4")
