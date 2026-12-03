"""#066 お年玉と贈与税 — ふつうの金額のお年玉に贈与税はかからない（社会通念上相当）。
Sources (fetched 2026-12-03): 国税庁 No.4405 贈与税がかからない場合 / No.4402 贈与税がかかる場合（令和8年4月1日現在法令等）"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

PUR, SKIN = "#8E5BFF", "#FFD9B0"


def bukuro(cx, cy, col=RED, lab="お年玉", s=1.0, rot=0.0):
    """Original pochi-bukuro (gift envelope), 160x230 at s=1, label written top to bottom."""
    g = (f'<rect x="{cx-80}" y="{cy-115}" width="160" height="230" rx="12" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
         f'<rect x="{cx-76}" y="{cy-111}" width="152" height="46" rx="8" fill="{col}"/>'
         f'<rect x="{cx-76}" y="{cy+78}" width="152" height="33" rx="8" fill="{col}"/>'
         f'<rect x="{cx-34}" y="{cy-56}" width="68" height="128" rx="6" fill="{WHT}" stroke="{col}" stroke-width="6"/>')
    n = len(lab)
    size = 36 if n >= 3 else 44
    for k, ch in enumerate(lab):
        g += txt(cx, cy + 8 + (k - (n - 1) / 2) * (size + 2) + size * 0.36, ch, size, BLK)
    return grp(cx, cy, s, g, rot=rot)


def person(cx, cy, col, s=1.0, hair=BLK):
    g = (f'<rect x="{cx-78}" y="{cy-6}" width="156" height="150" rx="56" fill="{col}" stroke="{BLK}" stroke-width="8"/>'
         f'<circle cx="{cx}" cy="{cy-66}" r="56" fill="{SKIN}" stroke="{BLK}" stroke-width="8"/>'
         f'<path d="M{cx-54} {cy-80} Q{cx} {cy-150} {cx+54} {cy-80} Q{cx} {cy-108} {cx-54} {cy-80} Z" fill="{hair}"/>'
         f'<circle cx="{cx-20}" cy="{cy-62}" r="7" fill="{BLK}"/><circle cx="{cx+20}" cy="{cy-62}" r="7" fill="{BLK}"/>'
         f'<path d="M{cx-18} {cy-40} Q{cx} {cy-26} {cx+18} {cy-40}" fill="none" stroke="{BLK}" stroke-width="6" stroke-linecap="round"/>')
    return grp(cx, cy, s, g)


def d0(t, T):
    out = head(t, "お年玉に贈与税？", 84, "ふつうは 0円", 130)
    out += bukuro(300, 770 - 16 * abs(math.sin(t * 4)), RED, "お年玉", 1.55 * pop(t, 0.15), rot=5 * math.sin(t * 3))
    out += grp(720, 640, pop(t, 0.5), pill(720, 640, "贈与税", 56, 300))
    return out + grp(720, 840, pop(t, 0.45 * T), txt(720, 905, "0円", 200, PNK))


def d1(t, T):
    out = head(t, "年末年始の贈りものは", 80, "税金がかからない", 104)
    items = [(200, RED, "お年玉"), (427, PNK, "お祝い"), (653, BLU, "お見舞"), (880, "#777777", "香典")]
    for k, (cx, col, lab) in enumerate(items):
        t0 = 0.25 + k * 0.5
        out += bukuro(cx, 715 - 10 * abs(math.sin(t * 4 + k)), col, lab, pop(t, t0))
    return out + grp(540, 925, pop(t, 0.62 * T), pill(540, 925, "ふつうの金額なら非課税", 50, 680, PNK))


def d2(t, T):
    out = head(t, "「いくらまで」の", 84, "金額の線はない", 110)
    out += f'<line x1="150" y1="850" x2="930" y2="850" stroke="{BLK}" stroke-width="10" stroke-linecap="round"/>'
    for k in range(11):
        x = 150 + 78 * k
        out += f'<line x1="{x}" y1="{850}" x2="{x}" y2="{880 if k % 5 else 900}" stroke="{BLK}" stroke-width="6" stroke-linecap="round"/>'
    out += grp(190, 960, pop(t, 0.3), txt(190, 975, "少ない", 44)) + grp(890, 960, pop(t, 0.3), txt(890, 975, "多い", 44))
    mx = 540 + 300 * math.sin(t * 1.7)
    out += f'<polygon points="{mx-34:.1f},770 {mx+34:.1f},770 {mx:.1f},838" fill="{PNK}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
    out += grp(mx, 660, pop(t, 0.4), f'<circle cx="{mx:.1f}" cy="660" r="86" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>' + txt(mx, 706, "？", 130, PNK))
    return out


def d3(t, T):
    out = head(t, "お年玉という名前でも", 80, "大金なら話は別", 110)
    s = 0.9 + 0.95 * prog(t, 0.3, 0.45 * T)
    out += bukuro(290, 775, RED, "お年玉", s * pop(t, 0.15), rot=3 * math.sin(t * 5))
    out += monster(790, 740 - 10 * abs(math.sin(t * 5)), PUR, t, 0.8 * pop(t, 0.5 * T))
    out += grp(790, 950, pop(t, 0.5 * T + 0.3), pill(790, 950, "贈与税", 46, 240))
    return out + grp(740, 575, pop(t, 0.62 * T), pill(740, 575, "年110万円をこえると", 44, 470, PNK))


def d4(t, T):
    out = head(t, "贈与税を払うのは", 84, "もらった人", 130)
    out += person(230, 760, BLU, 1.0 * pop(t, 0.15), "#999999") + grp(230, 955, pop(t, 0.3), pill(230, 955, "あげた人", 44, 250))
    out += person(830, 780, GRN, 0.86 * pop(t, 0.3)) + grp(830, 955, pop(t, 0.45), pill(830, 955, "もらった人", 44, 270, PNK))
    p = prog(t, 0.25 * T, 0.9)
    if 0 < p:
        x = 330 + 365 * p
        y = 760 - 150 * math.sin(math.pi * p)
        out += bukuro(x, y, RED, "お年玉", 0.5, rot=360 * p)
    return out + grp(830, 585, pop(t, 0.6 * T), pill(830, 585, "申告と納税", 44, 280))


def d5(t, T):
    out = head(t, "ふつうのお年玉は", 84, "安心して受け取ろう", 96)
    for k, (cx, col) in enumerate(((270, RED), (540, PNK), (810, BLU))):
        out += bukuro(cx, 690 - 24 * abs(math.sin(t * 6 + k * 0.8)), col, "お年玉", 0.72 * pop(t, 0.3 + k * 0.15))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["お年玉に、税金はかかる？", "ふつうの金額なら、ゼロ円です。"], cap="お年玉と贈与税のルール", draw=d0,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.45", "ding")]),
    dict(narr=["お祝い、お見舞い、香典も、ふつうの金額なら贈与税はかかりません。"], cap="ふつうの金額なら非課税",
         note="※国税庁 No.4405（社会通念上相当なもの）", draw=d1,
         sfx=[(0.0, "whoosh")] + [(0.25 + k * 0.5, "pop") for k in range(4)] + [("f0.62", "ding")]),
    dict(narr=["いくらまで、という金額の決まりはありません。", "目安は、世間の常識です。"], cap="目安は「世間の常識」", draw=d2,
         sfx=[(0.0, "whoosh"), (0.4, "pop"), ("f0.5", "tick")]),
    dict(narr=["ただし、常識をこえる大金は別。", "ほかの贈与と合わせて、年110万円をこえると贈与税の対象です。"], cap="大金は贈与税の対象に",
         note="※国税庁 No.4402（基礎控除110万円）", draw=d3,
         sfx=[(0.0, "whoosh"), (0.3, "swish"), ("f0.5", "pop"), ("f0.5+0.4", "chomp")]),
    dict(narr=["贈与税は、もらった人が払う税金です。"], cap="払うのはもらった人", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.25", "swish"), ("f0.6", "pop")]),
    dict(narr=["ふつうのお年玉なら、心配なし。", "フォローして、お金のしくみを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.3, "pop"), (0.45, "pop"), (0.6, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v066_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v066_otoshidama.mp4")
