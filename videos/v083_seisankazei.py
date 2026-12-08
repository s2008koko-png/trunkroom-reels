"""#083 相続時精算課税 — 原則60歳以上の父母・祖父母から18歳以上の子・孫への贈与でえらべる制度（年齢は贈与の年の1月1日時点）・基礎控除 年110万円＋特別控除 累計2,500万円まで贈与税なし・こえた分は一律20%・贈与者が亡くなったとき贈与時の価額を相続財産に加算して相続税を計算（令和6年以後の贈与は年110万円の基礎控除を引いた残額）・一度えらぶとその贈与者からの贈与は暦年課税に変更できない・届出書は最初の贈与の翌年2月1日〜3月15日。
Sources (fetched 2026-12-08):
国税庁 No.4103 相続時精算課税の選択（令和8年4月1日現在法令等）
  https://www.nta.go.jp/taxes/shiraberu/taxanswer/sozoku/4103.htm
国税庁 参考 相続時精算課税制度のあらまし
  https://www.nta.go.jp/taxes/shiraberu/taxanswer/sozoku/4103_sankou.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

PUR, TEA, GRY = "#8E5BEF", "#12A5A5", "#BBBBBB"


def young(x, y):
    """Original 130x140 younger adult face."""
    return (f'<circle cx="{x+65}" cy="{y+78}" r="60" fill="#FFD9B0" stroke="{BLK}" stroke-width="7"/>'
            f'<path d="M{x+6} {y+72} Q{x+8} {y+6} {x+65} {y+8} Q{x+122} {y+6} {x+124} {y+72} Q{x+100} {y+30} {x+50} {y+40} Q{x+24} {y+46} {x+6} {y+72} Z" fill="#6B3F1D"/>'
            f'<circle cx="{x+45}" cy="{y+84}" r="6" fill="{BLK}"/><circle cx="{x+85}" cy="{y+84}" r="6" fill="{BLK}"/>'
            f'<path d="M{x+44} {y+106} Q{x+65} {y+124} {x+86} {y+106}" fill="none" stroke="{BLK}" stroke-width="6" stroke-linecap="round"/>')


def bag(cx, cy, lab):
    """Original money sack ~150px."""
    return (f'<path d="M{cx-28} {cy-58} Q{cx} {cy-44} {cx+28} {cy-58} L{cx+18} {cy-36} Q{cx+82} {cy+10} {cx+62} {cy+58} Q{cx} {cy+82} {cx-62} {cy+58} Q{cx-82} {cy+10} {cx-18} {cy-36} Z" fill="{GLD}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
            + txt(cx, cy + 34, lab, 32))


def d0(t, T):
    out = head(t, "親から2,500万円もらっても", 70, "贈与税がかからない制度", 80)
    out += grp(175, 670, pop(t, 0.15), icon("old", 110, 590)) + grp(175, 790, pop(t, 0.25), pill(175, 790, "親", 42, 130))
    out += grp(905, 670, pop(t, 0.3), young(840, 590)) + grp(905, 790, pop(t, 0.4), pill(905, 790, "子", 42, 130))
    out += monster(540, 850, PUR, t, 0.58 * pop(t, 0.35), chomp=False)
    out += grp(540, 968, pop(t, 0.5), pill(540, 968, "贈与税", 34, 190))
    for k in range(3):
        ph = (t * 0.8 + k * 0.33) % 1
        out += grp(640 + k * 26, 740 - k * 34 - 16 * ph, pop(t, 0.6) * (0.7 + 0.2 * k), txt(640 + k * 26, 750 - k * 34 - 16 * ph, "z", 46, BLK), op=1 - 0.5 * ph)
    p = clamp((t - 0.35 * T) / 1.3)
    e = p * p * (3 - 2 * p)
    bx, by = 300 + 425 * e, 640 - 70 * math.sin(math.pi * e)
    out += grp(bx, by, pop(t, 0.2), bag(bx, by, "2,500万"), rot=8 * math.sin(t * 6))
    return out


def d1(t, T):
    out = head(t, "使えるのは", 84, "60歳以上→18歳以上", 96)
    a = card(100, 570, 360, 320) + icon("old", 215, 595) + txt(280, 800, "父母・祖父母", 46) + txt(280, 864, "60歳以上", 52, PNK)
    b = card(620, 570, 360, 320) + young(735, 595) + txt(800, 800, "子・孫", 46) + txt(800, 864, "18歳以上", 52, PNK)
    out += grp(280, 730, pop(t, 0.15), a) + grp(800, 730, pop(t, 0.4 * T), b)
    ar = f'<polygon points="478,700 560,700 560,670 604,730 560,790 560,760 478,760" fill="{PNK}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
    out += grp(540, 730, pop(t, 0.4 * T - 0.25) * (1 + 0.07 * math.sin(t * 9)), ar)
    if t > 0.4 * T + 0.3:
        ph = ((t - 0.4 * T - 0.3) * 0.9) % 1
        out += f'<g opacity="{math.sin(math.pi * ph):.2f}">' + coin(400 + 290 * ph, 955 - 40 * math.sin(math.pi * ph), 34) + '</g>'
    return out


def tank(x, y, w, h, fill_p, l1, l2, s2):
    fh = (h - 12) * fill_p
    g = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    if fh > 2:
        g += f'<rect x="{x+6}" y="{y+h-6-fh:.1f}" width="{w-12}" height="{fh:.1f}" rx="12" fill="{GLD}"/>'
    return g + txt(x + w / 2, y + h / 2 - 10, l1, 40) + txt(x + w / 2, y + h / 2 + s2, l2, s2)


def d2(t, T):
    out = head(t, "毎年110万円と", 84, "合計2,500万円まで", 100)
    out += grp(215, 830, pop(t, 0.15), tank(100, 720, 230, 220, prog(t, 0.3, 0.7), "毎年", "110万円", 50))
    out += grp(215, 655, pop(t, 0.3), pill(215, 655, "基礎控除", 36, 210))
    out += grp(525, 760, pop(t, 0.25 * T), tank(360, 580, 330, 360, prog(t, 0.25 * T + 0.2, 1.1), "合計", "2,500万円", 60))
    out += grp(525, 975, pop(t, 0.25 * T + 0.2), txt(525, 988, "贈与税ゼロ", 44, PNK))
    t0 = 0.62 * T
    out += monster(850, 740, PUR, t, 0.6 * pop(t, t0))
    out += grp(850, 900, pop(t, t0 + 0.25), pill(850, 900, "こえたら20%", 38, 270, PNK))
    if t > t0 + 0.3:
        ph = ((t - t0 - 0.3) * 1.2) % 1
        out += f'<g opacity="{1 - ph * 0.6:.2f}">' + coin(700 + 110 * ph, 600 + 110 * ph * ph, 26) + '</g>'
    return out


def d3(t, T):
    out = head(t, "ただし相続のとき", 84, "足して計算し直す", 104)
    out += grp(290, 650, pop(t, 0.15), f'<rect x="110" y="580" width="360" height="140" rx="14" fill="{BLU}" stroke="{BLK}" stroke-width="8"/>' + txt(290, 670, "相続財産", 56, WHT))
    t0 = 0.3 * T
    if t > t0:
        p = prog(t, t0, 0.6)
        x = 990 - 520 * p
        out += f'<g opacity="{clamp(p * 4):.2f}"><rect x="{x:.1f}" y="580" width="330" height="140" rx="14" fill="{GLD}" stroke="{BLK}" stroke-width="8"/>' + txt(x + 185, 670, "もらった分", 50) + '</g>'
    out += grp(470, 650, pop(t, t0 + 0.55, 0.3), f'<circle cx="470" cy="650" r="38" fill="{PNK}" stroke="{BLK}" stroke-width="7"/>' + txt(470, 672, "＋", 56, WHT))
    t1 = 0.55 * T
    out += grp(455, 765, pop(t, t1, 0.3), f'<polygon points="425,735 485,735 485,765 510,765 455,810 400,765 425,765" fill="{BLK}"/>')
    out += monster(310, 900, TEA, t, 0.5 * pop(t, t1 + 0.2))
    out += grp(680, 890, pop(t, t1 + 0.4) * (1 + 0.03 * math.sin(t * 7)), txt(680, 912, "相続税を計算", 62, PNK))
    return out


def d4(t, T):
    out = head(t, "しかも一度えらぶと", 84, "もとに戻れない", 120)
    out += f'<path d="M540 985 L290 770 M540 985 L790 770" fill="none" stroke="#555" stroke-width="46" stroke-linecap="round"/>'
    out += f'<path d="M540 985 L290 770 M540 985 L790 770" fill="none" stroke="{WHT}" stroke-width="6" stroke-dasharray="22 20"/>'
    out += grp(290, 650, pop(t, 0.15), card(110, 580, 360, 150, txt(290, 678, "暦年課税", 64)))
    hi = t > 0.3 * T + 0.9
    r = f'<rect x="610" y="580" width="360" height="150" rx="20" fill="{PNK if hi else WHT}" stroke="{BLK}" stroke-width="8"/>' + txt(790, 678, "精算課税", 64, WHT if hi else BLK)
    out += grp(790, 650, pop(t, 0.3), r)
    p = prog(t, 0.3 * T, 0.9)
    out += grp(540 + 220 * p, 960 - 165 * p, pop(t, 0.5), coin(540 + 220 * p, 960 - 165 * p - 10 * abs(math.sin(t * 8)) * (1 if p < 1 else 0.4), 40))
    t1 = 0.6 * T
    lock = (f'<path d="M262 842 V812 Q262 778 296 778 Q330 778 330 812 V842" fill="none" stroke="{BLK}" stroke-width="16" stroke-linecap="round"/>'
            f'<rect x="236" y="838" width="120" height="96" rx="16" fill="{GLD}" stroke="{BLK}" stroke-width="8"/>'
            f'<circle cx="296" cy="878" r="13" fill="{BLK}"/><rect x="290" y="880" width="12" height="30" rx="5" fill="{BLK}"/>')
    sh = 5 * math.sin(t * 40) * (1 - clamp((t - t1 - 0.3) / 0.4)) if t > t1 + 0.3 else 0
    out += grp(296 + sh, 860, pop(t, t1), f'<g transform="translate({sh:.1f},0)">' + lock + '</g>')
    return out


def d5(t, T):
    out = head(t, "えらぶ前に", 84, "しくみを知ろう", 120)
    doc = card(360, 545, 330, 300) + f'<rect x="360" y="545" width="330" height="66" rx="20" fill="{BLK}"/>' + txt(525, 592, "贈与のルール", 38, WHT)
    for k in range(4):
        doc += f'<line x1="400" y1="{655+k*48}" x2="{650 if k % 2 == 0 else 590}" y2="{655+k*48}" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>'
    out += grp(525, 695, pop(t, 0.15), doc)
    mx, my = 610 + 70 * math.cos(t * 2.2), 735 + 40 * math.sin(t * 2.2)
    mg = (f'<line x1="{mx+50:.1f}" y1="{my+50:.1f}" x2="{mx+112:.1f}" y2="{my+112:.1f}" stroke="{BLK}" stroke-width="24" stroke-linecap="round"/>'
          f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="66" fill="{WHT}" fill-opacity="0.55" stroke="{BLK}" stroke-width="12"/>'
          f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="52" fill="none" stroke="{PNK}" stroke-width="7"/>')
    out += grp(mx, my, pop(t, 0.35), mg)
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["親から2500万円もらっても、贈与税がかからない。", "そんな制度があります。"], cap="相続時精算課税という制度", csize=58, note="※この制度をえらんだ場合・相続のときに精算", draw=d0,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.3, "pop"), ("f0.35", "swish"), ("f0.35+1.3", "ding")]),
    dict(narr=["使えるのは、60歳以上の親や祖父母から、18歳以上の子や孫へ。"], cap="父母・祖父母から子・孫へ", csize=58, note="※年齢は贈与の年の1月1日時点", draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.4", "pop"), ("f0.4+0.3", "tick")]),
    dict(narr=["ねんに110万円と、合計2500万円までは、贈与税ゼロ。", "こえた分は、20パーセント。"], cap="こえた分は一律20%", draw=d2,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.25", "pop"), ("f0.25+1.2", "ding"), ("f0.62", "pop"), ("f0.62+0.4", "chomp")]),
    dict(narr=["ただし、親が亡くなると、もらった分も足して、相続税を計算します。"], cap="相続のときに精算する", note="※年110万円までの分は足しません（令和6年〜）", draw=d3,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.3", "swish"), ("f0.3+0.55", "pop"), ("f0.55+0.2", "chomp")]),
    dict(narr=["しかも、一度えらぶと、ふつうの贈与税の計算には、戻れません。"], cap="暦年課税には戻れない", note="※届出書は贈与の翌年2/1〜3/15に税務署へ", draw=d4,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.3, "pop"), ("f0.3", "swish"), ("f0.6", "drop")]),
    dict(narr=["えらぶ前に、しくみを知っておこう。", "フォローして、学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.35, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v083_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v083_seisankazei.mp4")
