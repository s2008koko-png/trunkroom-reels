"""#104 引っ越しと住民税 — 個人住民税は、その年の1月1日時点で住所がある市町村（都道府県）が課税する。
だから1月2日以降に引っ越しても（出国しても）、その年の分は1月1日に住んでいた市区町村に納める。
所得割は前年の1月1日〜12月31日の所得で算定・標準税率10%（道府県民税4%＋市町村民税6%、政令指定都市は2%＋8%）、
均等割は標準4,000円（＋森林環境税〈国税〉1,000円）。都道府県や市町村は自らの判断で税率を定めている。
会社員は原則、会社が給与から天引きして市町村に納める（特別徴収）。
それ以外の人には市町村から納税通知書が届き、それで納める（普通徴収）。
Sources (fetched 2026-12-15):
総務省 地方税制度 個人住民税
  https://www.soumu.go.jp/main_sosiki/jichi_zeisei/czaisei/czaisei_seido/150790_06.html
総務省 外国人の方の個人住民税について（1月2日以降に出国した場合でも同じ）
  https://www.soumu.go.jp/main_sosiki/jichi_zeisei/czaisei/czaisei_seido/individual-inhabitant-tax.html"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

BRN = "#C98B4B"


def house(cx, cy, s=1.0, rot=0.0):
    return grp(cx, cy, s, icon("house", cx - 65, cy - 70), rot=rot)


def stamp(cx, cy, text, size=76, w=440, col=PNK):
    h = size * 1.7
    return (f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="16" fill="{WHT}" stroke="{col}" stroke-width="12"/>'
            + txt(cx, cy + size * 0.36, text, size, col))


def letter(cx, cy, s=1.0, rot=0.0):
    g = (f'<rect x="{cx-85}" y="{cy-55}" width="170" height="110" rx="10" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
         f'<polyline points="{cx-85},{cy-55} {cx},{cy+5} {cx+85},{cy-55}" fill="none" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
         + txt(cx, cy + 44, "住民税", 32, PNK))
    return grp(cx, cy, s, g, rot=rot)


def calendar(cx, cy, month, day, s=1.0, rot=0.0):
    g = (f'<rect x="{cx-150}" y="{cy-170}" width="300" height="340" rx="22" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
         f'<path d="M{cx-150} {cy-80} L{cx-150} {cy-148} Q{cx-150} {cy-170} {cx-128} {cy-170} L{cx+128} {cy-170} Q{cx+150} {cy-170} {cx+150} {cy-148} L{cx+150} {cy-80} Z" fill="{PNK}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         + txt(cx, cy - 100, month, 60, WHT) + txt(cx, cy + 110, str(day), 170, BLK))
    for dx in (-80, 80):
        g += f'<rect x="{cx+dx-11}" y="{cy-196}" width="22" height="56" rx="11" fill="{BLK}"/>'
    return grp(cx, cy, s, g, rot=rot)


def pin(cx, cy, s=1.0):
    """Map pin; tip at (cx, cy+90)."""
    g = (f'<path d="M{cx-46} {cy} Q{cx-46} {cy-50} {cx} {cy-50} Q{cx+46} {cy-50} {cx+46} {cy} Q{cx+40} {cy+40} {cx} {cy+90} Q{cx-40} {cy+40} {cx-46} {cy} Z" fill="{PNK}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
         f'<circle cx="{cx}" cy="{cy}" r="18" fill="{WHT}" stroke="{BLK}" stroke-width="5"/>')
    return grp(cx, cy + 90, s, g)


def truck(x, y):
    """Moving truck ~190 wide, wheels on y."""
    return (f'<rect x="{x-95:.1f}" y="{y-100}" width="125" height="80" rx="8" fill="{GRN}" stroke="{BLK}" stroke-width="7"/>'
            f'<path d="M{x+30:.1f} {y-74} L{x+72:.1f} {y-74} L{x+95:.1f} {y-46} L{x+95:.1f} {y-20} L{x+30:.1f} {y-20} Z" fill="{WHT}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
            f'<circle cx="{x-50:.1f}" cy="{y-18}" r="18" fill="{BLK}"/><circle cx="{x+55:.1f}" cy="{y-18}" r="18" fill="{BLK}"/>'
            f'<circle cx="{x-50:.1f}" cy="{y-18}" r="7" fill="{WHT}"/><circle cx="{x+55:.1f}" cy="{y-18}" r="7" fill="{WHT}"/>')


def hall(x, y, w=120, h=120):
    g = (f'<rect x="{x}" y="{y+40}" width="{w}" height="{h-40}" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
         f'<polygon points="{x-10},{y+42} {x+w/2},{y} {x+w+10},{y+42}" fill="{BLU}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>')
    for k in range(3):
        g += f'<rect x="{x+18+k*36}" y="{y+56}" width="14" height="{h-56}" fill="{BLK}"/>'
    return g


def sheet(cx, cy, rot=0.0, s=1.0):
    g = f'<rect x="{cx-75}" y="{cy-95}" width="150" height="190" rx="10" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
    g += f'<rect x="{cx-52}" y="{cy-72}" width="104" height="30" rx="6" fill="{PNK}"/>'
    for k in range(3):
        g += f'<line x1="{cx-50}" y1="{cy-10+k*34}" x2="{cx+50-(30 if k == 2 else 0)}" y2="{cy-10+k*34}" stroke="{BLK}" stroke-width="7" opacity="0.4" stroke-linecap="round"/>'
    return grp(cx, cy, s, g, rot=rot)


def d0(t, T):
    out = head(t, "引っ越したのに", 110, "前の町から住民税の請求", 80)
    out += house(220, 690, 1.5) + pill(220, 838, "前の町", 40, 220)
    out += house(860, 690 - 6 * abs(math.sin(t * 5)), 1.5) + pill(860, 838, "今の町", 40, 220, PNK)
    t0 = 0.25 * T
    p = prog(t, t0, 0.9)
    out += letter(330 + 280 * p, 700 - 140 * math.sin(math.pi * p) + (5 * math.sin(t * 7) if p == 0 else 0), rot=-12 + 24 * p)
    out += grp(610, 570, pop(t, t0 + 0.9) * (1 + 0.06 * math.sin(t * 9)), txt(610, 610, "!?", 110, PNK))
    out += grp(540, 943, pop(t, 0.62 * T) * (1 + 0.03 * math.sin(t * 8)), stamp(540, 943, "まちがいではない", 62, 600), rot=-2)
    return out


def d1(t, T):
    out = head(t, "住民税の納め先は", 96, "1月1日の住所で決まる", 88)
    out += calendar(290, 770, "1月", 1, pop(t, 0.15), rot=3 * math.sin(t * 3))
    out += house(760, 810, 1.5 * pop(t, 0.3))
    t0 = 0.4 * T
    if t > t0:
        q = clamp((t - t0) / 0.4) ** 2
        b = 14 * abs(math.sin((t - t0 - 0.4) * 9)) * clamp(1 - (t - t0 - 0.4) / 0.8) if q >= 1 else 0
        out += pin(760, 480 + 130 * q - b - 20)
    out += grp(760, 958, pop(t, t0 + 0.5), pill(760, 958, "ここに納める", 42, 340, PNK))
    return out


def d2(t, T):
    out = head(t, "1月2日に引っ越しても", 86, "その年の分は前の町へ", 88)
    out += house(220, 650, 1.2) + house(860, 650, 1.2)
    out += f'<line x1="110" y1="752" x2="970" y2="752" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    out += txt(220, 810, "前の町", 44) + txt(860, 810, "今の町", 44)
    out += grp(540, 578, pop(t, 0.15), pill(540, 578, "1月2日", 46, 240))
    p = prog(t, 0.1 * T, 0.38 * T)
    out += truck(340 + 330 * p, 748 - (3 * abs(math.sin(t * 20)) if p < 0.98 else 0))
    out += grp(290, 900, pop(t, 0.42 * T) * (1 + 0.03 * math.sin(t * 8)), pill(290, 900, "その年の分はこっち", 40, 400, PNK))
    out += grp(790, 900, pop(t, 0.7 * T), pill(790, 900, "次の年の分から", 40, 380))
    return out


def d3(t, T):
    out = head(t, "金額は前の年の所得で決まる", 68, "税率はどこでもほぼ同じ", 80)
    a = 9 * math.sin(t * 3.2) * math.exp(-t * 0.9)
    beam = (f'<rect x="170" y="872" width="740" height="22" rx="11" fill="{BLK}"/>'
            + icon("house", 185, 732) + icon("house", 765, 732))
    out += f'<polygon points="540,885 485,988 595,988" fill="{GLD}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
    out += grp(540, 883, 1, beam, rot=a)
    out += grp(540, 590, pop(t, 0.2), pill(540, 590, "所得割（標準）", 42, 380))
    out += grp(250, 668, pop(t, 0.45 * T) * (1 + 0.04 * math.sin(t * 8)), pill(250, 668, "10%", 64, 220, PNK))
    out += grp(830, 668, pop(t, 0.45 * T + 0.25) * (1 + 0.04 * math.sin(t * 8 + 1)), pill(830, 668, "10%", 64, 220, PNK))
    return out


def d4(t, T):
    out = head(t, "会社員は給料から天引き", 80, "自分で納める人は通知書", 80, tb=0.5 * T)
    a = card(100, 560, 420, 410) + txt(310, 632, "会社員", 54) + icon("wallet", 125, 690) + hall(375, 700) + txt(310, 925, "給料から天引き", 46, PNK)
    ph = (t * 0.9) % 1
    a += coin(270 + 95 * ph, 765 - 40 * math.sin(math.pi * ph), 22)
    out += grp(310, 765, pop(t, 0.1), a)
    b = card(560, 560, 420, 410) + txt(770, 632, "自分で納める人", 50) + sheet(770, 765, rot=4 * math.sin(t * 4)) + txt(770, 925, "納税通知書が届く", 46, PNK)
    out += grp(770, 765, pop(t, 0.5 * T), b)
    return out


def d5(t, T):
    out = head(t, "住民税の行き先は", 96, "1月1日の住所", 124)
    out += calendar(300, 695, "1月", 1, 0.72 * pop(t, 0.15), rot=5 * math.sin(t * 4))
    out += house(700, 700 - 10 * abs(math.sin(t * 5)), 1.3 * pop(t, 0.3))
    out += pin(700, 510 + 6 * math.sin(t * 6), pop(t, 0.45))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["引っ越したのに、前の町から住民税の請求。", "まちがいじゃありません。"], cap="まちがいではありません", draw=d0,
         sfx=[(0.0, "whoosh"), ("f0.25", "swish"), ("f0.25+0.9", "pop"), ("f0.62", "ding")]),
    dict(narr=["住民税は、その年の1月1日に住んでいた市区町村に納めます。"], cap="1月1日の住所で決まる", draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.4+0.4", "drop"), ("f0.4+0.5", "ding")]),
    dict(narr=["1月2日に引っ越しても、その年のぶんは前の町へ。", "新しい町へは、次の年のぶんから。"], cap="その年の分は前の町へ", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.1", "swish"), ("f0.42", "ding"), ("f0.7", "pop")]),
    dict(narr=["金額は、前の年の所得で決まります。", "税率は標準10パーセントで、ほぼ同じ。"], cap="税率は標準10%",
         note="※所得割の標準税率。自治体で違う場合も", draw=d3, sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.45", "pop"), ("f0.45+0.25", "pop")]),
    dict(narr=["会社員は、給料から天引き。", "自分で納める人には、納税通知書が届きます。"], cap="天引き か 納税通知書", draw=d4,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), ("f0.5", "pop")]),
    dict(narr=["引っ越す人は、覚えておこう。", "フォローして、お金のしくみを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.3, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v104_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v104_hikkoshi.mp4")
