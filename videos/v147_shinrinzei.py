"""#147 森林環境税（年1,000円）
総務省「森林環境税及び森林環境譲与税」:
・森林環境税は、国内に住所のある個人に対して課税される国税。
・市町村が、個人住民税均等割と併せて 1人年額1,000円を徴収する。（令和6年度から課税）
・税収の全額が、国から都道府県・市町村へ「森林環境譲与税」として譲与される。
・使途：市町村＝森林整備及びその促進に関する費用（間伐、人材育成・担い手確保、木材利用促進・普及啓発など）／
  都道府県＝森林整備を実施する市町村の支援等。使途はインターネット等で公表しなければならない。
・活用例に都市部（福岡市：庁舎等の木材利用、足立区：上流域自治体との連携）もある。
Sources (fetched 2026-12-30 JST):
総務省 森林環境税及び森林環境譲与税 https://www.soumu.go.jp/main_sosiki/jichi_zeisei/czaisei/czaisei_seido/150790_18.html
総務省 森林環境税及び森林環境譲与税の制度設計 https://www.soumu.go.jp/main_content/000771161.pdf"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

BRN, DGR, GRY = "#8B5A2B", "#1E9E63", "#D8D8D8"


def tree(cx, base, s=1.0, sway=0.0):
    """Simple original tree, ~150 wide x 240 tall at s=1, standing on y=base."""
    g = f'<rect x="{cx-14}" y="{base-70}" width="28" height="70" fill="{BRN}" stroke="{BLK}" stroke-width="6"/>'
    for k, (w, y0, h) in enumerate(((75, 60, 90), (62, 115, 80), (46, 165, 75))):
        g += f'<polygon points="{cx-w},{base-y0} {cx+w},{base-y0} {cx},{base-y0-h}" fill="{GRN if k % 2 == 0 else DGR}" stroke="{BLK}" stroke-width="6" stroke-linejoin="round"/>'
    return grp(cx, base, s, g, rot=sway)


def person(cx, cy, col=BLU):
    return (f'<path d="M{cx-48} {cy+70} Q{cx-48} {cy+6} {cx} {cy+6} Q{cx+48} {cy+6} {cx+48} {cy+70} Z" fill="{col}" stroke="{BLK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<circle cx="{cx}" cy="{cy-28}" r="32" fill="#FFD9B0" stroke="{BLK}" stroke-width="6"/>'
            f'<path d="M{cx-36} {cy-34} Q{cx} {cy-84} {cx+36} {cy-34} Z" fill="{YEL2}" stroke="{BLK}" stroke-width="6" stroke-linejoin="round"/>')


def logs(cx, cy):
    g = ""
    for dx, dy in ((-44, 30), (44, 30), (0, -32)):
        g += (f'<circle cx="{cx+dx}" cy="{cy+dy}" r="40" fill="#D9A066" stroke="{BLK}" stroke-width="6"/>'
              f'<circle cx="{cx+dx}" cy="{cy+dy}" r="20" fill="none" stroke="{BRN}" stroke-width="5"/><circle cx="{cx+dx}" cy="{cy+dy}" r="5" fill="{BRN}"/>')
    return g


def d0(t, T):
    out = head(t, "住民税といっしょに", 80, "年1,000円は森の税金", 86)
    t1 = 0.45 * T
    p = prog(t, t1, 0.8)
    out += f'<rect x="100" y="972" width="880" height="22" rx="11" fill="{BRN}" stroke="{BLK}" stroke-width="6"/>'
    for k, cx in enumerate((190, 365, 540, 715, 890)):
        big = 1 + 0.25 * prog(t, t1 + 0.7, 0.5) if k == 2 else 1
        out += tree(cx, 975, 0.95 * pop(t, 0.05 + k * 0.07, 0.3) * big, 3 * math.sin(t * 2.2 + k))
    x, y = 900 + (540 - 900) * p, 640 + (760 - 640) * p - 110 * math.sin(math.pi * p)
    out += grp(x, y, pop(t, 0.1, 0.25) * (1 - clamp((p - 0.85) / 0.15)), coin(x, y, 50))
    out += grp(400, 620, pop(t, 0.1), pill(400, 620, "1人 年1,000円", 56, 560, PNK))
    return out


def d1(t, T):
    out = head(t, "名前は", 76, "森林環境税", 130)
    out += tree(260, 960, 1.45 * pop(t, 0.15), 3 * math.sin(t * 2.5))
    out += grp(690, 650, pop(t, 0.3 * T), card(430, 570, 520, 160, txt(690, 678, "令和6年度から", 68, BLK)))
    out += grp(690, 860, pop(t, 0.6 * T) * (1 + 0.03 * math.sin(t * 8)), card(430, 780, 520, 160, txt(690, 888, "国の税金", 84, PNK)))
    return out


def d2(t, T):
    out = head(t, "集めるのは市町村", 84, "住民税とあわせて", 104)
    sheet = f'<rect x="110" y="550" width="500" height="440" rx="14" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>' + txt(360, 625, "住民税の通知", 50, BLK)
    sheet += f'<line x1="150" y1="655" x2="570" y2="655" stroke="{BLK}" stroke-width="5"/>'
    out += grp(360, 770, pop(t, 0.1), sheet)
    out += grp(360, 730, pop(t, 0.2 * T, 0.3), txt(150, 745, "均等割", 48, BLK, "start") + f'<line x1="330" y1="730" x2="570" y2="730" stroke="{GRY}" stroke-width="16" stroke-linecap="round"/>')
    t1 = 0.5 * T
    row = f'<rect x="130" y="800" width="460" height="150" rx="14" fill="{GRN}" stroke="{BLK}" stroke-width="6"/>' + txt(360, 858, "森林環境税", 50, WHT) + txt(360, 928, "1,000円", 62, WHT)
    out += grp(360, 875, pop(t, t1) * (1 + 0.03 * math.sin(t * 8)), row)
    hall = (f'<rect x="690" y="700" width="240" height="200" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
            f'<polygon points="670,704 810,610 950,704" fill="{BLU}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>')
    for k in range(3):
        hall += f'<rect x="{722+k*68}" y="740" width="40" height="160" fill="{GRY}" stroke="{BLK}" stroke-width="5"/>'
    out += grp(810, 760, pop(t, 0.15), hall) + grp(810, 950, pop(t, 0.3), pill(810, 950, "市町村", 46, 240))
    q = prog(t, t1 + 0.5, 0.8)
    x, y = 590 + (810 - 590) * q, 875 + (800 - 875) * q - 120 * math.sin(math.pi * q)
    if t > t1 + 0.5:
        out += grp(x, y, 1 - clamp((q - 0.85) / 0.15), coin(x, y, 40))
    return out


def d3(t, T):
    out = head(t, "集めたお金は", 80, "全額 自治体へ配る", 100)
    out += grp(540, 610, pop(t, 0.1), card(390, 545, 300, 130, txt(540, 640, "国", 84, BLK)))
    for k, (cx, lab) in enumerate(((290, "都道府県"), (790, "市町村"))):
        out += grp(cx, 900, pop(t, 0.25 + k * 0.15), card(cx - 190, 830, 380, 150, txt(cx, 932, lab, 68, PNK)))
        for j in range(3):
            ph = ((t - 0.25 * T) * 0.9 - j / 3 - k * 0.15) % 1
            if t < 0.25 * T:
                continue
            x, y = 540 + (cx - 540) * ph, 690 + (810 - 690) * ph ** 1.6
            out += grp(x, y, min(1, ph * 6, (1 - ph) * 6), coin(x, y, 34))
    out += grp(540, 760, pop(t, 0.5 * T) * (1 + 0.04 * math.sin(t * 8)), pill(540, 760, "全額", 60, 220, PNK))
    return out


def d4(t, T):
    out = head(t, "使い道は", 76, "森を守ること", 120)
    items = (("森の手入れ", lambda: tree(205, 735, 0.6) + tree(275, 745, 0.75)), ("人を育てる", lambda: person(540, 665)), ("木を使う", lambda: logs(840, 660)))
    for k, (lab, fn) in enumerate(items):
        x = 100 + k * 300
        t0 = 0.08 * T + k * 0.22 * T
        bob = 6 * math.sin(t * 4 + k * 2)
        inner = grp(x + 140, 660, 1, fn(), rot=bob * 0.5) + txt(x + 140, 835, lab, 46, BLK)
        out += grp(x + 140, 715, pop(t, t0), card(x, 550, 280, 330, inner))
    out += grp(540, 945, pop(t, 0.7 * T), pill(540, 945, "都市では木材の利用など", 44, 620, GRN))
    return out


def d5(t, T):
    out = head(t, "年1,000円は", 80, "森を守るお金", 120)
    for k, cx in enumerate((200, 370, 540, 710, 880)):
        out += tree(cx, 840, 0.8 * pop(t, 0.1 + k * 0.08, 0.3), 5 * math.sin(t * 3 + k))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["住民税といっしょに、毎年1,000円。", "森のための税金を、払っています。"], cap="森のための税金がある", note="※1人あたりの年額", draw=d0,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), ("f0.45", "swish"), ("f0.45+0.8", "ding")]),
    dict(narr=["名前は、森林環境税。", "令和6年度から始まった、国の税金です。"], cap="令和6年度からの国税", draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.3", "pop"), ("f0.6", "ding")]),
    dict(narr=["集めるのは、市町村。", "住民税の均等割とあわせて、1人1,000円です。"], cap="住民税とあわせて集める", draw=d2,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), ("f0.2", "tick"), ("f0.5", "pop"), ("f0.5+0.5", "swish")]),
    dict(narr=["集めたお金は、全額、都道府県と市町村に配られます。"], cap="全額を自治体へ配る", draw=d3,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), ("f0.25", "swish"), ("f0.5", "ding")]),
    dict(narr=["使い道は、森の手入れ、人を育てる、木を使う。", "都市では、木材の利用などに使われます。"], cap="使い道は公表される", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.08", "pop"), ("f0.3", "pop"), ("f0.52", "pop"), ("f0.7", "pop")]),
    dict(narr=["ねん、1,000円は、森を守るお金。", "フォローして、お金を学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), (0.3, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v147_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v147_shinrinzei.mp4")
