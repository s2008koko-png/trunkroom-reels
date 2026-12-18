"""#112 離婚時の年金分割（厚生年金の記録を分ける・上限50%・3号分割は2分の1・請求が必要・期限5年）
分割の対象：婚姻期間中の厚生年金記録（標準報酬月額・標準賞与額）。国民年金の老齢基礎年金等には影響なし。
合意分割：按分割合を当事者の合意または裁判手続きで定める。按分割合の上限は50%。
3号分割：平成20年4月1日以後の婚姻期間中の第3号被保険者期間。合意は不要で2分の1ずつ。
請求しないと標準報酬は変更されない（年金事務所に請求）。
請求期限：離婚等をした日の翌日から5年（令和8年4月1日前に離婚等をした場合は2年）。
Sources (fetched 2026-12-18):
日本年金機構 離婚時の年金分割
  https://www.nenkin.go.jp/service/jukyu/seido/kyotsu/rikon/20140421-04.html
日本年金機構 離婚時の厚生年金の分割（合意分割制度）
  https://www.nenkin.go.jp/service/jukyu/seido/kyotsu/rikon/20140421-02.html
日本年金機構 離婚時の年金分割の請求期限が改正されました
  https://www.nenkin.go.jp/tokusetsu/rikonbunkatsukaisei.html
日本年金機構 パンフレット 離婚時の年金分割について
  https://www.nenkin.go.jp/service/pamphlet/kyufu.files/5-1.pdf"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

SKIN, LAV, ORG = "#FFD9B0", "#B9A7F0", "#FF9F1C"


def person(cx, cy, col, s=1.0):
    g = (f'<path d="M{cx-60} {cy+100} L{cx-60} {cy+28} Q{cx-60} {cy-14} {cx} {cy-14} Q{cx+60} {cy-14} {cx+60} {cy+28} L{cx+60} {cy+100} Z" fill="{col}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<circle cx="{cx}" cy="{cy-54}" r="44" fill="{SKIN}" stroke="{BLK}" stroke-width="8"/>'
         f'<circle cx="{cx-14}" cy="{cy-58}" r="6" fill="{BLK}"/><circle cx="{cx+14}" cy="{cy-58}" r="6" fill="{BLK}"/>')
    return grp(cx, cy, s, g)


def note_(x, y, w, col, label="", h=90, size=40):
    """A slab of pension record."""
    if w <= 0:
        return ""
    g = f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="12" fill="{col}" stroke="{BLK}" stroke-width="7"/>'
    for k in range(1, int(w // 60)):
        g += f'<line x1="{x+k*60:.1f}" y1="{y+h-26:.1f}" x2="{x+k*60:.1f}" y2="{y+h-7:.1f}" stroke="{BLK}" stroke-width="4" opacity="0.35"/>'
    return g + (txt(x + w / 2, y + h / 2 + size * 0.36 - 6, label, size, BLK) if label else "")


def d0(t, T):
    out = head(t, "離婚したら 年金の記録を", 78, "最大 半分に分けられる", 86)
    t0 = 0.4 * T
    p = prog(t, t0, 0.9)
    out += person(270, 850, BLU, pop(t, 0.15)) + person(810, 850, LAV, pop(t, 0.25))
    # one slab of record that splits in two and drifts to above each person
    out += note_(300 - 150 * p, 590 + 30 * p, 240, ORG, "記録", size=44)
    out += note_(540 + 150 * p, 590 + 30 * p, 240, ORG, "記録", size=44)
    if p < 0.05:
        out += f'<line x1="540" y1="570" x2="540" y2="720" stroke="{PNK}" stroke-width="10" stroke-dasharray="18 14" opacity="{0.4+0.6*abs(math.sin(t*6)):.2f}"/>'
    out += grp(540, 610, pop(t, t0 + 0.8) * (1 + 0.04 * math.sin(t * 9)), pill(540, 650, "半分ずつ", 50, 270, PNK))
    return out


def d1(t, T):
    out = head(t, "分けるのは", 100, "厚生年金だけ", 126)
    t0 = 0.3 * T
    p = prog(t, t0, 0.8)
    # 2-storey pension house: 1F stays whole, 2F splits
    out += grp(540, 880, pop(t, 0.15), note_(200, 830, 680, GRN, "国民年金", 110, 52))
    out += grp(540, 720, pop(t, 0.3), note_(200 - 40 * p, 690, 335, ORG, "厚生年金", 110, 50) + note_(545 + 40 * p, 690, 335, ORG, "厚生年金", 110, 50))
    out += grp(540, 600, pop(t, t0 + 0.6), pill(540, 600, "ここだけ分ける", 46, 400, PNK))
    out += grp(540, 970, pop(t, 0.62 * T), txt(540, 985, "↑ 1階はそのまま", 42, BLK))
    return out


def d2(t, T):
    out = head(t, "割合は話し合い", 100, "上限は50%", 136)
    t0 = 0.3 * T
    p = prog(t, t0, 0.5 * T)
    frac = 0.5 * p
    x0, wid = 140, 800
    out += f'<rect x="{x0}" y="700" width="{wid}" height="100" rx="16" fill="{BLU}" stroke="{BLK}" stroke-width="8"/>'
    out += hbar(x0, 700, wid * frac, LAV, 100)
    out += f'<line x1="{x0+wid/2}" y1="660" x2="{x0+wid/2}" y2="840" stroke="{PNK}" stroke-width="12" stroke-linecap="round"/>'
    kx = x0 + wid * frac
    out += f'<polygon points="{kx-26:.1f},650 {kx+26:.1f},650 {kx:.1f},694" fill="{BLK}"/>'
    out += txt(kx, 630, f"{int(round(frac*100))}%", 76, PNK if p >= 1 else BLK)
    out += grp(540, 915, pop(t, t0 + 0.5 * T), pill(540, 915, "ここでストップ", 50, 420, PNK))
    out += txt(250, 765, "もらう側", 40, BLK) if frac > 0.3 else ""
    return out


def d3(t, T):
    out = head(t, "扶養だった期間は", 96, "合意なしで半分", 116)
    t0 = 0.4 * T
    p = prog(t, t0, 0.7)
    out += person(190, 790, BLU, pop(t, 0.15)) + person(890, 790, LAV, pop(t, 0.25))
    out += grp(890, 935, pop(t, 0.4), pill(890, 935, "扶養", 38, 150))
    out += note_(290, 640, 480 - 240 * p, ORG, "記録" if p < 0.3 else "半分", 100, 46)
    if p > 0:
        out += note_(530 + 20 * p, 640 + 110 * p, 240, ORG, "半分", 100, 46)
    out += grp(540, 580, pop(t, t0 + 0.6) * (1 + 0.03 * math.sin(t * 8)), pill(540, 580, "話し合い いらない", 46, 470, BLK, YEL))
    return out


def d4(t, T):
    out = head(t, "ただし 請求が必要", 100, "期限は5年", 140)
    t0 = 0.4 * T
    out += grp(540, 580, pop(t, 0.2), txt(540, 595, "離婚の翌日から", 50, BLK))
    for k in range(5):
        tk = t0 + k * 0.28
        on = t >= tk
        s = 1 + 0.2 * (1 - clamp((t - tk) / 0.25)) if on else 1
        x = 130 + k * 168
        out += grp(x + 74, 700, s, f'<rect x="{x}" y="630" width="148" height="140" rx="16" fill="{PNK if on else WHT}" stroke="{BLK}" stroke-width="8"/>'
                   + txt(x + 74, 728, f"{k+1}年", 60, WHT if on else BLK))
    out += grp(540, 890, pop(t, t0 + 1.5) * (1 + 0.03 * math.sin(t * 8)), pill(540, 890, "自動では分かれない", 52, 560, BLK, YEL))
    return out


def d5(t, T):
    out = head(t, "請求しないと", 100, "分けられない", 126)
    out += person(250, 720 - 14 * abs(math.sin(t * 5)), BLU, 0.85 * pop(t, 0.2))
    out += person(830, 720 - 14 * abs(math.sin(t * 5 + 1)), LAV, 0.85 * pop(t, 0.3))
    out += grp(540, 690, pop(t, 0.4), note_(400, 640, 135, ORG, "", 90) + note_(545, 640, 135, ORG, "", 90), rot=3 * math.sin(t * 4))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["離婚すると、結婚していた間の年金の記録を、2人で分けられます。"], cap="離婚時の年金分割", draw=d0,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.4", "swish"), ("f0.4+0.8", "ding")]),
    dict(narr=["分けるのは、厚生年金の記録だけ。", "国民年金の分は、変わりません。"], cap="国民年金は変わらない", draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.3, "pop"), ("f0.3", "swish"), ("f0.62", "tick")]),
    dict(narr=["割合は、2人の話し合いで決めます。", "上限は半分です。"], cap="上限は50%", note="※合意できないときは裁判所が決める", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.3", "drop"), ("f0.8", "ding")]),
    dict(narr=["扶養に入っていた期間は、合意がなくても、半分に分けられます。"], cap="3号分割は2分の1", note="※平成20年4月以後の第3号の期間", draw=d3,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.4", "swish"), ("f0.4+0.6", "pop")]),
    dict(narr=["ただし、自動では分かれません。", "請求の期限は、離婚の翌日から5年です。"], cap="請求の期限は5年", note="※令和8年3月までの離婚は2年", draw=d4,
         sfx=[(0.0, "whoosh"), (0.2, "pop")] + [(f"f0.4+{k*0.28:.2f}", "tick") for k in range(5)] + [("f0.4+1.5", "ding")]),
    dict(narr=["請求しないと、分けられない記録です。", "フォローして、お金のしくみを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.3, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v112_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v112_nenkinbunkatsu.mp4")
