"""#077 年次有給休暇 — 半年（出勤8割以上）で10日・6年半以上で年20日・パートも比例付与（週3日なら半年で5日）・年10日以上の人は年5日を会社が取得させる義務・時効2年。
Sources (fetched 2026-12-06):
厚生労働省 年次有給休暇とはどのような制度ですか。パートタイム労働者でも有休があると聞きましたが、本当ですか。（6か月・8割以上・付与日数の表・比例付与の表・時季の変更）
  https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/faq/kijyunhou_6_00001.html
厚生労働省 年5日の年次有給休暇の確実な取得 わかりやすい解説（年10日以上付与される労働者が対象・使用者の義務・時効2年・不利益取扱いの禁止）
  https://www.mhlw.go.jp/content/001140963.pdf
厚生労働省 WEBマガジン「年末年始は年次有給休暇を活用して、まったりと年の瀬を。」（2026年12月1日・パートやシフト制も要件を満たせば取得できる）
  https://www.mhlw.go.jp/stf/web_magazine/closeup/70.html"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#BBBBBB"


def day(x, y, s, on, label, col=PNK, size=None):
    """One calendar square (s x s) with a small top band. `on` = taken as paid leave."""
    g = f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{s*0.12:.0f}" fill="{col if on else WHT}" stroke="{BLK}" stroke-width="7"/>'
    g += f'<rect x="{x}" y="{y}" width="{s}" height="{s*0.22:.0f}" rx="{s*0.12:.0f}" fill="{BLK}"/>'
    return g + txt(x + s / 2, y + s * 0.61 + (size or s * 0.5) * 0.36, label, size or s * 0.5, WHT if on else BLK)


def check(cx, cy, s=1.0):
    return f'<path d="M{cx-26*s:.1f} {cy:.1f} L{cx-6*s:.1f} {cy+22*s:.1f} L{cx+30*s:.1f} {cy-24*s:.1f}" fill="none" stroke="{WHT}" stroke-width="{12*s:.0f}" stroke-linecap="round" stroke-linejoin="round"/>'


def d0(t, T):
    out = head(t, "休んでも給料が出る日", 84, "半年働くと10日", 110)
    step = 0.5 * T / 10
    for k in range(10):
        x, y = 129 + (k % 5) * 168, 590 + (k // 5) * 190
        on = t > 0.35 * T + k * step
        out += day(x, y, 150, on, "休" if on else str(k + 1))
    return out


def d1(t, T):
    out = head(t, "長くつとめると", 84, "最大で年20日", 110)
    v = [10, 11, 12, 14, 16, 18, 20]
    step = (0.7 * T - 0.5) / 7
    out += vbars(t, v, [f"{x}日" for x in v], x0=420, unit=17, step=step, hi=PNK)
    out += grp(220, 660, pop(t, 0.2), day(140, 580, 160, True, "休"))
    out += grp(220, 860, pop(t, 0.5 + 6 * step + 0.2), card(100, 780, 250, 170) + txt(225, 845, "6年半で", 46) + txt(225, 920, "20日", 70, PNK))
    return out


def d2(t, T):
    out = head(t, "パートやバイトも", 84, "もらえる", 130)
    for k, (lab, n) in enumerate((("週4日", 7), ("週3日", 5), ("週2日", 3), ("週1日", 1))):
        y = 600 + k * 104
        t0 = 0.08 * T + k * 0.16 * T
        hi = k == 1
        out += grp(210, y, pop(t, t0, 0.3), pill(210, y, lab, 44, 210, PNK if hi else BLK))
        for j in range(n):
            out += grp(375 + j * 62, y, pop(t, t0 + 0.15 + j * 0.05, 0.25), f'<rect x="{350+j*62}" y="{y-25}" width="50" height="50" rx="8" fill="{PNK if hi else BLU}" stroke="{BLK}" stroke-width="6"/>')
        out += grp(860, y, pop(t, t0 + 0.4, 0.3), txt(860, y + 22, f"{n}日", 62, PNK if hi else BLK))
    return out


def d3(t, T):
    out = head(t, "年10日以上の人は", 84, "年5日は必ず休む", 100)
    step = 0.3 * T / 5
    for k in range(10):
        x = 110 + k * 87
        on = k < 5 and t > 0.3 * T + k * step
        out += f'<rect x="{x}" y="620" width="78" height="110" rx="10" fill="{PNK if on else WHT}" stroke="{BLK}" stroke-width="7"/>'
        out += check(x + 39, 678) if on else txt(x + 39, 694, str(k + 1), 48)
    t1 = 0.3 * T + 5 * step
    br = (f'<path d="M114 752 L114 776 L532 776 L532 752" fill="none" stroke="{BLK}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>')
    out += grp(323, 764, pop(t, t1, 0.3), br)
    out += grp(540, 880, pop(t, t1 + 0.15), pill(540, 880, "会社が休ませる義務", 52, 600, PNK))
    return out


def d4(t, T):
    out = head(t, "ただし使わないと", 84, "2年で消える", 120)
    p = clamp((t - 0.3) / (0.55 * T))
    cx, top, mid, bot = 270, 590, 760, 930
    hg = f'<polygon points="{cx-110},{top} {cx+110},{top} {cx},{mid}" fill="{WHT}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
    hg += f'<polygon points="{cx},{mid} {cx-110},{bot} {cx+110},{bot}" fill="{WHT}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
    k = (1 - p) * 0.82
    if k > 0.02:
        hg += f'<polygon points="{cx-110*k:.1f},{mid-170*k:.1f} {cx+110*k:.1f},{mid-170*k:.1f} {cx},{mid}" fill="{GLD}"/>'
    h = 120 * p
    if h > 2:
        hg += f'<polygon points="{cx-104},{bot-4} {cx+104},{bot-4} {cx+104-110*h/170:.1f},{bot-4-h:.1f} {cx-104+110*h/170:.1f},{bot-4-h:.1f}" fill="{GLD}"/>'
    if 0 < p < 1:
        hg += f'<line x1="{cx}" y1="{mid}" x2="{cx}" y2="{bot-8}" stroke="{GLD}" stroke-width="8"/>'
    hg += f'<rect x="{cx-130}" y="{top-22}" width="260" height="26" rx="10" fill="{BLK}"/><rect x="{cx-130}" y="{bot-2}" width="260" height="26" rx="10" fill="{BLK}"/>'
    out += grp(cx, mid, pop(t, 0.15), hg)
    for j in range(6):
        x, y = 500 + (j % 3) * 158, 590 + (j // 3) * 160
        gone = p > (j + 1) / 6.5
        out += grp(x + 70, y + 70, pop(t, 0.25 + j * 0.06, 0.3), day(x, y, 140, not gone, "休" if not gone else "×", PNK), op=0.45 if gone else 1.0)
    out += grp(730, 950, pop(t, 0.3 + 0.55 * T), pill(730, 950, "時効は2年", 46, 340))
    return out


def d5(t, T):
    out = head(t, "残りの日数を", 90, "たしかめてみよう", 100)
    cal = (card(370, 550, 340, 290) + f'<rect x="370" y="550" width="340" height="70" rx="20" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>'
           + txt(540, 602, "有給休暇", 44, WHT) + txt(470, 760, "残り", 56))
    out += grp(540, 695, pop(t, 0.2), cal)
    out += grp(615, 740, pop(t, 0.4) * (1 + 0.1 * math.sin(t * 7)), txt(615, 785, "?日", 110, PNK))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["休んでも、給料が出る日。", "半年はたらくと、10日もらえます。"], cap="有給休暇は半年で10日", note="※出勤8割以上・週5日勤務などの場合", draw=d0,
         sfx=[(0.0, "whoosh")] + [(f"f{0.35+0.05*k:.2f}", "tick") for k in range(10)] + [("f0.88", "ding")]),
    dict(narr=["つとめる年数でふえて、6年半で、1年に、にじゅうにちになります。"], cap="6年半で年20日", note="※半年・1年半・2年半…と1年ごとにふえる", draw=d1,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.75", "ding")]),
    dict(narr=["パートやアルバイトも、もらえます。", "週3日なら、半年で5日。"], cap="週3日なら半年で5日", note="※週30時間未満の場合・半年後の日数", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.08", "pop"), ("f0.24", "pop"), ("f0.4", "pop"), ("f0.56", "pop")]),
    dict(narr=["1年に10日以上もらう人には、会社が1年に5日、休ませる義務があります。"], cap="年5日は会社の義務", draw=d3,
         sfx=[(0.0, "whoosh")] + [(f"f{0.3+0.06*k:.2f}", "tick") for k in range(5)] + [("f0.6+0.15", "ding")]),
    dict(narr=["ただし、使わないと2年で消えます。", "いそがしい時期は、会社が日をずらすことも。"], cap="使わないと2年で時効", note="※日の変更は事業に支障がある場合だけ", draw=d4,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.3, "swish"), ("f0.55+0.3", "pop")]),
    dict(narr=["残りの日数を、たしかめてみよう。", "フォローして、学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.4, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v077_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v077_yukyu.mp4")
