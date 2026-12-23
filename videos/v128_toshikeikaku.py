"""#128 都市計画税
課税するのは都市計画事業や土地区画整理事業を行う市町村（東京23区は都税）。納めるのは市街化区域内に土地・家屋を所有する個人・法人。
税額のもと：固定資産税の課税標準額（評価額がもと）。税率は市町村の条例で定め、0.3%をこえることはできない（制限税率）。
目的税：道路、水道、公園などの公共施設の整備など（都市計画事業・土地区画整理事業）に充てる。
課税している団体は全国で639団体＝約1/3の市町村。
固定資産税の税率は原則1.4%（標準税率）。
Sources (fetched 2026-12-23 JST):
総務省 地方税制度 都市計画税 https://www.soumu.go.jp/main_sosiki/jichi_zeisei/czaisei/czaisei_seido/150790_16.html
総務省 地方税制度 固定資産税 https://www.soumu.go.jp/main_sosiki/jichi_zeisei/czaisei/czaisei_seido/150790_15.html"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#BDBDBD"


def house(cx, cy, s=1.0, roof=BLU, wall=WHT):
    g = (f'<rect x="{cx-55}" y="{cy-10}" width="110" height="80" fill="{wall}" stroke="{BLK}" stroke-width="7"/>'
         f'<polygon points="{cx-73},{cy-6} {cx},{cy-66} {cx+73},{cy-6}" fill="{roof}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
         f'<rect x="{cx-14}" y="{cy+22}" width="28" height="48" fill="{BLK}"/>')
    return grp(cx, cy, s, g)


def tree(cx, cy, t=0.0, s=1.0):
    sway = 3 * math.sin(t * 3)
    g = (f'<rect x="{cx-10}" y="{cy+6}" width="20" height="56" fill="#8B5A2B" stroke="{BLK}" stroke-width="6"/>'
         f'<circle cx="{cx+sway:.1f}" cy="{cy-20}" r="46" fill="{GRN}" stroke="{BLK}" stroke-width="7"/>'
         f'<circle cx="{cx-16+sway:.1f}" cy="{cy-32}" r="10" fill="{WHT}" opacity="0.5"/>')
    return grp(cx, cy, s, g)


def drop(cx, cy, t=0.0):
    dy = 5 * math.sin(t * 5)
    return (f'<path d="M{cx} {cy-62+dy:.1f} C{cx+56} {cy+dy:.1f} {cx+46} {cy+58+dy:.1f} {cx} {cy+58+dy:.1f} C{cx-46} {cy+58+dy:.1f} {cx-56} {cy+dy:.1f} {cx} {cy-62+dy:.1f} Z" '
            f'fill="{BLU}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M{cx-22} {cy+18+dy:.1f} q2 20 20 24" fill="none" stroke="{WHT}" stroke-width="7" stroke-linecap="round"/>')


def d0(t, T):
    out = head(t, "家や土地の税金に", 80, "もう1つ 最大0.3%", 100)
    out += f'<line x1="110" y1="930" x2="970" y2="930" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>'
    out += house(300, 790, 2.0)
    out += tree(140, 868, t, 0.8)
    out += pill(720, 640, "固定資産税", 50, 400)
    t2 = 0.45 * T
    out += grp(720, 760, pop(t, t2), txt(720, 780, "＋", 80, PNK))
    out += grp(720, 870, pop(t, t2 + 0.3) * (1 + 0.04 * math.sin(t * 9)), pill(720, 870, "都市計画税", 50, 400, PNK))
    return out


def d1(t, T):
    out = head(t, "対象は", 76, "市街化区域の土地と家", 86)
    # zone outline drawing itself
    p = prog(t, 0.2, 1.0)
    per = 2 * (560 + 340)
    out += (f'<rect x="120" y="580" width="560" height="340" rx="40" fill="{PNK}" fill-opacity="{0.18*p:.2f}" stroke="{PNK}" stroke-width="10" '
            f'stroke-dasharray="{per*p:.0f} {per}"/>')
    out += grp(400, 620, pop(t, 0.9), pill(400, 600, "市街化区域", 44, 340, PNK))
    for k, (hx, hy, col) in enumerate(((230, 760, BLU), (400, 800, RED), (570, 760, GRN))):
        t0 = 0.3 * T + k * 0.3
        out += house(hx, hy - 10 * abs(math.sin(t * 4 + k)) * clamp(t - t0), 1.0 * pop(t, t0), col)
        out += grp(hx + 50, hy - 70, pop(t, t0 + 0.3), coin(hx + 50, hy - 70, 26, PNK, WHT))
    t3 = 0.68 * T
    out += house(860, 790, 1.0 * pop(t, t3), GRY, "#EEE") + tree(760, 800, t, 0.7 * pop(t, t3))
    out += grp(850, 900, pop(t, t3 + 0.3), txt(850, 915, "区域の外", 40))
    out += grp(540, 968, pop(t, 0.5 * T), txt(400, 985, "まちづくりを進めるエリア", 38))
    return out


def d2(t, T):
    out = head(t, "税率の上限は", 80, "0.3%", 150)
    rows = [("固定資産税", 1.4, BLK, "原則1.4%", 0.5 * T), ("都市計画税", 0.3, PNK, "上限0.3%", 0.2 * T)]
    for k, (lab, v, col, val, t0) in enumerate(rows):
        y = 580 + k * 170
        out += grp(250, y + 20, pop(t, t0, 0.3), txt(130, y + 36, lab, 46, BLK, "start"))
        out += hbar(130, y + 52, v * 360 * prog(t, t0 + 0.15, 0.6), col, h=70)
        out += grp(130 + v * 360 + 100, y + 88, pop(t, t0 + 0.6, 0.3), txt(130 + v * 360 + 22, y + 106, val, 52, col, "start"))
    out += grp(540, 950, pop(t, 0.08 * T), pill(540, 950, "税率は市町村が決める", 44, 580))
    return out


def d3(t, T):
    out = head(t, "使いみちは", 80, "まちづくり", 130)
    items = [("道路", 0.35 * T), ("水道", 0.5 * T), ("公園", 0.65 * T)]
    for k, (lab, t0) in enumerate(items):
        x = 100 + k * 300
        cx = x + 140
        ic = icon("road", cx - 65, 610) if k == 0 else drop(cx, 680, t) if k == 1 else tree(cx, 690, t, 1.25)
        out += grp(cx, 740, pop(t, t0), card(x, 580, 280, 320, ic + txt(cx, 862, lab, 64)))
        # a coin dropping into each card
        pc = prog(t, t0 + 0.3, 0.5)
        if 0 < pc < 1:
            out += coin(cx + 90, 520 + 90 * pc, 28)
    out += grp(540, 955, pop(t, 0.12 * T), pill(540, 955, "使いみちが決まっている税", 44, 660))
    return out


def town(cx, cy, on, t):
    c1, c2, c3 = (BLU, RED, GRN) if on else (GRY, GRY, GRY)
    w = WHT if on else "#EEE"
    return house(cx - 62, cy + 14, 0.72, c1, w) + house(cx + 62, cy + 14, 0.72, c3, w) + house(cx, cy - 20, 0.85, c2, w)


def d4(t, T):
    out = head(t, "ただし かけているのは", 76, "約3分の1の市町村", 96)
    for k in range(3):
        cx = 220 + k * 320
        t0 = 0.15 + k * 0.25
        out += grp(cx, 700, pop(t, t0), f'<ellipse cx="{cx}" cy="760" rx="140" ry="34" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>' + town(cx, 690, k == 0, t))
    t2 = 0.4 * T
    out += grp(220, 590, pop(t, t2) * (1 + 0.05 * math.sin(t * 9)), coin(220, 580, 40, PNK, WHT))
    out += grp(220, 860, pop(t, t2 + 0.2), pill(220, 860, "かかる", 44, 240, PNK))
    t3 = 0.68 * T
    for cx in (540, 860):
        out += grp(cx, 860, pop(t, t3), pill(cx, 860, "かからない", 40, 270, WHT, BLK) + f'<rect x="{cx-135}" y="{860-38}" width="270" height="76" rx="38" fill="none" stroke="{BLK}" stroke-width="6"/>')
    out += grp(540, 960, pop(t, t2 + 0.6), txt(540, 978, "全国で639団体", 52))
    return out


def d5(t, T):
    out = head(t, "住む町の税率を", 80, "しらべてみよう", 110)
    out += house(360, 730, 1.7 * pop(t, 0.2), RED)
    # magnifying glass circling over the house
    mx, my = 600 + 60 * math.cos(t * 2.2), 680 + 40 * math.sin(t * 2.2)
    lens = (f'<line x1="{mx+50:.1f}" y1="{my+50:.1f}" x2="{mx+120:.1f}" y2="{my+120:.1f}" stroke="{BLK}" stroke-width="22" stroke-linecap="round"/>'
            f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="70" fill="{WHT}" fill-opacity="0.75" stroke="{BLK}" stroke-width="12"/>'
            + txt(mx, my + 20, "%", 70, PNK))
    out += grp(mx, my, pop(t, 0.4), lens)
    return out + follow(t, 0.5 * T)


SCENES = [
    dict(narr=["家や土地の税金は、固定資産税だけじゃない。", "都市計画税が、かかる町も。"], cap="都市計画税 最大0.3%", draw=d0,
         sfx=[(0.0, "whoosh"), ("f0.45", "pop"), ("f0.45+0.3", "ding")]),
    dict(narr=["対象は、市街化区域の土地と家。", "まちづくりを進めるエリアです。"], cap="市街化区域の土地・家", draw=d1,
         sfx=[(0.0, "whoosh"), (0.2, "swish"), ("f0.3", "pop"), ("f0.3+0.3", "pop"), ("f0.3+0.6", "pop"), ("f0.68", "tick")]),
    dict(narr=["税率は市町村が決めます。上限は0.3パーセント。", "固定資産税は、原則1.4パーセント。"], cap="上限0.3% 市町村が決める", csize=58,
         note="※家や土地の評価額をもとに計算", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.08", "pop"), ("f0.2", "tick"), ("f0.5", "tick"), ("f0.5+0.6", "ding")]),
    dict(narr=["使いみちは、道路や水道、公園などの、まちづくり。"], cap="道路・水道・公園など", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.12", "tick"), ("f0.35", "pop"), ("f0.5", "pop"), ("f0.65", "pop")]),
    dict(narr=["ただし、かけている市町村は、約3分の1。", "かからない町もあります。"], cap="かからない町もある", note="※総務省：課税は全国639団体", draw=d4,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.4, "pop"), (0.65, "pop"), ("f0.4", "ding"), ("f0.68", "tick")]),
    dict(narr=["自分の町を、しらべてみよう。", "フォローして、お金の仕組みを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.4, "pop"), ("f0.5", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v128_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v128_toshikeikaku.mp4")
