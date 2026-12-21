"""#121 税金の分け方（国税と地方税・直接税と間接税）
納める先による分類：国に納める＝国税／地方公共団体に納める＝地方税（道府県税・市町村税）。
  国税の例：所得税・法人税・相続税・贈与税・消費税・酒税など。
  道府県税の例：道府県民税・事業税・自動車税など／市町村税の例：市町村民税・固定資産税・軽自動車税など。
  （住民税＝道府県民税＋市町村民税）
納め方による分類：税を納める人と負担する人が同じ＝直接税／ちがう＝間接税（消費税は消費者が負担し事業者が納める）。
消費税の標準税率10%＝消費税（国税）7.8%＋地方消費税2.2%。
※「日本の税金は約50種類」は今日の公式ページで確認できなかったので使っていない。
Sources (fetched 2026-12-21):
国税庁 税の学習コーナー 税の種類と分類 https://www.nta.go.jp/taxes/kids/hatten/page02.htm
国税庁 No.9000 国税と地方税の種類 https://www.nta.go.jp/taxes/shiraberu/taxanswer/osirase/9000.htm
国税庁 No.6303 消費税および地方消費税の税率 https://www.nta.go.jp/taxes/shiraberu/taxanswer/shohi/6303.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

SKIN = "#FFD9B0"
PUR = "#8E5BEF"


def kuni(cx, cy, s=1.0):
    """'Country' building: roof triangle + pillars (cy = centre, ~200 wide, 200 tall)."""
    g = (f'<polygon points="{cx-104},{cy-40} {cx},{cy-100} {cx+104},{cy-40}" fill="{RED}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
         f'<rect x="{cx-92}" y="{cy-40}" width="184" height="120" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>')
    for k in range(4):
        g += f'<rect x="{cx-76+k*46}" y="{cy-28}" width="16" height="96" fill="{RED}" stroke="{BLK}" stroke-width="4"/>'
    g += f'<rect x="{cx-110}" y="{cy+80}" width="220" height="20" fill="{BLK}"/>'
    return grp(cx, cy, s, g)


def ken(cx, cy, s=1.0):
    """'Prefecture' building: tall office block."""
    g = f'<rect x="{cx-70}" y="{cy-100}" width="140" height="200" rx="8" fill="{BLU}" stroke="{BLK}" stroke-width="7"/>'
    for r in range(4):
        for c in range(3):
            g += f'<rect x="{cx-52+c*38}" y="{cy-84+r*42}" width="26" height="26" fill="{WHT}" stroke="{BLK}" stroke-width="4"/>'
    return grp(cx, cy, s, g)


def machi(cx, cy, s=1.0):
    """'Town' hall: low building with a flag."""
    g = (f'<line x1="{cx}" y1="{cy-10}" x2="{cx}" y2="{cy-100}" stroke="{BLK}" stroke-width="7"/>'
         f'<polygon points="{cx},{cy-100} {cx+56},{cy-80} {cx},{cy-60}" fill="{PNK}" stroke="{BLK}" stroke-width="5" stroke-linejoin="round"/>'
         f'<rect x="{cx-96}" y="{cy-10}" width="192" height="110" rx="8" fill="{GRN}" stroke="{BLK}" stroke-width="7"/>'
         f'<rect x="{cx-20}" y="{cy+40}" width="40" height="60" fill="{BLK}"/>'
         f'<rect x="{cx-76}" y="{cy+12}" width="36" height="30" fill="{WHT}" stroke="{BLK}" stroke-width="4"/>'
         f'<rect x="{cx+40}" y="{cy+12}" width="36" height="30" fill="{WHT}" stroke="{BLK}" stroke-width="4"/>')
    return grp(cx, cy, s, g)


def person(cx, cy, col, s=1.0):
    g = (f'<path d="M{cx-42} {cy+56} L{cx-42} {cy+12} Q{cx-42} {cy-18} {cx} {cy-20} Q{cx+42} {cy-18} {cx+42} {cy+12} L{cx+42} {cy+56} Z" fill="{col}" stroke="{BLK}" stroke-width="6" stroke-linejoin="round"/>'
         f'<circle cx="{cx}" cy="{cy-46}" r="29" fill="{SKIN}" stroke="{BLK}" stroke-width="6"/>')
    return grp(cx, cy, s, g)


def shop(cx, cy, s=1.0):
    g = f'<rect x="{cx-70}" y="{cy-20}" width="140" height="80" fill="{WHT}" stroke="{BLK}" stroke-width="6"/>'
    for k in range(4):
        g += f'<rect x="{cx-80+k*40}" y="{cy-62}" width="40" height="44" fill="{PNK if k % 2 == 0 else WHT}" stroke="{BLK}" stroke-width="5"/>'
    g += f'<rect x="{cx-18}" y="{cy+8}" width="36" height="52" fill="{BLK}"/>'
    return grp(cx, cy, s, g)


def flow(t, x0, y0, x1, y1, t0, period=1.1, r=26, n=2):
    """Coins travelling again and again from (x0,y0) to (x1,y1), starting at t0."""
    g = ""
    for k in range(n):
        tt = t - t0 - k * period / n
        if tt < 0:
            continue
        u = (tt % period) / period
        e = u * u * (3 - 2 * u)
        x, y = x0 + (x1 - x0) * e, y0 + (y1 - y0) * e - 50 * math.sin(math.pi * u)
        g += grp(x, y, min(1.0, 6 * u, 6 * (1 - u)), coin(x, y, r))
    return g


def d0(t, T):
    out = head(t, "あなたが払う税金", 88, "行き先は3つある", 110)
    places = ((220, kuni, "国", 0.25), (540, ken, "都道府県", 0.45), (860, machi, "市町村", 0.65))
    for k, (cx, fn, lab, t0) in enumerate(places):
        out += fn(cx, 800 - 8 * abs(math.sin(t * 4 + k)), 0.9 * pop(t, t0))
        out += grp(cx, 955, pop(t, t0 + 0.15), pill(cx, 955, lab, 44, 250))
        out += flow(t, 540, 560, cx, 690, t0 + 0.3 + k * 0.2, period=1.5, n=1)
    out += grp(540, 570, pop(t, 0.15), coin(540, 570, 40))
    return out


def d1(t, T):
    out = head(t, "国に納める税金は", 80, "国税", 150)
    out += kuni(800, 760, 1.25 * pop(t, 0.2))
    out += grp(800, 955, pop(t, 0.3), pill(800, 955, "国", 46, 160))
    for k, (lab, col) in enumerate((("所得税", RED), ("法人税", PUR), ("消費税", GRN))):
        t0 = 0.3 * T + k * 0.55
        y = 600 + k * 140
        out += grp(270, y, pop(t, t0), pill(270, y, lab, 54, 300, col))
        out += flow(t, 440, y, 690, 760, t0 + 0.3, n=1)
    return out


def d2(t, T):
    out = head(t, "地域に納める税金は", 80, "地方税", 150)
    out += ken(840, 625, 0.7 * pop(t, 0.2)) + grp(840, 722, pop(t, 0.3), pill(840, 722, "都道府県", 32, 200))
    out += machi(840, 860, 0.7 * pop(t, 0.3)) + grp(840, 962, pop(t, 0.4), pill(840, 962, "市町村", 32, 200))
    items = (("自動車税", BLU, 610, ((625,),), 0.25), ("住民税", RED, 760, ((625,), (860,)), 0.5), ("固定資産税", GRN, 910, ((860,),), 0.75))
    for lab, col, y, dests, f in items:
        t0 = f * T
        out += grp(280, y, pop(t, t0), pill(280, y, lab, 50, 330, col))
        for j, (dy,) in enumerate(dests):
            out += flow(t, 460, y, 730, dy, t0 + 0.3 + j * 0.5, n=1, r=24)
    return out


def d3(t, T):
    out = head(t, "もう1つの分け方", 80, "直接税と間接税", 110)
    # row 1: direct — the person carries the coin to the tax office
    out += grp(540, 640, pop(t, 0.15), card(100, 545, 880, 200))
    out += grp(215, 645, pop(t, 0.3), pill(215, 645, "直接税", 46, 200, PNK))
    out += person(400, 660, PNK, pop(t, 0.4)) + kuni(860, 655, 0.6 * pop(t, 0.5))
    out += flow(t, 460, 650, 780, 650, 0.8, period=1.4, n=1)
    out += grp(620, 715, pop(t, 0.9), txt(620, 728, "自分で納める", 34))
    # row 2: indirect — the shop passes it on
    t2 = 0.5 * T
    out += grp(540, 880, pop(t, t2), card(100, 785, 880, 200))
    out += grp(215, 885, pop(t, t2 + 0.15), pill(215, 885, "間接税", 46, 200, BLU))
    out += person(400, 900, BLU, pop(t, t2 + 0.25)) + shop(630, 868, 0.85 * pop(t, t2 + 0.35)) + kuni(860, 895, 0.6 * pop(t, t2 + 0.45))
    out += flow(t, 450, 880, 560, 880, t2 + 0.7, period=1.4, n=1, r=22)
    out += flow(t, 700, 880, 790, 880, t2 + 1.4, period=1.4, n=1, r=22)
    out += grp(630, 962, pop(t, t2 + 0.8), txt(630, 966, "お店が納める", 30))
    return out


def d4(t, T):
    out = head(t, "消費税10%も", 90, "国7.8%と地方2.2%", 96)
    p = prog(t, 0.4 * T, 0.7)
    x, w, y, h = 140, 800, 580, 120
    wa = w * 0.78
    dy = 70 * p
    bar = (f'<rect x="{x - 18*p:.1f}" y="{y}" width="{wa}" height="{h}" rx="16" fill="{RED}" stroke="{BLK}" stroke-width="8"/>'
           f'<rect x="{x + wa + 18*p:.1f}" y="{y}" width="{w - wa}" height="{h}" rx="16" fill="{GRN}" stroke="{BLK}" stroke-width="8"/>')
    out += grp(540, 640, pop(t, 0.2), bar)
    out += grp(540, 655, pop(t, 0.3) * (1 - p), txt(540, 668, "消費税 10%", 70, WHT), op=1 - p)
    out += grp(x + wa / 2, 655, p, txt(x + wa / 2 - 18, 668, "7.8%", 76, WHT)) + grp(x + wa + (w - wa) / 2, 655, p, txt(x + wa + (w - wa) / 2 + 18, 664, "2.2%", 56, WHT))
    out += kuni(400, 860 - 6 * abs(math.sin(t * 5)), 0.85 * pop(t, 0.4 * T + 0.3)) + grp(180, 870, pop(t, 0.4 * T + 0.45), pill(180, 870, "国", 46, 130))
    out += machi(850, 850 - 6 * abs(math.sin(t * 5 + 1)), 0.7 * pop(t, 0.4 * T + 0.5)) + grp(850, 965, pop(t, 0.4 * T + 0.65), pill(850, 965, "地方", 42, 170))
    return out


def d5(t, T):
    out = head(t, "税金は", 80, "行き先で見るとわかる", 88)
    for k, (cx, fn) in enumerate(((230, kuni), (540, ken), (850, machi))):
        out += fn(cx, 700 - 22 * abs(math.sin(t * 6 + k * 0.8)), 0.8 * pop(t, 0.3 + k * 0.15))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["あなたが払う税金、行き先は3つ。", "国、都道府県、市町村です。"], cap="国・都道府県・市町村", draw=d0,
         sfx=[(0.0, "whoosh"), (0.25, "pop"), (0.45, "pop"), (0.65, "pop")]),
    dict(narr=["国に納めるのが国税。", "所得税や法人税、消費税などです。"], cap="所得税・法人税など", draw=d1,
         sfx=[(0.0, "whoosh"), (0.2, "pop")] + [(f"f0.3+{k*0.55:.2f}", "tick") for k in range(3)]),
    dict(narr=["都道府県や市町村に納めるのが地方税。", "住民税や固定資産税などです。"], cap="住民税・固定資産税など", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.25", "tick"), ("f0.5", "tick"), ("f0.75", "tick")]),
    dict(narr=["負担する人が自分で納めるのが直接税。", "お店などが代わりに納めるのが間接税。"], cap="だれが納めるかのちがい", draw=d3,
         sfx=[(0.0, "whoosh"), (0.3, "pop"), ("f0.5", "pop"), ("f0.5+0.7", "swish")]),
    dict(narr=["消費税10パーセントも、国に7.8、地方に2.2パーセントです。"], cap="標準税率10%のうちわけ", draw=d4,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.4", "swish"), ("f0.4+0.7", "ding")]),
    dict(narr=["どこに納める税金か、見てみよう。", "フォローして、お金を学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.3, "pop"), (0.45, "pop"), (0.6, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v121_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v121_zeibunrui.mp4")
