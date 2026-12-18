"""#111 介護サービスの自己負担（原則1割・所得で2割/3割・月の上限・施設の食費と部屋代は別）
利用者負担：原則 費用の1割。一定以上の所得がある人は2割または3割（例：1万円分→1割1,000円・2割2,000円）。
  第2号被保険者（40〜64歳）は一律1割。負担割合証は8月1日〜翌年7月31日。
居宅サービスの区分支給限度基準額（月）：要介護5＝36,217単位（1単位10円で362,170円）。こえた分は全額自己負担。
施設サービス：サービス費の1割のほかに 居住費・食費・日常生活費 がかかる。
Sources (fetched 2026-12-18):
厚生労働省 介護サービス情報公表システム サービスにかかる利用料
  https://www.kaigokensaku.mhlw.go.jp/commentary/fee.html
厚生労働省 介護保険最新情報 Vol.1532（令和8年7月31日・利用者負担割合の判定）
  https://www.mhlw.go.jp/content/001737209.pdf
居宅介護サービス費等区分支給限度基準額（平成12年厚生省告示第33号）
  https://www.mhlw.go.jp/web/t_doc?dataId=82aa0267&dataType=0&pageNo=1"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

SKIN, GRY, TEA = "#FFD9B0", "#C9CDD2", "#18B7A0"


def blocks(t, t0, x=115, y=590, n=10, sz=74, gap=10):
    """Ten blocks = 1万円分. Nine turn teal (保険) one by one from the right; the first stays pink (自分)."""
    out, done = "", 0
    for k in range(n):
        tk = t0 + (n - 1 - k) * 0.12
        on = k > 0 and t >= tk
        done += on
        col = PNK if k == 0 else (TEA if on else GLD)
        s = 1 + 0.25 * (1 - clamp((t - tk) / 0.25)) if on else 1
        bx = x + k * (sz + gap)
        out += grp(bx + sz / 2, y + sz / 2, s, f'<rect x="{bx}" y="{y}" width="{sz}" height="{sz}" rx="12" fill="{col}" stroke="{BLK}" stroke-width="7"/>')
    return out, done


def helper(cx, cy, s=1.0, col=TEA):
    """A care worker: round head + apron body."""
    g = (f'<path d="M{cx-62} {cy+105} L{cx-62} {cy+30} Q{cx-62} {cy-14} {cx} {cy-14} Q{cx+62} {cy-14} {cx+62} {cy+30} L{cx+62} {cy+105} Z" fill="{col}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<rect x="{cx-30}" y="{cy+16}" width="60" height="70" rx="10" fill="{WHT}" stroke="{BLK}" stroke-width="6"/>'
         f'<path d="M{cx-12} {cy+50} l12 -14 l12 14 l-12 14 Z" fill="{PNK}"/>'
         f'<circle cx="{cx}" cy="{cy-56}" r="46" fill="{SKIN}" stroke="{BLK}" stroke-width="8"/>'
         f'<circle cx="{cx-15}" cy="{cy-60}" r="6" fill="{BLK}"/><circle cx="{cx+15}" cy="{cy-60}" r="6" fill="{BLK}"/>'
         f'<path d="M{cx-14} {cy-40} Q{cx} {cy-28} {cx+14} {cy-40}" fill="none" stroke="{BLK}" stroke-width="5" stroke-linecap="round"/>')
    return grp(cx, cy, s, g)


def hoken(cx, cy, s=1.0):
    g = (f'<rect x="{cx-105}" y="{cy-95}" width="210" height="200" rx="14" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
         f'<rect x="{cx-105}" y="{cy-95}" width="210" height="64" rx="14" fill="{TEA}" stroke="{BLK}" stroke-width="8"/>'
         + txt(cx, cy - 49, "介護保険", 42, WHT) + coin(cx, cy + 40, 44))
    return grp(cx, cy, s, g)


def bed(x, y):
    return (f'<rect x="{x}" y="{y+70}" width="150" height="36" rx="8" fill="{BLU}" stroke="{BLK}" stroke-width="7"/>'
            f'<rect x="{x+6}" y="{y+44}" width="50" height="30" rx="10" fill="{WHT}" stroke="{BLK}" stroke-width="6"/>'
            f'<line x1="{x}" y1="{y+20}" x2="{x}" y2="{y+130}" stroke="{BLK}" stroke-width="9" stroke-linecap="round"/>'
            f'<line x1="{x+150}" y1="{y+60}" x2="{x+150}" y2="{y+130}" stroke="{BLK}" stroke-width="9" stroke-linecap="round"/>')


def bowl(x, y, t):
    st = "".join(f'<path d="M{x+45+k*30} {y+22-6*math.sin(t*4+k)} q10 -14 0 -28" fill="none" stroke="{BLK}" stroke-width="5" stroke-linecap="round" opacity="0.5"/>' for k in range(3))
    return (st + f'<path d="M{x+18} {y+62} Q{x+75} {y+10} {x+132} {y+62} Z" fill="{WHT}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M{x} {y+60} L{x+150} {y+60} Q{x+140} {y+130} {x+75} {y+130} Q{x+10} {y+130} {x} {y+60} Z" fill="{RED}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>')


def d0(t, T):
    out = head(t, "介護サービス1万円分", 88, "払うのは1,000円", 108)
    t0 = 0.3 * T
    b, done = blocks(t, t0)
    out += b
    out += grp(152, 715, pop(t, 0.2), pill(152, 715, "自分", 40, 130, PNK))
    out += grp(610, 715, pop(t, t0 + 1.1), pill(610, 715, "介護保険から 9割", 40, 440, TEA))
    val = 10000 - 1000 * done
    fin = done >= 9
    shake = 8 * math.sin(t * 40) * (1 - clamp((t - t0 - 1.1) / 0.5)) if fin else 0
    return out + txt(540 + shake, 925, f"{val:,}円", 170, PNK if fin else BLK)


def d1(t, T):
    out = head(t, "のこり9割は", 100, "介護保険が出す", 112)
    out += hoken(230, 730, pop(t, 0.15))
    out += helper(830, 740 - 8 * abs(math.sin(t * 5)), pop(t, 0.3))
    out += grp(830, 895, pop(t, 0.5), pill(830, 895, "サービスの費用", 36, 310))
    t0 = 0.35 * T
    if t > t0:
        for k in range(3):
            if (t - t0) * 0.8 < k / 3:
                continue
            ph = ((t - t0) * 0.8 - k / 3) % 1
            out += coin(360 + 360 * ph, 800 - 120 * math.sin(math.pi * ph), 36)
    out += grp(540, 580, pop(t, t0 + 0.3) * (1 + 0.03 * math.sin(t * 8)), pill(540, 580, "10のうち9", 54, 360, BLK, YEL))
    return out


def d2(t, T):
    out = head(t, "所得が多い人は", 96, "2割か3割", 140)
    rows = [("1割", 1, TEA, "1,000円", 0.08 * T), ("2割", 2, GLD, "2,000円", 0.45 * T), ("3割", 3, PNK, "3,000円", 0.62 * T)]
    out += grp(770, 570, pop(t, 0.15), pill(770, 570, "1万円分なら", 38, 300))
    for k, (lab, v, col, val, t0) in enumerate(rows):
        y = 615 + k * 128
        out += grp(170, y + 40, pop(t, t0, 0.3), txt(170, y + 62, lab, 66, BLK))
        out += hbar(250, y + 6, v * 130 * prog(t, t0 + 0.1, 0.5), col, 78)
        out += grp(250 + v * 130 + 130, y + 45, pop(t, t0 + 0.45, 0.3), txt(250 + v * 130 + 24, y + 66, val, 60, BLK, "start"))
    return out


def d3(t, T):
    out = head(t, "家で使うサービスは", 92, "月の上限あり", 126)
    t0 = 0.2 * T
    p = prog(t, t0, 0.42 * T)
    full = 760 * p
    lim = 560
    out += f'<rect x="130" y="660" width="760" height="100" rx="16" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    out += hbar(130, 660, min(full, lim), TEA, 100)
    if full > lim:
        out += hbar(130 + lim, 660, full - lim, PNK, 100)
        out += grp(790, 835, pop(t, t0 + 0.42 * T * 0.5) * (1 + 0.04 * math.sin(t * 9)), pill(790, 835, "全額 自分で", 44, 320, PNK))
    out += f'<line x1="{130+lim}" y1="620" x2="{130+lim}" y2="800" stroke="{BLK}" stroke-width="12" stroke-linecap="round"/>'
    out += grp(130 + lim, 590, pop(t, 0.25), txt(130 + lim, 602, "上限", 50, BLK))
    out += grp(410, 835, pop(t, t0 + 0.3), pill(410, 835, "1〜3割", 44, 250, TEA))
    out += grp(540, 950, pop(t, 0.5), txt(540, 965, "要介護5なら 月36万2,170円分", 46, BLK))
    return out


def d4(t, T):
    out = head(t, "施設に入ると", 100, "食費と部屋代は別", 104)
    t1, t2 = 0.25 * T, 0.45 * T
    out += grp(300, 690, pop(t, t1), card(110, 560, 380, 260, bowl(225, 590, t) + txt(300, 795, "食費", 64)), rot=2 * math.sin(t * 3))
    out += grp(780, 690, pop(t, t2), card(590, 560, 380, 260, bed(705, 580) + txt(780, 795, "部屋代", 64)), rot=-2 * math.sin(t * 3))
    out += grp(540, 690, pop(t, t2 + 0.1), txt(540, 715, "＋", 90, BLK))
    out += grp(540, 920, pop(t, 0.65 * T) * (1 + 0.03 * math.sin(t * 8)), pill(540, 920, "1割とは別にかかる", 52, 560, BLK, YEL))
    return out


def d5(t, T):
    out = head(t, "介護のお金は", 100, "割合と上限で決まる", 96)
    out += hoken(250, 690 - 14 * abs(math.sin(t * 5)), 0.8 * pop(t, 0.2))
    out += helper(540, 700 - 14 * abs(math.sin(t * 5 + 1)), 0.9 * pop(t, 0.3))
    out += grp(830, 690, pop(t, 0.4), card(740, 610, 180, 160, txt(830, 720, "1割", 80, PNK)), rot=4 * math.sin(t * 4))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["介護サービスを1万円分使っても、払うのは、原則1,000円です。"], cap="自己負担は原則1割", note="※介護保険のサービスの場合", draw=d0,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.3", "drop"), ("f0.3+1.1", "ding")]),
    dict(narr=["のこりの9割は、介護保険から出ます。"], cap="9割は介護保険から", draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.3, "pop"), ("f0.35", "tick"), ("f0.35+0.3", "pop")]),
    dict(narr=["ただし、所得が多い人は、2割か3割になります。"], cap="所得で割合が変わる", note="※65歳以上。40〜64歳の人は1割", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.08", "tick"), ("f0.45", "tick"), ("f0.62", "tick"), ("f0.62+0.45", "ding")]),
    dict(narr=["家で使うサービスには、月の上限があります。", "こえた分は、全額が自己負担です。"], cap="こえた分は全額自己負担", note="※要介護5・1単位10円の場合", draw=d3,
         sfx=[(0.0, "whoosh"), (0.25, "pop"), ("f0.2", "drop"), ("f0.41", "chomp")]),
    dict(narr=["施設に入ると、食費と部屋代は、べつにかかります。"], cap="食費と部屋代は別", note="※日常生活費も別にかかる", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.25", "pop"), ("f0.45", "pop"), ("f0.65", "ding")]),
    dict(narr=["介護のお金は、割合と上限で決まります。", "フォローして、お金のしくみを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.3, "pop"), (0.4, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v111_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v111_kaigofutan.mp4")
