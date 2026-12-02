"""#065 年金にかかる税金 — 老後の年金は雑所得・65歳以上は年110万円以下なら所得ゼロ・400万円以下は確定申告不要.
Sources (fetched 2026-12-02):
  国税庁 No.1600 公的年金等の課税関係（令和8年4月1日現在法令等） https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1600.htm
  国税庁 暮らしの税情報（令和8年度版）高齢者と税（年金と税） https://www.nta.go.jp/publication/pamph/koho/kurashi/html/03_1.htm
"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403


def tick(cx, cy, r=34):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{GRN}" stroke="{BLK}" stroke-width="7"/>'
            f'<path d="M{cx-r*0.45:.1f} {cy} L{cx-r*0.1:.1f} {cy+r*0.38:.1f} L{cx+r*0.5:.1f} {cy-r*0.35:.1f}" fill="none" stroke="{WHT}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>')


def office(x, y):
    """Simple public-office building 200x200."""
    b = f'<rect x="{x}" y="{y+70}" width="200" height="130" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    b += f'<polygon points="{x-14},{y+72} {x+100},{y} {x+214},{y+72}" fill="{BLU}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
    for k in range(4):
        b += f'<rect x="{x+22+k*44}" y="{y+92}" width="22" height="108" fill="{BLK}" opacity="0.75"/>'
    return b


def d0(t, T):
    out = head(t, "年金にも税金はかかる", 80, "110万円まで所得ゼロ", 92)
    out += icon("old", 130, 640)
    for k in range(3):
        out += coin(320 + k * 22, 800 - k * 34 - 5 * abs(math.sin(t * 6 + k)), 44)
    mx = 1020 - 180 * prog(t, 0.3, 0.8) + 14 * math.sin(t * 7)
    out += monster(mx, 760, RED, t, 0.8)
    sh = (f'<path d="M560 600 L660 640 L660 790 Q660 880 560 930 Q460 880 460 790 L460 640 Z" fill="{GRN}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
          + txt(560, 760, "控除", 60, WHT) + txt(560, 830, "110万", 50, WHT))
    return out + grp(560, 765, pop(t, 0.45 * T), sh)


def d1(t, T):
    out = head(t, "年金には", 80, "専用の控除がある", 104)
    for k, (lab, v, col) in enumerate((("65歳以上", 110, PNK), ("65歳未満", 60, BLU))):
        y, t0 = 560 + k * 185, 0.1 * T + k * 0.35 * T
        out += grp(240, y + 20, pop(t, t0, 0.3), txt(130, y + 38, lab, 50, BLK, "start"))
        out += hbar(130, y + 58, v * 5 * prog(t, t0 + 0.15, 0.7), col, 80)
        out += grp(130 + v * 5 + 130, y + 98, pop(t, t0 + 0.7, 0.3), txt(130 + v * 5 + 22, y + 122, f"{v}万円", 64, BLK, "start"))
    return out + grp(540, 950, pop(t, 0.75 * T), pill(540, 950, "ここまでは 所得ゼロ", 44, 520))


def d2(t, T):
    out = head(t, "110万円をこえると", 84, "所得として計算", 112)
    out += f'<line x1="150" y1="984" x2="480" y2="984" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    out += f'<rect x="200" y="760" width="230" height="220" rx="8" fill="{GRN}" stroke="{BLK}" stroke-width="8"/>' + txt(315, 890, "控除", 60, WHT)
    h = 170 * prog(t, 0.3, 0.9)
    if h > 0:
        out += f'<rect x="200" y="{760-h:.1f}" width="230" height="{h:.1f}" rx="8" fill="{RED}" stroke="{BLK}" stroke-width="8"/>'
    out += grp(315, 690, pop(t, 1.1), txt(315, 700, "所得", 60, WHT))
    out += f'<line x1="150" y1="760" x2="480" y2="760" stroke="{BLK}" stroke-width="6" stroke-dasharray="16 12"/>'
    out += monster(790, 760 - 10 * abs(math.sin(t * 5)), RED, t, 0.85 * pop(t, 0.4 * T))
    if t > 0.4 * T + 0.4:
        for k in range(3):
            q = ((t - 0.4 * T) * 0.9 + k / 3) % 1
            out += grp(0, 0, 1, coin(450 + 260 * q, 680 + 90 * q - 90 * math.sin(q * math.pi), 30), op=1 - clamp((q - 0.85) / 0.15))
    return out


def d3(t, T):
    out = head(t, "年金400万円以下なら", 80, "確定申告は不要", 112)
    for k, lab in enumerate(("年金が400万円以下", "ほかの所得20万円以下")):
        y, t0 = 545 + k * 165, 0.1 * T + k * 0.3 * T
        out += grp(540, y + 70, pop(t, t0), card(110, y, 860, 140, txt(160, y + 90, lab, 56, BLK, "start")))
        out += grp(900, y + 70, pop(t, t0 + 0.35), tick(900, y + 70))
    return out + grp(540, 940, pop(t, 0.72 * T) * (1 + 0.04 * math.sin(t * 9)), pill(540, 940, "確定申告 いらない", 54, 560, PNK))


def d4(t, T):
    out = head(t, "ただし", 80, "もどすには申告が必要", 90)
    out += office(730, 570) + grp(205, 690, pop(t, 0.2), icon("wallet", 140, 610))
    out += grp(480, 680, pop(t, 0.25 * T), card(410, 590, 140, 180, txt(480, 650, "申告", 44, PNK)
               + f'<line x1="435" y1="690" x2="525" y2="690" stroke="{BLK}" stroke-width="6" stroke-linecap="round"/><line x1="435" y1="725" x2="505" y2="725" stroke="{BLK}" stroke-width="6" stroke-linecap="round"/>'), rot=-5)
    if t > 0.45 * T:
        for k in range(3):
            q = ((t - 0.45 * T) * 0.7 + k / 3) % 1
            out += grp(0, 0, 1, coin(760 - 520 * q, 578 - 40 * math.sin(q * math.pi), 28), op=min(1, q * 6, (1 - q) * 6))
    return out + grp(540, 900, pop(t, 0.62 * T), pill(540, 900, "住民税の申告がいる場合も", 42, 620))


def d5(t, T):
    out = head(t, "年金にも", 80, "税金のルールがある", 96)
    out += grp(315, 690, pop(t, 0.2), icon("old", 250, 620 - 16 * abs(math.sin(t * 5))))
    out += grp(540, 700, pop(t, 0.35), coin(540, 700 - 16 * abs(math.sin(t * 5 + 1)), 60))
    out += monster(790, 700 - 16 * abs(math.sin(t * 5 + 2)), RED, t, 0.55 * pop(t, 0.5))
    return out + follow(t, 0.5 * T)


SCENES = [
    dict(narr=["年金にも、税金がかかります。", "でも65歳以上は、ねん110万円まで所得ゼロ。"], cap="老後の年金は雑所得", note="※65歳以上・公的年金等の収入が110万円以下", draw=d0,
         sfx=[(0.0, "whoosh"), (0.3, "chomp"), ("f0.45", "ding")]),
    dict(narr=["専用の控除があるからです。", "65歳未満は、60万円まで。"], cap="公的年金等控除", note="※公的年金等の収入がこの額以下の場合", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.1", "tick"), ("f0.45", "tick"), ("f0.75", "pop")]),
    dict(narr=["こえると、税金の計算に入り、所得税は年金から天引きです。"], cap="所得税は年金から天引き", csize=58, note="※天引きは年金が一定額をこえる場合", draw=d2,
         sfx=[(0.0, "whoosh"), (0.3, "swish"), ("f0.4", "pop"), ("f0.4+0.5", "chomp")]),
    dict(narr=["年金400万円以下、ほかの所得20万円以下なら、確定申告は不要です。"], cap="2つの条件でOK", note="※全額が源泉徴収の対象の年金の場合", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.1", "pop"), ("f0.4", "pop"), ("f0.72", "ding")]),
    dict(narr=["ただし、払いすぎた税金をもどすには、申告が必要です。"], cap="還付は申告が必要", draw=d4,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.25", "pop"), ("f0.45", "swish"), ("f0.62", "pop")]),
    dict(narr=["年金にも、税金のルールがあります。", "フォローして、お金を学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.35, "pop"), ("f0.5", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v065_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v065_nenkinzei.mp4")
