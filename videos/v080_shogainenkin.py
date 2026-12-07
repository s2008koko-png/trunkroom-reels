"""#080 障害年金 — 病気やけがで生活や仕事が制限されたら現役世代も受け取れる年金・障害基礎年金（令和8年度：2級 年847,300円／1級 年1,059,125円・子の加算あり）・初診日に厚生年金なら障害厚生年金が上乗せ／3級も対象・初診日と保険料納付要件（3分の2以上 または 直近1年に未納なし）・請求しないと受け取れない・等級は身体障害者手帳とは別。
Sources (fetched 2026-12-07):
日本年金機構 障害年金（現役世代の方も含めて受け取ることができる年金・障害基礎年金と障害厚生年金・3級・障害手当金）
  https://www.nenkin.go.jp/service/jukyu/seido/shougainenkin/jukyu-yoken/20150401-01.html
日本年金機構 障害基礎年金の受給要件・請求時期・年金額（更新日2026年4月1日・令和8年4月分からの年金額・子の加算額・受給要件・20歳前の初診日は納付要件不要）
  https://www.nenkin.go.jp/service/jukyu/seido/shougainenkin/jukyu-yoken/20150514.html
日本年金機構 障害年金ガイド 令和8年度版（初診日・障害認定日・保険料納付要件・請求手続き・請求先・身体障害者手帳の等級とは異なる）
  https://www.nenkin.go.jp/service/pamphlet/kyufu.files/LK03-2.pdf"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#BBBBBB"


def worker(x, y):
    """Original 130x140 working-age person with a small plaster on the cheek."""
    return (f'<circle cx="{x+65}" cy="{y+78}" r="60" fill="#FFD9B0" stroke="{BLK}" stroke-width="7"/>'
            f'<path d="M{x+6} {y+70} Q{x+10} {y+8} {x+65} {y+10} Q{x+120} {y+8} {x+124} {y+70} Q{x+90} {y+34} {x+6} {y+70} Z" fill="{BLK}"/>'
            f'<circle cx="{x+45}" cy="{y+84}" r="6" fill="{BLK}"/><circle cx="{x+85}" cy="{y+84}" r="6" fill="{BLK}"/>'
            f'<path d="M{x+46} {y+110} Q{x+65} {y+122} {x+84} {y+110}" fill="none" stroke="{BLK}" stroke-width="6" stroke-linecap="round"/>'
            f'<g transform="rotate(-25 {x+98} {y+104})"><rect x="{x+82}" y="{y+96}" width="32" height="16" rx="6" fill="{WHT}" stroke="{BLK}" stroke-width="4"/></g>')


def office(x, y, sign):
    """Original office building 300x330 with a sign."""
    g = f'<rect x="{x}" y="{y+60}" width="300" height="270" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    g += f'<rect x="{x-14}" y="{y}" width="328" height="74" rx="12" fill="{BLU}" stroke="{BLK}" stroke-width="8"/>' + txt(x + 150, y + 52, sign, 42, WHT)
    for r in range(2):
        for c in range(3):
            g += f'<rect x="{x+34+c*86}" y="{y+100+r*76}" width="58" height="50" fill="{YEL}" stroke="{BLK}" stroke-width="5"/>'
    g += f'<rect x="{x+115}" y="{y+250}" width="70" height="80" fill="{BLK}"/>'
    return g


def check(cx, cy, s=1.0, col=WHT):
    return f'<path d="M{cx-26*s:.1f} {cy:.1f} L{cx-6*s:.1f} {cy+22*s:.1f} L{cx+30*s:.1f} {cy-24*s:.1f}" fill="none" stroke="{col}" stroke-width="{12*s:.0f}" stroke-linecap="round" stroke-linejoin="round"/>'


def d0(t, T):
    out = head(t, "年金は老後だけじゃない", 80, "現役世代ももらえる", 98)
    for k, (ic, lab, x) in enumerate(((icon("old", 245, 610), "老後", 100), (worker(705, 610), "現役世代", 560))):
        hi = k == 1 and t > 0.5 * T
        c = f'<rect x="{x}" y="580" width="420" height="300" rx="20" fill="{WHT}" stroke="{PNK if hi else BLK}" stroke-width="{12 if hi else 8}"/>' + ic + txt(x + 210, 846, lab, 62, PNK if hi else BLK)
        out += grp(x + 210, 730, pop(t, 0.15 + k * 0.25), c)
    for k, (cx, t0) in enumerate(((455, 0.25 * T), (915, 0.5 * T))):
        p = prog(t, t0, 0.5)
        if t > t0:
            out += coin(cx, 510 + 140 * p + (-10 * abs(math.sin((t - t0) * 6)) if p >= 1 else 0), 44)
    return out


def d1(t, T):
    out = head(t, "障害基礎年金は", 84, "2級で年847,300円", 96)
    rows = [("2級", 600, BLU, "年847,300円", 0.1 * T), ("1級", 750, PNK, "年1,059,125円", 0.5 * T)]
    for k, (lab, w, col, val, t0) in enumerate(rows):
        y = 560 + k * 165
        out += grp(200, y + 30, pop(t, t0, 0.3), pill(200, y + 30, lab, 46, 160, col))
        out += grp(560, y + 30, pop(t, t0 + 0.6, 0.3), txt(310, y + 50, val, 60, BLK, "start"))
        out += hbar(130, y + 78, w * prog(t, t0 + 0.15, 0.6), col)
    out += grp(540, 945, pop(t, 0.8 * T), pill(540, 945, "子どもがいると加算あり", 42, 600))
    return out


def d2(t, T):
    out = head(t, "会社員などは", 84, "上乗せがある", 120)
    out += grp(370, 865, pop(t, 0.15), f'<rect x="110" y="800" width="520" height="130" rx="14" fill="{BLU}" stroke="{BLK}" stroke-width="8"/>' + txt(370, 884, "障害基礎年金", 54, WHT))
    t0 = 0.3 * T
    p = clamp((t - t0) / 0.45)
    if t > t0:
        yy = 520 + (660 - 520) * (p ** 2) - (18 * math.sin((t - t0 - 0.45) * 14) * math.exp(-(t - t0 - 0.45) * 6) if p >= 1 else 0)
        out += f'<rect x="110" y="{yy:.1f}" width="520" height="130" rx="14" fill="{GRN}" stroke="{BLK}" stroke-width="8"/>' + txt(370, yy + 84, "障害厚生年金", 54, WHT)
    out += grp(370, 965, pop(t, 0.3 * T + 0.5, 0.3), txt(370, 982, "1級・2級", 46))
    c3 = card(680, 640, 290, 290) + f'<rect x="700" y="665" width="250" height="110" rx="14" fill="{GRN}" stroke="{BLK}" stroke-width="7"/>' + txt(825, 738, "厚生年金", 46, WHT) + txt(825, 850, "3級も", 62, PNK) + txt(825, 908, "対象", 46)
    out += grp(825, 785, pop(t, 0.65 * T), c3)
    return out


def d3(t, T):
    out = head(t, "カギは「初診日」", 90, "はじめて受診した日", 96)
    cal = card(110, 560, 330, 350) + f'<rect x="110" y="560" width="330" height="76" rx="20" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>' + txt(275, 615, "初診日", 46, WHT)
    for r in range(3):
        for c in range(4):
            cal += f'<rect x="{140+c*70}" y="{662+r*76}" width="54" height="54" rx="8" fill="{YEL if (r, c) != (1, 2) else PNK}" stroke="{BLK}" stroke-width="5"/>'
    out += grp(275, 735, pop(t, 0.15), cal)
    rr = 44 + 8 * math.sin(t * 8)
    out += grp(307, 765, pop(t, 0.5), f'<circle cx="307" cy="765" r="{rr:.1f}" fill="none" stroke="{PNK}" stroke-width="9"/>')
    t0 = 0.5 * T
    out += grp(730, 590, pop(t, t0, 0.3), pill(730, 590, "その前の保険料", 42, 420))
    for j in range(6):
        x, y = 560 + (j % 3) * 120, 660 + (j // 3) * 120
        tj = t0 + 0.2 + j * 0.15
        on = t > tj + 0.1
        b = f'<rect x="{x}" y="{y}" width="100" height="100" rx="14" fill="{GRN if on else WHT}" stroke="{BLK}" stroke-width="7"/>' + (check(x + 50, y + 52) if on else "")
        out += grp(x + 50, y + 50, pop(t, tj, 0.25), b)
    out += grp(730, 950, pop(t, t0 + 1.2, 0.3), txt(730, 966, "納めていること", 46, BLK))
    return out


def d4(t, T):
    out = head(t, "ただし自動では", 84, "もらえない", 130)
    out += grp(800, 740, pop(t, 0.15), office(650, 580, "年金事務所"))
    p = prog(t, 0.4 * T, 0.9)
    x = 130 + 270 * p
    doc = card(x, 640, 200, 250) + f'<rect x="{x}" y="640" width="200" height="56" rx="20" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>' + txt(x + 100, 682, "請求書", 36, WHT)
    for k in range(3):
        doc += f'<line x1="{x+30}" y1="{735+k*45}" x2="{x+170}" y2="{735+k*45}" stroke="{BLK}" stroke-width="9" stroke-linecap="round"/>'
    out += grp(x + 100, 765, pop(t, 0.3), doc, rot=-6 * (1 - p))
    out += grp(370, 960, pop(t, 0.4 * T + 0.9), pill(370, 960, "自分で請求する", 44, 440, PNK))
    return out


def d5(t, T):
    out = head(t, "もしものときは", 84, "年金事務所に相談", 104)
    out += grp(330, 700, 0.72 * pop(t, 0.15), office(180, 535, "年金事務所"))
    bub = (f'<path d="M590 570 H850 Q880 570 880 600 V730 Q880 760 850 760 H660 L600 810 L615 760 H590 Q560 760 560 730 V600 Q560 570 590 570 Z" fill="{WHT}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
           + txt(720, 700, "相談", 96, PNK))
    out += grp(720, 665, pop(t, 0.4) * (1 + 0.05 * math.sin(t * 7)), bub)
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["年金は、老後だけじゃない。", "病気やケガで仕事などが制限されたら、現役世代も、もらえます。"], cap="障害年金という制度", draw=d0,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.4, "pop"), ("f0.25+0.4", "tick"), ("f0.5+0.4", "ding")]),
    dict(narr=["障害基礎年金は、2級で、ねんに約85万円。", "1級は約106万円。"], cap="1級は年1,059,125円", note="※令和8年度・昭和31年4月2日以後生まれの額", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.1", "tick"), ("f0.5", "tick"), ("f0.8", "pop")]),
    dict(narr=["厚生年金の人は、上乗せがあります。", "軽めの3級も対象です。"], cap="厚生年金なら3級も対象", note="※初診日に厚生年金に加入していた場合", draw=d2,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.3", "drop"), ("f0.65", "pop")]),
    dict(narr=["カギは、はじめて病院にかかった初診日。", "保険料を納めていることが条件です。"], cap="初診日と保険料がカギ", note="※20歳前（加入前）の初診日は納付要件なし", draw=d3,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.5, "pop")] + [(f"f0.5+{0.3+0.15*j:.2f}", "tick") for j in range(6)]),
    dict(narr=["ただし、自動ではもらえません。", "年金事務所などに請求が必要です。"], cap="請求しないともらえない", note="※等級は身体障害者手帳とは別の基準", draw=d4,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.4", "swish"), ("f0.4+0.9", "ding")]),
    dict(narr=["もしものときは、年金事務所に相談を。", "フォローして、学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.4, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v080_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v080_shogainenkin.mp4")
