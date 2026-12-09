"""#086 再就職手当 — 雇用保険の基本手当（失業手当）の受給資格がある人が早く安定した職業に就くと支給・支給残日数が所定給付日数の3分の2以上→残日数×70%×基本手当日額／3分の1以上→60%・3分の1未満は対象外・計算例 5,000円×60日×70%＝210,000円・主な条件：1年をこえて雇用される見込み／離職前の事業主への再就職でない／待期のあとの就職 など・申請は就職日の翌日から1か月以内。
Sources (fetched 2026-12-09):
ハローワークインターネットサービス 就職促進給付（再就職手当の給付率・計算式）
  https://www.hellowork.mhlw.go.jp/insurance/insurance_stepup.html
厚生労働省 東京ハローワーク 就職促進給付に関するQ&A（支給要件8項目）
  https://jsite.mhlw.go.jp/tokyo-hellowork/kakushu_jouhou/koyouhoken/koyouhoken/QA/syuusyokusokusinnkyuufu_QA.html
厚生労働省 北海道ハローワーク 再就職手当Q&A（申請は就職日の翌日から1か月以内）
  https://jsite.mhlw.go.jp/hokkaido-hellowork/list/sapporo/menuflame/1629_qanda/11.html"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#BBBBBB"


def blocks(t, n_on, x0=120, y=600, n=9, w=84, h=110, t0=0.15, col=GLD):
    """Row of n day-blocks (the benefit days); the first n_on are still left (coloured)."""
    out = ""
    for k in range(n):
        x = x0 + k * (w + 10)
        on = k < n_on
        b = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{col if on else WHT}" stroke="{BLK}" stroke-width="7"/>'
        if on:
            b += txt(x + w / 2, y + h / 2 + 20, "¥", 56)
        out += grp(x + w / 2, y + h / 2, pop(t, t0 + k * 0.04, 0.25), b)
    return out


def bag(cx, cy, s=1.0):
    """Original money bag ~200x220."""
    g = (f'<path d="M{cx-40} {cy-80} L{cx+40} {cy-80} L{cx+26} {cy-48} Q{cx+110} {cy+10} {cx+88} {cy+88} Q{cx} {cy+128} {cx-88} {cy+88} Q{cx-110} {cy+10} {cx-26} {cy-48} Z" '
         f'fill="{GLD}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<rect x="{cx-36}" y="{cy-60}" width="72" height="18" rx="8" fill="{PNK}" stroke="{BLK}" stroke-width="5"/>'
         + txt(cx, cy + 62, "¥", 96))
    return grp(cx, cy, s, g)


def d0(t, T):
    out = head(t, "早く再就職すると", 88, "残りの最大70%が出る", 88)
    out += grp(540, 568, pop(t, 0.15, 0.3), txt(120, 580, "失業手当の残り", 42, BLK, "start"))
    tf = 0.4 * T
    for k in range(10):
        x = 112 + k * 86
        fly = prog(t, tf + k * 0.08, 0.5) if k < 7 else 0   # 7 of 10 remaining blocks = 70% fly into the bag
        if fly <= 0:
            b = f'<rect x="{x}" y="610" width="76" height="110" rx="12" fill="{GLD}" stroke="{BLK}" stroke-width="7"/>' + txt(x + 38, 685, "¥", 52)
            out += grp(x + 38, 665, pop(t, 0.15 + k * 0.04, 0.25), b)
        elif fly < 1:
            cx, cy = x + 42 + (760 - x - 42) * fly, 665 + (880 - 665) * fly - 60 * math.sin(math.pi * fly)
            out += coin(cx, cy, 34)
        else:
            out += f'<rect x="{x}" y="610" width="76" height="110" rx="12" fill="{WHT}" stroke="{BLK}" stroke-width="7" stroke-dasharray="12 10"/>'
    done = prog(t, tf + 0.9, 0.3)
    out += bag(760, 870, pop(t, 0.3) * (1 + 0.1 * done * abs(math.sin(t * 6))))
    out += grp(500, 870, pop(t, tf + 0.9), pill(500, 870, "まとめて", 50, 250, PNK))
    return out


def d1(t, T):
    out = head(t, "残りが多いほど", 88, "率が高い", 130)
    rows = [("残り3分の2以上", 70, PNK, 0.12 * T), ("残り3分の1以上", 60, BLU, 0.55 * T)]
    for k, (lab, v, col, t0) in enumerate(rows):
        y = 560 + k * 215
        out += grp(300, y + 22, pop(t, t0, 0.3), txt(120, y + 40, lab, 50, BLK, "start"))
        w = v * 8.2 * prog(t, t0 + 0.15, 0.7)
        out += hbar(120, y + 62, w, col, 90)
        out += grp(120 + v * 8.2 + 100, y + 107, pop(t, t0 + 0.8, 0.3), txt(120 + v * 8.2 + 24, y + 138, f"{v}%", 84, col, "start"))
    return out


def d2(t, T):
    out = head(t, "たとえば", 88, "60日残して就職", 108)
    parts = [("5,000円", "1日あたり", 0.1 * T), ("60日", "残り", 0.3 * T), ("70%", "率", 0.5 * T)]
    for k, (v, lab, t0) in enumerate(parts):
        x = 100 + k * 300
        c = card(x, 560, 270, 170, txt(x + 135, 615, lab, 36) + txt(x + 135, 700, v, 54, PNK if k == 2 else BLK))
        out += grp(x + 135, 645, pop(t, t0), c)
        if k:
            out += grp(x - 15, 645, pop(t, t0 + 0.15, 0.25), f'<circle cx="{x-15}" cy="645" r="32" fill="{PNK}" stroke="{BLK}" stroke-width="6"/>' + txt(x - 15, 663, "×", 50, WHT))
    te = 0.68 * T
    p = prog(t, te, 0.9)
    out += grp(540, 880, pop(t, te, 0.3), txt(540, 930, f"＝ {int(round(21 * p))}万円", 150, PNK if p >= 1 else BLK))
    return out


def d3(t, T):
    out = head(t, "もらうには", 88, "条件がある", 124)
    items = [("1年をこえて働く見込み", GRN, "○", 0.12 * T), ("手続きから7日たった後", GRN, "○", 0.36 * T), ("前と同じ会社への再就職", PNK, "×", 0.62 * T)]
    for k, (lab, col, mark, t0) in enumerate(items):
        y = 545 + k * 150
        c = card(100, y, 880, 128, f'<circle cx="170" cy="{y+64}" r="44" fill="{col}" stroke="{BLK}" stroke-width="6"/>' + txt(170, y + 86, mark, 62, WHT)
                 + txt(240, y + 84, lab, 50 if len(lab) < 13 else 46, BLK, "start"))
        out += grp(540, y + 64, pop(t, t0), c)
    return out


def d4(t, T):
    out = head(t, "残りが3分の1未満", 84, "だと出ない", 124)
    left = 9 - int(7 * prog(t, 0.1 * T, 1.2) + 0.001)
    out += grp(540, 568, pop(t, 0.15, 0.3), txt(120, 580, "失業手当の残り", 42, BLK, "start"))
    out += blocks(t, left, y=610, col=GLD if left >= 3 else GRY)
    lx = 120 + 3 * 94 - 5
    out += f'<line x1="{lx}" y1="595" x2="{lx}" y2="760" stroke="{PNK}" stroke-width="10" stroke-dasharray="18 12"/>' + grp(lx, 800, pop(t, 0.3), txt(lx, 812, "3分の1", 40, PNK))
    out += grp(770, 800, pop(t, 0.1 * T + 1.3), pill(770, 800, "対象外", 52, 260, PNK), rot=-5)
    c = card(180, 860, 720, 124, txt(540, 942, "申請は1か月以内", 60))
    out += grp(540, 922, pop(t, 0.58 * T), c)
    return out


def d5(t, T):
    out = head(t, "早い再就職には", 88, "再就職手当", 124)
    out += bag(300, 700 - 16 * abs(math.sin(t * 5)), 0.8 * pop(t, 0.25))
    for k in range(4):
        x = 500 + k * 110
        out += grp(x, 700, pop(t, 0.35 + k * 0.1, 0.3), coin(x, 700 - 16 * abs(math.sin(t * 5 + k * 0.7 + 1)), 46))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["失業手当をもらいきる前に就職すると、残りの最大70パーセントが出ます。"], cap="名前は「再就職手当」", draw=d0,
         sfx=[(0.0, "whoosh"), ("f0.4", "swish"), ("f0.4+0.9", "ding")]),
    dict(narr=["残りが、さんぶんのに以上なら70パーセント。", "さんぶんのいち以上なら60パーセント。"], cap="残り日数で率が変わる", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.12", "tick"), ("f0.12+0.8", "pop"), ("f0.55", "tick"), ("f0.55+0.8", "pop")]),
    dict(narr=["1日5,000円、残り60日なら、21万円です。"], cap="5,000円×60日×70%", note="※基本手当日額5,000円・所定90日・残り60日の例", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.1", "pop"), ("f0.3", "pop"), ("f0.5", "pop"), ("f0.68", "drop"), ("f0.68+0.9", "ding")]),
    dict(narr=["条件は、1年をこえて働く見込み。", "前と同じ会社は、対象外です。"], cap="主な条件", note="※ほかにも条件あり・くわしくはハローワークへ", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.12", "pop"), ("f0.36", "pop"), ("f0.62", "pop")]),
    dict(narr=["残りが、さんぶんのいち未満だと出ません。", "申請は、就職から1か月以内。"], cap="申請は1か月以内", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.1", "drop"), ("f0.1+1.3", "pop"), ("f0.58", "ding")]),
    dict(narr=["早く決まったら、再就職手当。", "フォローして、お金の仕組みを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.25, "pop"), (0.45, "pop"), (0.65, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v086_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v086_saishushoku.mp4")
