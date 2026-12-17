"""#108 国民負担率 — 国全体のかせぎ（国民所得）のうち、税と社会保障負担の割合。
国民負担率＝租税負担率＋社会保障負担率（租税負担及び社会保障負担を合わせた義務的な公的負担の国民所得に対する比率）
令和8年度（見通し）：国民負担率45.7%＝租税負担28.0%＋社会保障負担17.6%（端数処理で合計は一致しない）
令和7年度（実績見込み）46.1%／令和6年度（実績）46.7%／昭和45年度 24.3%
国税・地方税の全体（法人税・消費税などをふくむ）と社会保障負担の合計なので、個人の給料から引かれる割合とは別の数字。
Sources (fetched 2026-12-17):
財務省 令和8年度の国民負担率を公表します（令和8年3月5日）
  https://www.mof.go.jp/policy/budget/topics/futanritsu/20260305.html
財務省 国民負担率（対国民所得比）の推移
  https://www.mof.go.jp/policy/budget/topics/futanritsu/sy202603a.pdf
財務省 負担率に関する資料（国民負担率の定義）
  https://www.mof.go.jp/tax_policy/summary/condition/a04.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

NOTE = "※令和8年度の見通し（財務省）"
BRN = "#C98B4B"


def pie(cx, cy, r, frac, col):
    """White disc with a coloured slice of `frac` (0..1) starting at 12 o'clock, clockwise."""
    g = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    if frac > 0.001:
        a = 2 * math.pi * min(frac, 0.999)
        x, y = cx + r * math.sin(a), cy - r * math.cos(a)
        g += (f'<path d="M{cx} {cy} L{cx} {cy-r} A{r} {r} 0 {1 if frac > 0.5 else 0} 1 {x:.1f} {y:.1f} Z" '
              f'fill="{col}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>')
    return g


def office(cx, cy, s=1.0):
    g = f'<rect x="{cx-60}" y="{cy-75}" width="120" height="150" rx="6" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
    for r in range(2):
        for c in range(2):
            g += f'<rect x="{cx-40+c*48}" y="{cy-55+r*46}" width="30" height="28" fill="{BLU}" stroke="{BLK}" stroke-width="4"/>'
    g += f'<rect x="{cx-16}" y="{cy+35}" width="32" height="40" fill="{BLK}"/>'
    return grp(cx, cy, s, g)


def bag(cx, cy, s=1.0):
    g = (f'<path d="M{cx-28} {cy-40} Q{cx-28} {cy-88} {cx} {cy-88} Q{cx+28} {cy-88} {cx+28} {cy-40}" fill="none" stroke="{BLK}" stroke-width="8"/>'
         f'<path d="M{cx-58} {cy-45} L{cx+58} {cy-45} L{cx+68} {cy+72} L{cx-68} {cy+72} Z" fill="{PNK}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
         + txt(cx, cy + 40, "10%", 44, WHT))
    return grp(cx, cy, s, g)


def d0(t, T):
    out = head(t, "日本のかせぎ100円のうち", 72, "約46円は税と保険料", 96)
    t0 = 0.3 * T
    p = prog(t, t0, 1.2)
    out += pie(290, 770, 180, 0.457 * p, PNK)
    out += txt(735, 720, "国民負担率", 58, BLK)
    shake = 8 * math.sin(t * 40) * (1 - clamp((t - t0 - 1.2) / 0.5)) if t > t0 + 1.2 else 0
    out += txt(735 + shake, 870, f"{45.7 * p:.1f}%", 120, PNK if p >= 1 else BLK)
    return out


def d1(t, T):
    out = head(t, "中身は2つ", 100, "税金と社会保険料", 110)
    x0, y0, u = 120, 590, 8.4
    out += f'<rect x="{x0}" y="{y0}" width="840" height="120" rx="16" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    ta, tb = 0.2 * T, 0.55 * T
    wa, wb = 28.0 * u * prog(t, ta, 0.7), 17.6 * u * prog(t, tb, 0.7)
    out += hbar(x0, y0, wa, RED, 120) + (hbar(x0 + 28.0 * u, y0, wb, GRN, 120) if wb > 0 else "")
    out += grp(730, 650, pop(t, tb + 0.8), txt(790, 668, "のこり", 46, BLK))
    out += monster(250, 850 - 8 * abs(math.sin(t * 5)), RED, t, 0.45 * pop(t, ta))
    out += grp(480, 850, pop(t, ta + 0.4), txt(360, 838, "税金", 46, BLK, "start") + txt(360, 912, "約28円", 68, RED, "start"))
    out += monster(690, 850 - 8 * abs(math.sin(t * 5 + 1)), GRN, t + 0.3, 0.45 * pop(t, tb))
    out += grp(880, 850, pop(t, tb + 0.4), txt(780, 838, "社会保険料", 40, BLK, "start") + txt(780, 912, "約18円", 68, GRN, "start"))
    return out


def d2(t, T):
    out = head(t, "昭和45年度は", 100, "24.3%だった", 130)
    base, u = 990, 8.0
    out += f'<line x1="150" y1="{base}" x2="930" y2="{base}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    for cx, v, col, lab, t0 in ((300, 24.3, BLK, "昭和45年度", 0.15 * T), (640, 45.7, PNK, "令和8年度", 0.5 * T)):
        h = v * u * prog(t, t0, 0.8)
        if h > 0:
            out += f'<rect x="{cx-85}" y="{base-h:.1f}" width="170" height="{h:.1f}" rx="8" fill="{col}" stroke="{BLK}" stroke-width="6"/>'
        out += grp(cx, base - v * u - 40, pop(t, t0 + 0.6, 0.3), txt(cx, base - v * u - 20, f"{v}%", 64, col))
        out += grp(cx, base - 40, pop(t, t0 + 0.2, 0.3), txt(cx, base - 22, lab, 30, WHT))
    out += grp(850, 760, pop(t, 0.5 * T + 1.0) * (1 + 0.04 * math.sin(t * 8)), pill(850, 760, "約1.9倍", 48, 250, PNK))
    return out


def d3(t, T):
    out = head(t, "ただし", 100, "給料の46%ではない", 100)
    items = [(office, "会社の税金", 0.2 * T), (bag, "消費税", 0.4 * T), (None, "給料の税など", 0.6 * T)]
    for k, (fn, lab, t0) in enumerate(items):
        x = 100 + k * 300
        inner = card(x, 560, 280, 300)
        inner += fn(x + 140, 680) if fn else icon("wallet", x + 75, 600)
        inner += txt(x + 140, 825, lab, 40, BLK)
        out += grp(x + 140, 710, pop(t, t0), inner)
    out += grp(540, 935, pop(t, 0.6 * T + 0.5) * (1 + 0.03 * math.sin(t * 8)), pill(540, 935, "ぜんぶ合わせた 国全体の数字", 46, 720, BLK, YEL))
    return out


def d4(t, T):
    out = head(t, "数字の意味を", 100, "知っておこう", 130)
    out += grp(300, 700, pop(t, 0.2), pie(300, 700, 130, 0.457, PNK), rot=10 * math.sin(t * 3))
    for k, col in enumerate((RED, GRN)):
        cx = 620 + k * 220
        out += monster(cx, 700 - 20 * abs(math.sin(t * 6 + k)), col, t + k * 0.2, 0.6 * pop(t, 0.35 + k * 0.15))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["日本全体のかせぎ、100円のうち約46円は、税金と社会保険料です。"], cap="国民負担率 45.7%", note=NOTE, draw=d0,
         sfx=[(0.0, "whoosh"), ("f0.3", "drop"), ("f0.3+1.2", "ding")]),
    dict(narr=["これを、国民負担率といいます。", "税金が約28円、社会保険料が約18円。"], cap="税28円＋保険料18円", note=NOTE, draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.2", "tick"), ("f0.55", "tick"), ("f0.55+0.4", "chomp")]),
    dict(narr=["昭和45年度は、24.3パーセント。", "いまは、その約1.9倍です。"], cap="55年ほどで約1.9倍", note="※45.7÷24.3で計算", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.15", "tick"), ("f0.5", "tick"), ("f0.5+1.0", "ding")]),
    dict(narr=["ただし、給料から46パーセント引かれる、という意味ではありません。", "会社の税金や消費税もふくめた、国全体の数字です。"],
         cap="国全体でみた数字", note="※国民所得に対する割合", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.2", "pop"), ("f0.4", "pop"), ("f0.6", "pop"), ("f0.6+0.5", "ding")]),
    dict(narr=["数字の意味を、知っておこう。", "フォローして、お金のしくみを学ぼう。"], cap="フォローして学ぼう", draw=d4,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.35, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v108_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v108_futanritsu.mp4")
