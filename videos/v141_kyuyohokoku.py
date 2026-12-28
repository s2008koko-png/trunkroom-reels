"""#141 給与支払報告書（会社が1月31日までに市区町村へ出す・住民税のもと）
国税庁 No.7411「給与所得の源泉徴収票」の提出範囲と提出枚数等（令和8年4月1日現在法令等）:
・給与等の支払者は、その年の翌年の1月1日現在において給与等の支給を受けているすべての受給者の給与支払報告書を、
  受給者のその年の翌年の1月1日現在の住所地の市区町村へ、その年の翌年の1月31日までに提出しなければならない。
総務省「外国人の方の個人住民税について」:
・住民税は、1月1日時点で住所があり一定額以上の給料などをもらっている人が、住んでいる市区町村に支払う税金。
・支払うべき額は、前の年の1月1日から12月31日までにもらった給料などで決まる。
・会社が、あらかじめ、給料から住民税を差し引き、市区町村役場に支払う。
Sources (fetched 2026-12-28 JST):
国税庁 No.7411 https://www.nta.go.jp/taxes/shiraberu/taxanswer/hotei/7411.htm
総務省 外国人の方の個人住民税について https://www.soumu.go.jp/main_sosiki/jichi_zeisei/czaisei/czaisei_seido/individual-inhabitant-tax.html"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#D8D8D8"
SKIN = "#FFD9B0"


def company(x, y):
    """Office tower, 220 wide x 250 tall."""
    g = f'<rect x="{x}" y="{y}" width="220" height="250" rx="10" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    for r in range(3):
        for c in range(3):
            g += f'<rect x="{x+26+c*62}" y="{y+24+r*56}" width="44" height="36" fill="{BLU}" stroke="{BLK}" stroke-width="5"/>'
    return g + f'<rect x="{x+86}" y="{y+196}" width="48" height="54" fill="{BLK}"/>'


def hall(x, y):
    """Town hall with a flag, 260 wide x 250 tall."""
    g = f'<line x1="{x+130}" y1="{y+10}" x2="{x+130}" y2="{y-50}" stroke="{BLK}" stroke-width="7"/>'
    g += f'<polygon points="{x+130},{y-50} {x+180},{y-36} {x+130},{y-22}" fill="{PNK}" stroke="{BLK}" stroke-width="5" stroke-linejoin="round"/>'
    g += f'<rect x="{x}" y="{y+80}" width="260" height="170" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    g += f'<polygon points="{x-16},{y+84} {x+130},{y+8} {x+276},{y+84}" fill="{GRN}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
    for k in range(4):
        g += f'<rect x="{x+26+k*58}" y="{y+110}" width="30" height="140" fill="{GRY}" stroke="{BLK}" stroke-width="5"/>'
    return g


def doc(cx, cy, w=120, h=150, mark="¥"):
    g = f'<rect x="{cx-w/2:.1f}" y="{cy-h/2:.1f}" width="{w}" height="{h}" rx="10" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
    for k in range(3):
        yy = cy - h * 0.28 + k * h * 0.2
        g += f'<line x1="{cx-w*0.3:.1f}" y1="{yy:.1f}" x2="{cx+(w*0.3 if k < 2 else 0):.1f}" y2="{yy:.1f}" stroke="{BLK}" stroke-width="6" stroke-linecap="round"/>'
    return g + txt(cx + w * 0.2, cy + h * 0.4, mark, h * 0.3, PNK)


def person(cx, cy, col):
    return (f'<path d="M{cx-64} {cy+110} L{cx-64} {cy+36} Q{cx-64} {cy-10} {cx} {cy-10} Q{cx+64} {cy-10} {cx+64} {cy+36} L{cx+64} {cy+110} Z" fill="{col}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
            f'<circle cx="{cx}" cy="{cy-56}" r="44" fill="{SKIN}" stroke="{BLK}" stroke-width="8"/>'
            f'<circle cx="{cx-15}" cy="{cy-60}" r="6" fill="{BLK}"/><circle cx="{cx+15}" cy="{cy-60}" r="6" fill="{BLK}"/>'
            f'<path d="M{cx-14} {cy-40} Q{cx} {cy-28} {cx+14} {cy-40}" fill="none" stroke="{BLK}" stroke-width="5" stroke-linecap="round"/>')


def d0(t, T):
    out = head(t, "あなたの去年の給料", 80, "1月に役所へ届く", 110)
    out += grp(220, 725, pop(t, 0.1), company(110, 600) + txt(220, 915, "会社", 50))
    out += grp(840, 725, pop(t, 0.2), hall(710, 600) + txt(840, 915, "市区町村", 50))
    t1 = 0.4 * T
    p = prog(t, t1, 1.0)
    for k in range(4):
        ph = (t * 0.9 + k / 4) % 1
        out += f'<circle cx="{370 + 320 * ph:.1f}" cy="800" r="10" fill="{BLK}" opacity="{0.75 - 0.5 * ph:.2f}"/>'
    fx, fy = 330 + 420 * p, 690 - 120 * math.sin(p * math.pi) + (6 * math.sin(t * 7) if p <= 0 else 0)
    out += grp(fx, fy, pop(t, 0.3) * (1 - 0.25 * p), doc(fx, fy), rot=-8 + 16 * p)
    out += grp(540, 955, pop(t, t1 + 1.0), pill(540, 955, "1月31日まで", 50, 370, PNK))
    return out


def d1(t, T):
    out = head(t, "報告するのは", 80, "あなたの会社", 120)
    out += grp(190, 760, 0.78 * pop(t, 0.15), company(80, 635))
    out += grp(190, 905, pop(t, 0.3), txt(190, 920, "会社", 46))
    t1 = 0.4 * T
    inner = txt(510, 615, "給与支払報告書", 46)
    for k, (lab, w, col) in enumerate((("名前", 150, BLK), ("住所", 165, BLK), ("去年の給料", 165, GLD))):
        yy = 660 + k * 84
        inner += txt(330, yy + 36, lab, 36, BLK, "start")
        inner += hbar(525, yy, w * prog(t, t1 + k * 0.3, 0.4), col, h=44)
    out += grp(510, 765, pop(t, 0.25), card(300, 545, 420, 440, inner))
    st = f'<circle cx="640" cy="925" r="44" fill="{WHT}" stroke="{PNK}" stroke-width="8"/>' + txt(640, 937, "会社", 32, PNK)
    out += grp(640, 925, pop(t, t1 + 1.0), st, rot=-12)
    out += grp(860, 760, pop(t, 0.12 * T) * (1 + 0.04 * math.sin(t * 8)), pill(860, 760, "会社が出す", 40, 240, PNK))
    return out


def d2(t, T):
    out = head(t, "送り先は1月1日に", 80, "住んでいる市区町村", 96)
    a = f'<rect x="110" y="560" width="360" height="86" rx="20" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>' + txt(290, 624, "1月1日", 56, WHT)
    a += icon("house", 225, 668 - 10 * abs(math.sin(t * 5))) + txt(290, 866, "住んでいる所", 42)
    out += grp(290, 725, pop(t, 0.15), card(110, 560, 360, 330, a))
    for k in range(3):
        ph = (t * 1.1 + k / 3) % 1
        out += f'<circle cx="{488 + 104 * ph:.1f}" cy="725" r="11" fill="{BLK}" opacity="{0.85 - 0.5 * ph:.2f}"/>'
    t2 = 0.55 * T
    b = f'<rect x="610" y="560" width="360" height="86" rx="20" fill="{BLK}"/>' + txt(790, 624, "1月31日", 56, YEL)
    b += grp(790, 740, 0.5, hall(660, 630)) + txt(790, 866, "しめきり", 50, PNK)
    out += grp(790, 725, pop(t, t2) * (1 + 0.1 * max(0, 1 - abs(t - t2 - 0.4) / 0.2)), card(610, 560, 360, 330, b))
    out += grp(540, 950, pop(t, 0.3 * T), pill(540, 950, "その市区町村へ送る", 44, 520))
    return out


def d3(t, T):
    out = head(t, "対象は給料をもらう", 80, "すべての人", 130)
    for k, (cx, col, lab) in enumerate(((230, PNK, "正社員"), (540, BLU, "パート"), (850, GRN, "アルバイト"))):
        t0 = (0.1 + k * 0.08) * T if k == 0 else (0.5 + (k - 1) * 0.2) * T
        cy = 735 - 12 * abs(math.sin(t * 5 + k))
        out += grp(cx, 735, pop(t, t0), person(cx, cy, col))
        out += grp(cx, 905, pop(t, t0 + 0.15), pill(cx, 905, lab, 42, 270))
        out += grp(cx + 78, 610, pop(t, t0 + 0.35), doc(cx + 78, 610, 76, 96), rot=8)
    return out


def d4(t, T):
    out = head(t, "これをもとに", 80, "住民税が決まる", 120)
    p = prog(t, 0.12 * T, 0.9)
    out += monster(520, 730 - 8 * abs(math.sin(t * 5)), BLU, t, 0.85 * pop(t, 0.15))
    fx = 170 + 300 * p
    out += grp(fx, 740, pop(t, 0.1) * (1 - 0.6 * p), doc(fx, 740), rot=-6, op=1 - clamp((p - 0.85) / 0.15))
    out += grp(520, 925, pop(t, 0.3), pill(520, 925, "住民税", 46, 250, BLU))
    t2 = 0.55 * T
    inner = txt(850, 650, "給料", 46) + hbar(760, 675, 180, GLD, h=50)
    inner += txt(850, 800, "住民税", 40, BLU) + hbar(760, 820, 90 * prog(t, t2 + 0.3, 0.5), BLU, h=50)
    out += grp(850, 745, pop(t, t2), card(730, 580, 240, 330, inner))
    out += grp(850, 955, pop(t, t2 + 0.6), pill(850, 955, "天引き", 42, 220, PNK))
    return out


def d5(t, T):
    out = head(t, "住民税は", 80, "去年の給料で決まる", 96)
    out += monster(540, 690 - 22 * abs(math.sin(t * 6)), BLU, t, 0.62 * pop(t, 0.2))
    for k, cx in enumerate((260, 820)):
        cy = 700 + 8 * math.sin(t * 6 + k * 2)
        out += grp(cx, cy, pop(t, 0.35 + k * 0.15), doc(cx, cy), rot=-8 + 16 * k)
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["あなたの去年の給料、1月に、市区町村へ報告されます。"], cap="1月31日までに報告", note="※会社が出す「給与支払報告書」", draw=d0,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), ("f0.4", "swish"), ("f0.4+1.0", "ding")]),
    dict(narr=["報告するのは、あなたの会社。", "給与支払報告書という書類です。"], cap="給与支払報告書", draw=d1,
         sfx=[(0.0, "whoosh"), (0.25, "pop"), ("f0.4", "tick"), ("f0.4+0.3", "tick"), ("f0.4+0.6", "tick"), ("f0.4+1.0", "ding")]),
    dict(narr=["送り先は、1月1日に住んでいる市区町村。", "しめきりは、1月31日。"], cap="しめきりは1月31日", draw=d2,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.3", "pop"), ("f0.55", "ding")]),
    dict(narr=["対象は、給料をもらっている人、すべて。", "パートやアルバイトもです。"], cap="パート・アルバイトも", note="※1月1日現在 給与を受けている人", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.1", "pop"), ("f0.5", "pop"), ("f0.7", "pop")]),
    dict(narr=["市区町村は、これをもとに住民税を決めます。", "だから、会社が給料から引けるんです。"], cap="住民税は給料から天引き", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.12", "swish"), ("f0.12+0.8", "chomp"), ("f0.55", "pop"), ("f0.55+0.6", "ding")]),
    dict(narr=["住民税は、去年の給料で決まる。", "フォローして、お金を学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.35, "pop"), (0.5, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v141_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v141_kyuyohokoku.mp4")
