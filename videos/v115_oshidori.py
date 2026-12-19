"""#115 夫婦の間で居住用の不動産を贈与したときの配偶者控除（贈与税）
婚姻期間20年以上の夫婦の間で、居住用不動産 または 居住用不動産を取得するための金銭の贈与：
  基礎控除110万円のほかに最高2,000万円まで控除（配偶者控除）。→ その年の贈与がこれだけなら2,110万円まで贈与税0円。
要件：①婚姻期間が20年を過ぎた後の贈与 ②居住用不動産（専ら居住用の国内の土地・借地権・家屋）またはその取得資金
  ③贈与を受けた年の翌年3月15日までに、もらった人が実際に住み、その後も引き続き住む見込み。
同じ配偶者からの贈与については一生に一度だけ。適用には一定の書類を付けて贈与税の申告が必要。
Sources (fetched 2026-12-19; 令和8年4月1日現在法令等):
国税庁 No.4452 夫婦の間で居住用の不動産を贈与したときの配偶者控除
  https://www.nta.go.jp/taxes/shiraberu/taxanswer/zoyo/4452.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#C9CDD2"
SKIN = "#FFD9B0"


def ring(cx, cy, r=70, col=GLD):
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="none" stroke="{BLK}" stroke-width="30"/>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="none" stroke="{col}" stroke-width="16"/>')


def home(cx, cy, s=1.0, ribbon=False, rot=0.0):
    g = (f'<rect x="{cx-110}" y="{cy-30}" width="220" height="160" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
         f'<polygon points="{cx-140},{cy-26} {cx},{cy-140} {cx+140},{cy-26}" fill="{BLU}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<rect x="{cx-28}" y="{cy+40}" width="56" height="90" fill="{BLK}"/>'
         f'<rect x="{cx+46}" y="{cy+10}" width="44" height="44" fill="{YEL}" stroke="{BLK}" stroke-width="6"/>')
    if ribbon:
        g += (f'<rect x="{cx-110}" y="{cy+62}" width="220" height="26" fill="{PNK}" stroke="{BLK}" stroke-width="5"/>'
              f'<ellipse cx="{cx-24}" cy="{cy+75}" rx="26" ry="18" fill="{PNK}" stroke="{BLK}" stroke-width="5"/>'
              f'<ellipse cx="{cx+24}" cy="{cy+75}" rx="26" ry="18" fill="{PNK}" stroke="{BLK}" stroke-width="5"/>'
              f'<circle cx="{cx}" cy="{cy+75}" r="12" fill="{PNK2}" stroke="{BLK}" stroke-width="5"/>')
    return grp(cx, cy, s, g, rot=rot)


def person(cx, cy, col, s=1.0):
    g = (f'<path d="M{cx-64} {cy+95} Q{cx-64} {cy-12} {cx} {cy-16} Q{cx+64} {cy-12} {cx+64} {cy+95} Z" fill="{col}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
         f'<circle cx="{cx}" cy="{cy-62}" r="42" fill="{SKIN}" stroke="{BLK}" stroke-width="7"/>'
         f'<circle cx="{cx-14}" cy="{cy-66}" r="5" fill="{BLK}"/><circle cx="{cx+14}" cy="{cy-66}" r="5" fill="{BLK}"/>'
         f'<path d="M{cx-12} {cy-48} Q{cx} {cy-40} {cx+12} {cy-48}" fill="none" stroke="{BLK}" stroke-width="5" stroke-linecap="round"/>')
    return grp(cx, cy, s, g)


def office(cx, cy, s=1.0):
    g = (f'<polygon points="{cx-120},{cy-50} {cx},{cy-120} {cx+120},{cy-50}" fill="{BLU}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<rect x="{cx-105}" y="{cy-50}" width="210" height="150" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>')
    for dx in (-70, -24, 22, 68):
        g += f'<rect x="{cx+dx-9}" y="{cy-30}" width="18" height="110" fill="{BLK}" opacity="0.8"/>'
    g += f'<rect x="{cx-125}" y="{cy+92}" width="250" height="24" rx="6" fill="{BLK}"/>'
    return grp(cx, cy, s, g)


def d0(t, T):
    out = head(t, "結婚20年以上の夫婦", 92, "家の贈与 2,110万円まで0円", 68)
    sw = 6 * math.sin(t * 3)
    out += grp(250, 690, pop(t, 0.15), ring(205 - sw, 690) + ring(295 + sw, 690, col=PNK))
    t0 = 0.3 * T
    p = prog(t, t0, 1.2)
    out += grp(250, 870, pop(t, 0.25), txt(250, 900, f"{int(round(1 + 19 * p))}年", 110, PNK if p >= 1 else BLK))
    out += home(720, 740 - 10 * abs(math.sin(t * 4)), 1.15 * pop(t, t0 + 1.2), ribbon=True)
    out += grp(720, 950, pop(t, t0 + 1.6) * (1 + 0.04 * math.sin(t * 8)), pill(720, 950, "贈与税 0円", 54, 380, PNK))
    return out


def d1(t, T):
    out = head(t, "ふつうの110万円に", 96, "＋2,000万円", 140)
    x, y, h = 130, 700, 120
    out += f'<rect x="{x}" y="{y}" width="820" height="{h}" rx="12" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    out += hbar(x, y, 70 * prog(t, 0.2, 0.4), BLU, h)
    t0 = 0.5 * T
    p = prog(t, t0, 1.0)
    out += hbar(x + 70, y, 750 * p, PNK, h)
    out += grp(200, 640, pop(t, 0.5), txt(130, 655, "110万円（だれでも）", 42, BLK, "start"))
    out += grp(575, 760, pop(t, t0 + 0.9), txt(575, 782, "＋2,000万円", 70, WHT))
    out += grp(540, 920, pop(t, t0 + 1.2) * (1 + 0.03 * math.sin(t * 8)), pill(540, 920, "合計 2,110万円まで引ける", 46, 660, BLK, YEL))
    return out


def d2(t, T):
    out = head(t, "対象は", 90, "住むための家・土地", 100)
    for k in range(3):
        x = 100 + k * 300
        tk = 0.15 * T + k * 0.27 * T
        if k == 0:
            inner = home(x + 130, 700, 0.62) + txt(x + 130, 880, "家", 64)
        elif k == 1:
            inner = (f'<polygon points="{x+40},{780} {x+100},{650} {x+230},{650} {x+200},{780}" fill="{GRN}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
                     f'<line x1="{x+135}" y1="715" x2="{x+135}" y2="660" stroke="{BLK}" stroke-width="7"/>'
                     f'<polygon points="{x+135},{660} {x+180},{675} {x+135},{692}" fill="{RED}" stroke="{BLK}" stroke-width="5"/>'
                     + txt(x + 130, 880, "土地", 64))
        else:
            b = 8 * abs(math.sin(t * 6))
            inner = coin(x + 90, 690 - b, 40) + coin(x + 170, 720 + b / 2, 40) + coin(x + 125, 760, 40) + txt(x + 130, 880, "買うお金", 52)
        out += grp(x + 130, 750, pop(t, tk), card(x, 580, 260, 340, inner))
    return out


def d3(t, T):
    out = head(t, "条件は", 90, "もらった家に住む", 110)
    out += home(760, 760, 1.25 * pop(t, 0.15))
    t0 = 0.3 * T
    p = prog(t, t0, 1.4)
    if p < 0.97:
        out += person(180 + 520 * p, 800 - 16 * abs(math.sin(t * 9)), GRN, 0.8 * pop(t, 0.2) * (1 - 0.4 * clamp((p - 0.8) / 0.17)))
    cal = (f'<rect x="110" y="560" width="330" height="170" rx="16" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
           f'<rect x="110" y="560" width="330" height="56" rx="16" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>'
           + txt(275, 603, "次の年の", 38, WHT) + txt(275, 700, "3月15日まで", 54, BLK))
    out += grp(275, 645, pop(t, 0.3), cal)
    on = t > t0 + 1.4
    if on:
        out += f'<rect x="806" y="770" width="44" height="44" fill="{GLD}" opacity="{0.6+0.4*math.sin(t*8):.2f}"/>'
    out += grp(330, 930, pop(t, t0 + 1.5) * (1 + 0.04 * math.sin(t * 8)), pill(330, 930, "その後も住む", 48, 380, BLK, YEL))
    return out


def d4(t, T):
    out = head(t, "ただし", 90, "一生に1回・申告が必要", 84)
    tk = (f'<rect x="110" y="580" width="400" height="170" rx="18" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
          f'<line x1="400" y1="584" x2="400" y2="746" stroke="{BLK}" stroke-width="6" stroke-dasharray="14 12"/>'
          + txt(255, 655, "家の贈与の", 44, BLK) + txt(255, 715, "特例", 52, PNK) + txt(455, 698, "1", 90, PNK))
    out += grp(310, 665, pop(t, 0.15), tk, rot=-3)
    t0 = 0.25 * T
    s = pop(t, t0, 0.3)
    st = (f'<circle cx="300" cy="880" r="86" fill="{WHT}" stroke="{RED}" stroke-width="12"/>' + txt(300, 898, "1回だけ", 44, RED))
    out += grp(300, 880, s * (1 + 0.5 * (1 - clamp((t - t0) / 0.3))), st, rot=-14)
    out += office(830, 720, 0.85 * pop(t, 0.5 * T))
    t1 = 0.6 * T
    p = prog(t, t1, 0.8)
    if 0 < p < 1:
        x, y = 560 + 230 * p, 760 - 90 * math.sin(math.pi * p)
        out += grp(x, y, 1 - 0.4 * p, f'<rect x="{x-45}" y="{y-58}" width="90" height="116" rx="8" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
                   f'<rect x="{x-32}" y="{y-44}" width="64" height="22" rx="4" fill="{PNK}"/>'
                   f'<line x1="{x-28}" y1="{y}" x2="{x+28}" y2="{y}" stroke="{BLK}" stroke-width="6" opacity="0.4"/>'
                   f'<line x1="{x-28}" y1="{y+26}" x2="{x+28}" y2="{y+26}" stroke="{BLK}" stroke-width="6" opacity="0.4"/>', rot=-8 * p)
    out += grp(760, 930, pop(t, t1 + 0.8) * (1 + 0.04 * math.sin(t * 8)), pill(760, 930, "贈与税の申告", 46, 380, PNK))
    return out


def d5(t, T):
    out = head(t, "長い夫婦には", 100, "家の贈与の特例", 116)
    sw = 6 * math.sin(t * 3)
    out += grp(270, 700, 0.9 * pop(t, 0.2), ring(225 - sw, 700) + ring(315 + sw, 700, col=PNK))
    out += home(770, 700 - 14 * abs(math.sin(t * 5)), 0.9 * pop(t, 0.3), ribbon=True)
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["結婚20年以上の夫婦は、家の贈与が、2110万円まで贈与税ゼロ円。"], cap="夫婦の家の贈与の特例", note="※その年にほかの贈与がない場合", draw=d0,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.3", "drop"), ("f0.3+1.2", "pop"), ("f0.3+1.6", "ding")]),
    dict(narr=["ふつうの贈与は、ねん110万円まで。", "この特例で、さらに2000万円引けます。"], cap="110万円＋2,000万円", draw=d1,
         sfx=[(0.0, "whoosh"), (0.2, "tick"), ("f0.5", "drop"), ("f0.5+1.2", "ding")]),
    dict(narr=["対象は、住むための家や土地。", "家を買うお金でも使えます。"], cap="家を買うお金でもOK", note="※国内の居住用不動産", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.15", "pop"), ("f0.42", "pop"), ("f0.69", "pop")]),
    dict(narr=["もらった人が、次の年の3月15日までに住むことが条件。"], cap="翌年3月15日までに住む", draw=d3,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.3", "swish"), ("f0.3+1.4", "ding")]),
    dict(narr=["ただし、同じ相手からは一生に1回。", "ゼロ円でも、申告が必要です。"], cap="0円でも申告が必要", draw=d4,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.25", "chomp"), ("f0.6", "swish"), ("f0.6+0.8", "pop")]),
    dict(narr=["夫婦には、家の贈与の特例がある。", "フォローして、お金のしくみを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.3, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v115_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v115_oshidori.mp4")
