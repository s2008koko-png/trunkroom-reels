"""#075 給与所得控除 — 会社員の給与から式で自動的に引かれる概算控除。年収400万円→124万円・最低74万円（令和8・9年分）・上限195万円。
Sources (fetched 2026-12-06):
国税庁 No.1410 給与所得控除（令和8年分・9年分の表：220万円まで74万円／×30%+8万円／×20%+44万円／×10%+110万円／850万円超195万円）
  https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1410.htm
国税庁 令和8年度税制改正（所得税の基礎控除の引上げ等関係）Q&A（令和8年5月）（最低保障額65万円→74万円・令和8年12月1日施行・年末調整で精算）
  https://www.nta.go.jp/users/gensen/2026kiso/pdf/0026005-024.pdf
財務省 給与所得控除制度・最低保障額の特例の概要（「概算控除として給与所得控除の適用」・令和7年分65万円・令和8・9年分は特例で74万円）
  https://www.mof.go.jp/tax_policy/summary/income/049.pdf"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#BBBBBB"


def gear(cx, cy, r, ang, col=BLU):
    g = ""
    for k in range(8):
        a = math.radians(ang + k * 45)
        x, y = cx + r * math.sin(a), cy - r * math.cos(a)
        g += f'<rect x="{x-20:.1f}" y="{y-20:.1f}" width="40" height="40" rx="6" fill="{col}" stroke="{BLK}" stroke-width="7" transform="rotate({ang + k*45:.1f} {x:.1f} {y:.1f})"/>'
    g += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" stroke="{BLK}" stroke-width="8"/>'
    return g + f'<circle cx="{cx}" cy="{cy}" r="{r*0.38:.1f}" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'


def arrow(x1, x2, y, col=BLK):
    return (f'<line x1="{x1}" y1="{y}" x2="{x2-14}" y2="{y}" stroke="{col}" stroke-width="12" stroke-linecap="round"/>'
            f'<polygon points="{x2},{y} {x2-26},{y-20} {x2-26},{y+20}" fill="{col}"/>')


def d0(t, T):
    out = head(t, "年収400万円の会社員は", 76, "124万円を自動で引ける", 80)
    t0 = 0.45 * T
    p = prog(t, t0, 1.0)
    bar = (f'<rect x="120" y="610" width="840" height="120" rx="18" fill="{GLD}" stroke="{BLK}" stroke-width="8"/>'
           + (f'<rect x="{960-260*p:.1f}" y="614" width="{260*p-4:.1f}" height="112" rx="14" fill="{PNK}"/>' if p > 0.03 else ""))
    out += txt(120, 588, "年収400万円", 48, BLK, "start") + bar
    out += grp(540, 782, pop(t, t0 + 0.2), pill(540, 782, "税金の計算から引く額", 40, 480))
    val = int(round(124 * p))
    return out + txt(540, 945, f"{val}万円", 140, PNK if p >= 1 else BLK)


def d1(t, T):
    out = head(t, "名前は", 84, "給与所得控除", 130)
    out += grp(215, 720, pop(t, 0.2), card(100, 620, 230, 200) + txt(215, 745, "年収", 72))
    out += grp(390, 720, pop(t, 0.35), arrow(350, 420, 720))
    out += grp(540, 720, pop(t, 0.3), gear(540, 720, 92, t * 90))
    t1 = 0.5 * T
    out += grp(690, 720, pop(t, t1), arrow(660, 730, 720))
    out += grp(865, 720, pop(t, t1 + 0.15), card(750, 620, 230, 200) + txt(865, 715, "引ける", 54, PNK) + txt(865, 785, "金額", 54, PNK))
    q = clamp((t - 0.6) / max(0.1, t1 - 0.6))
    if 0 < q < 1:
        out += coin(215 + 325 * q, 720 - 150 * math.sin(q * math.pi), 34)
    return out + grp(540, 930, pop(t, 0.6), pill(540, 930, "決まった式で 自動的に計算", 44, 640))


def d2(t, T):
    out = head(t, "年収が多いほど", 84, "引ける額もふえる", 100)
    rows = [("200万", 74), ("400万", 124), ("600万", 164), ("850万超", 195)]
    base, unit = 925, 1.45
    out += f'<line x1="120" y1="{base+4}" x2="960" y2="{base+4}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    for k, (lab, v) in enumerate(rows):
        t0 = 0.08 * T + k * 0.2 * T
        x, h = 160 + k * 200, v * unit * prog(t, t0, 0.5)
        col = PNK if k == 3 else BLU
        if h > 1:
            out += f'<rect x="{x}" y="{base-h:.1f}" width="150" height="{h:.1f}" rx="8" fill="{col}" stroke="{BLK}" stroke-width="7"/>'
        out += grp(x + 75, base - v * unit - 30, pop(t, t0 + 0.35, 0.3), txt(x + 75, base - v * unit - 16, f"{v}万", 50, col if k == 3 else BLK))
        out += txt(x + 75, base + 52, lab, 38)
    out += grp(250, 600, pop(t, 0.2), pill(250, 600, "年収ごとの控除額", 38, 360))
    return out


def d3(t, T):
    out = head(t, "いちばん低い額は", 84, "65万→74万円に", 110)
    base, unit, t0 = 960, 3.6, 0.4 * T
    p = prog(t, t0, 0.8)
    out += f'<line x1="130" y1="{base+4}" x2="950" y2="{base+4}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    out += grp(300, 840, pop(t, 0.2), f'<rect x="190" y="{base-65*unit:.1f}" width="220" height="{65*unit:.1f}" rx="10" fill="{GRY}" stroke="{BLK}" stroke-width="8"/>'
               + txt(300, base - 150, "65万円", 58) + txt(300, base - 60, "去年まで", 40))
    h = (65 + 9 * p) * unit
    out += grp(700, 840, pop(t, 0.35), f'<rect x="590" y="{base-h:.1f}" width="220" height="{h:.1f}" rx="10" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>'
               + txt(700, base - 150, f"{int(round(65+9*p))}万円", 58, WHT) + txt(700, base - 60, "今年から", 40, WHT))
    out += grp(500, 800, pop(t, 0.3), arrow(440, 560, 800))
    out += grp(700, 610, pop(t, t0 + 0.8) * (1 + 0.04 * math.sin(t * 9)), pill(700, 610, "+9万円", 52, 260, BLK, YEL))
    return out


def d4(t, T):
    out = head(t, "ただし", 84, "もらえるお金ではない", 86)
    t1, t2, t3 = 0.12 * T, 0.32 * T, 0.52 * T
    out += grp(215, 690, pop(t, 0.2), card(100, 610, 230, 160) + txt(215, 672, "年収", 36) + txt(215, 740, "400万", 62))
    out += grp(380, 690, pop(t, t1), txt(380, 718, "−", 90))
    out += grp(540, 690, pop(t, t1 + 0.1), f'<rect x="430" y="610" width="230" height="160" rx="20" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>'
               + txt(545, 672, "控除", 36, WHT) + txt(545, 740, "124万", 62, WHT))
    out += grp(705, 690, pop(t, t2), txt(705, 718, "＝", 80))
    out += grp(865, 690, pop(t, t2 + 0.1), card(750, 610, 230, 160) + txt(865, 672, "給与所得", 36) + txt(865, 740, "276万", 62))
    out += grp(865, 830, pop(t, t3), f'<polygon points="865,880 835,800 895,800" fill="{BLK}"/>')
    out += grp(540, 940, pop(t, t3 + 0.15), pill(540, 940, "ここから 税金の計算がつづく", 44, 700))
    return out


def d5(t, T):
    out = head(t, "源泉徴収票で", 90, "たしかめてみよう", 100)
    doc = card(250, 545, 580, 300) + f'<rect x="250" y="545" width="580" height="62" rx="20" fill="{BLU}" stroke="{BLK}" stroke-width="8"/>' + txt(540, 591, "源泉徴収票", 40, WHT)
    doc += f'<line x1="285" y1="655" x2="520" y2="655" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/><line x1="640" y1="655" x2="790" y2="655" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    hl = 0.55 + 0.45 * abs(math.sin(t * 4))
    doc += f'<rect x="272" y="690" width="536" height="74" rx="12" fill="{YEL}" stroke="{PNK}" stroke-width="7" opacity="{hl:.2f}"/>' + txt(540, 740, "給与所得控除後の金額", 40, PNK)
    doc += f'<line x1="285" y1="805" x2="520" y2="805" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/><line x1="640" y1="805" x2="790" y2="805" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    return out + grp(540, 695, pop(t, 0.2), doc) + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["年収400万円の会社員は、124万円を自動で引けます。"], cap="会社員の自動の控除", note="※給与所得控除（令和8年分）", draw=d0,
         sfx=[(0.0, "whoosh"), ("f0.45", "drop"), ("f0.45+1.0", "ding")]),
    dict(narr=["名前は、給与所得控除。", "年収に応じて、決まった式で引かれます。"], cap="式で自動的に決まる", draw=d1,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.6, "swish"), ("f0.5+0.15", "ding")]),
    dict(narr=["200万円なら74万円、600万円なら164万円。", "上限は195万円。"], cap="上限は195万円", note="※令和8年分・年収850万円超は195万円", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.08", "tick"), ("f0.28", "tick"), ("f0.48", "tick"), ("f0.68", "ding")]),
    dict(narr=["いちばん低い額は、今年から74万円。", "去年は65万円でした。"], cap="最低額は74万円に", note="※令和8・9年分・年収220万円までの人", draw=d3,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.4", "drop"), ("f0.4+0.8", "ding")]),
    dict(narr=["ただし、もらえるお金ではありません。", "税金を計算する前に、引くだけ。"], cap="税の計算の途中で引く", draw=d4,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.12", "pop"), ("f0.32", "pop"), ("f0.52", "tick")]),
    dict(narr=["源泉徴収票で、たしかめよう。", "フォローして、学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v075_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v075_kyuyokojo.mp4")
