"""#157 養育期間の従前標準報酬月額のみなし措置（3歳未満の子を養育中に給料〈標準報酬月額〉が下がっても、
年金額は下がる前の額で計算・本人の申し出→会社が提出・さかのぼりは申出日の前月までの2年間） — 日本年金機構"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

SKIN = "#FFD9B0"


def baby(cx, cy, s=1.0, bib=PNK):
    g = (f'<path d="M{cx-44} {cy+40} Q{cx} {cy+110} {cx+44} {cy+40} Z" fill="{bib}" stroke="{BLK}" stroke-width="6" stroke-linejoin="round"/>'
         f'<circle cx="{cx}" cy="{cy}" r="56" fill="{SKIN}" stroke="{BLK}" stroke-width="7"/>'
         f'<path d="M{cx-6} {cy-54} Q{cx+26} {cy-84} {cx+10} {cy-44}" fill="none" stroke="{BLK}" stroke-width="7" stroke-linecap="round"/>'
         f'<circle cx="{cx-20}" cy="{cy-4}" r="7" fill="{BLK}"/><circle cx="{cx+20}" cy="{cy-4}" r="7" fill="{BLK}"/>'
         f'<circle cx="{cx-34}" cy="{cy+16}" r="9" fill="{PNK}" opacity="0.55"/><circle cx="{cx+34}" cy="{cy+16}" r="9" fill="{PNK}" opacity="0.55"/>'
         f'<path d="M{cx-14} {cy+20} Q{cx} {cy+36} {cx+14} {cy+20}" fill="none" stroke="{BLK}" stroke-width="6" stroke-linecap="round"/>')
    return grp(cx, cy, s, g)


def check(cx, cy, r=34):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{GRN}" stroke="{BLK}" stroke-width="6"/>'
            f'<polyline points="{cx-r*0.45:.1f},{cy:.1f} {cx-r*0.1:.1f},{cy+r*0.35:.1f} {cx+r*0.5:.1f},{cy-r*0.35:.1f}" fill="none" stroke="{WHT}" stroke-width="{r*0.24:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')


def office(x, y, col):
    g = f'<rect x="{x}" y="{y+50}" width="200" height="130" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
    g += f'<rect x="{x-12}" y="{y+20}" width="224" height="36" rx="6" fill="{col}" stroke="{BLK}" stroke-width="7"/>'
    for k in range(3):
        g += f'<rect x="{x+22+k*60}" y="{y+76}" width="36" height="36" fill="{BLU}" stroke="{BLK}" stroke-width="5"/>'
    return g + f'<rect x="{x+78}" y="{y+126}" width="44" height="54" fill="{BLK}"/>'


def d0(t, T):
    out = head(t, "時短で給料が減っても", 84, "年金は減らさずにすむ", 88)
    base, t1 = 965, 0.42 * T
    p = prog(t, t1, 0.8)
    out += grp(290, 580, pop(t, 0.1), pill(290, 580, "給料", 46, 220))
    out += grp(750, 580, pop(t, 0.2), pill(750, 580, "年金の計算", 46, 330, GRN))
    out += f'<line x1="130" y1="{base+4}" x2="950" y2="{base+4}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    h = 300 - 125 * p
    out += f'<rect x="200" y="{base-300}" width="180" height="300" rx="10" fill="none" stroke="{BLK}" stroke-width="5" stroke-dasharray="14 10" opacity="0.5"/>'
    out += f'<rect x="200" y="{base-h:.1f}" width="180" height="{h:.1f}" rx="10" fill="{GLD}" stroke="{BLK}" stroke-width="7"/>'
    if p > 0:
        ay = 700 + 12 * math.sin(t * 7)
        out += grp(450, ay + 60, pop(t, t1, 0.3), f'<polygon points="430,{ay:.1f} 470,{ay:.1f} 470,{ay+70:.1f} 500,{ay+70:.1f} 450,{ay+130:.1f} 400,{ay+70:.1f} 430,{ay+70:.1f}" fill="{PNK}" stroke="{BLK}" stroke-width="6" stroke-linejoin="round"/>')
    out += f'<rect x="660" y="{base-300}" width="180" height="300" rx="10" fill="{GRN}" stroke="{BLK}" stroke-width="7"/>'
    return out + grp(750, 810, pop(t, t1 + 0.9) * (1 + 0.05 * math.sin(t * 8)), txt(750, 826, "そのまま", 42, WHT))


def d1(t, T):
    out = head(t, "子どもが3歳になるまで", 80, "厚生年金の特例", 120)
    out += grp(540, 595, pop(t, 0.3), pill(540, 595, "この期間が対象", 46, 440, PNK))
    t0, dur = 0.3, max(2.0, 0.7 * T)
    w = clamp((t - t0) / dur)
    out += f'<line x1="160" y1="860" x2="880" y2="860" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>'
    if w > 0:
        out += f'<rect x="160" y="838" width="{720*w:.1f}" height="44" rx="10" fill="{PNK}" stroke="{BLK}" stroke-width="6"/>'
    for k in range(4):
        x = 160 + k * 240
        out += f'<line x1="{x}" y1="826" x2="{x}" y2="894" stroke="{BLK}" stroke-width="9" stroke-linecap="round"/>'
        out += grp(x, 945, pop(t, 0.1 + k * 0.1), txt(x, 962, f"{k}歳", 56))
    hop = 22 * abs(math.sin(t * 8)) if w < 1 else 0
    return out + baby(160 + 720 * w, 745 - hop, pop(t, 0.15))


def d2(t, T):
    out = head(t, "年金の計算では", 100, "下がる前の給料を使う", 88)
    base, t1 = 962, 0.5 * T
    out += f'<line x1="130" y1="{base+4}" x2="950" y2="{base+4}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    g = prog(t, t1, 0.7)
    for k in range(6):
        x = 150 + k * 130
        hh = (300 if k < 2 else 175) * prog(t, 0.15 + k * 0.12, 0.35)
        if k >= 2 and g > 0:
            out += f'<rect x="{x}" y="{base-175-125*g:.1f}" width="110" height="{125*g+6:.1f}" rx="8" fill="{PNK}" opacity="0.8" stroke="{BLK}" stroke-width="5" stroke-dasharray="12 8"/>'
        if hh > 0:
            out += f'<rect x="{x}" y="{base-hh:.1f}" width="110" height="{hh:.1f}" rx="8" fill="{GLD}" stroke="{BLK}" stroke-width="6"/>'
    out += grp(270, 600, pop(t, 0.3), pill(270, 600, "下がる前", 40, 240))
    return out + grp(668, 600, pop(t, t1 + 0.5) * (1 + 0.04 * math.sin(t * 8)), pill(668, 600, "年金はこの高さで計算", 40, 500, PNK))


def d3(t, T):
    out = head(t, "ただし自動ではない", 92, "会社に申し出る", 120)
    px, py = 220, 800
    dy = -10 * abs(math.sin(t * 5))
    person = (f'<circle cx="{px}" cy="{py-70+dy:.1f}" r="44" fill="{BLU}" stroke="{BLK}" stroke-width="7"/>'
              f'<path d="M{px-62} {py+90} Q{px} {py-60+dy:.1f} {px+62} {py+90} Z" fill="{BLU}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>')
    out += grp(px, py, pop(t, 0.15), person) + grp(px, 950, pop(t, 0.25), txt(px, 966, "本人", 50))
    out += grp(800, 790, pop(t, 0.3), office(700, 700, GRN)) + grp(800, 950, pop(t, 0.4), txt(800, 966, "会社", 50))
    t1 = 0.42 * T
    w = prog(t, t1, 1.1)
    x, y = 300 + 370 * w, 770 - 150 * math.sin(math.pi * w)
    paper = (f'<rect x="{x-58:.1f}" y="{y-74:.1f}" width="116" height="148" rx="8" fill="{WHT}" stroke="{BLK}" stroke-width="6"/>'
             + txt(x, y - 30, "申出書", 30)
             + "".join(f'<line x1="{x-38:.1f}" y1="{y+k*26:.1f}" x2="{x+38:.1f}" y2="{y+k*26:.1f}" stroke="{BLK}" stroke-width="5" opacity="0.45"/>' for k in range(3)))
    if t > t1 - 0.3:
        out += grp(x, y, pop(t, t1 - 0.3, 0.3) * (1 - 0.35 * (w >= 1)), paper, rot=-12 + 24 * w)
    out += grp(905, 705, pop(t, t1 + 1.1), check(905, 705, 40))
    return out + grp(540, 585, pop(t, t1 + 1.3), pill(540, 585, "会社が年金事務所に出す", 40, 540))


def d4(t, T):
    out = head(t, "出し忘れていても", 100, "2年前までOK", 124)
    t0, dur = 0.3, max(1.8, 0.55 * T)
    n = int(round(24 * clamp((t - t0) / dur)))
    for k in range(24):
        r, c = divmod(k, 12)
        x, y = 147 + c * 66, 600 + r * 70
        idx = 23 - k               # fills from the newest month (right-bottom) back to the oldest
        filled = idx < n
        dash = "" if filled else ' stroke-dasharray="10 8"'
        out += f'<rect x="{x}" y="{y}" width="56" height="56" rx="8" fill="{GRN if filled else WHT}" stroke="{BLK}" stroke-width="5"{dash}/>'
    ax = 560 - 30 * abs(math.sin(t * 5))
    out += grp(540, 790, pop(t, t0), f'<polygon points="{ax-150:.1f},790 {ax-80:.1f},748 {ax-80:.1f},772 {ax+150:.1f},772 {ax+150:.1f},808 {ax-80:.1f},808 {ax-80:.1f},832" fill="{PNK}" stroke="{BLK}" stroke-width="6" stroke-linejoin="round"/>')
    return out + grp(540, 920, pop(t, 0.2), txt(540, 968, f"{n}か月ぶん", 124, PNK if n >= 24 else BLK))


def d5(t, T):
    out = head(t, "子育て中の人は", 104, "会社に確認", 130)
    for k, (cx, col) in enumerate(((270, PNK), (540, BLU), (810, GRN))):
        out += baby(cx, 700 - 26 * abs(math.sin(t * 6 + k * 0.8)), 1.15 * pop(t, 0.3 + k * 0.15), col)
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["子育ての時短で、給料が下がった。", "でも、将来の年金は、減らさずにすみます。"], cap="養育期間の特例", draw=d0,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), ("f0.42", "drop"), ("f0.42+0.9", "ding")]),
    dict(narr=["子どもが3歳になるまでの、厚生年金のしくみです。"], cap="3歳になるまでが対象", draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.3, "swish"), ("f0.7+0.3", "ding")]),
    dict(narr=["年金の計算だけ、下がる前の給料のままで、あつかってくれます。"], cap="下がる前の額で計算", note="※従前の標準報酬月額とみなす", draw=d2,
         sfx=[(0.0, "whoosh")] + [(0.15 + k * 0.12, "tick") for k in range(6)] + [("f0.5", "swish"), ("f0.5+0.5", "ding")]),
    dict(narr=["ただし、自動ではありません。", "会社をとおして、申出書を出します。"], cap="申出書を会社に出す", draw=d3,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.3, "pop"), ("f0.42", "swish"), ("f0.42+1.1", "ding")]),
    dict(narr=["出し忘れていても、2年前の分まで、さかのぼれます。"], cap="さかのぼりは2年まで", note="※申出日の前月までの2年間", draw=d4,
         sfx=[(0.0, "whoosh"), (0.3, "swish"), ("f0.55+0.3", "ding")]),
    dict(narr=["子育てで給料が下がった人は、会社に確認を。", "フォローして学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.3, "pop"), (0.45, "pop"), (0.6, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v157_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v157_yoikutokurei.mp4")
