"""#149 振替休日と代休のちがい（割増賃金）
厚生労働省「振替休日と代休の違いは何か。」（労働基準法FAQ）:
・休日の振り替え＝あらかじめ休日と定められていた日を労働日とし、そのかわりに他の労働日を休日とすること。
  もとの休日は労働日になるので、その日に働いても「休日労働」にならず、休日労働の割増賃金の支払義務は発生しない。
・代休＝休日労働が行われたあとに、その代償として以後の特定の労働日を休みとするもの。前もって休日を振り替えたことにはならず、
  休日労働分の割増賃金を支払う必要がある。
厚生労働省 確かめよう労働条件「時間外・休日労働と割増賃金」:
・法定休日＝毎週少なくとも1回、または4週間を通じて4日以上（労基法35条）。法定休日に働かせたら35%以上の割増賃金。
・時間外労働は25%以上の割増賃金。
・休日を振り替えた結果、その週の労働時間が40時間をこえたら、こえた分に時間外の割増賃金が必要。
Sources (fetched 2026-12-30 JST):
厚労省 振替休日と代休の違いは何か。 https://www.mhlw.go.jp/bunya/roudoukijun/faq_kijyunhou_12.html
厚労省 確かめよう労働条件 時間外・休日労働と割増賃金 https://www.check-roudou.mhlw.go.jp/study/roudousya_jikangai.html"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#D8D8D8"
DAYS = "日月火水木金土"
CW, CX0, CY = 118, 127, 600   # calendar cell width, left edge, top
NOTE = "※法定休日に働いた場合"


def cal(t, t0=0.1):
    """Week strip: 7 day cells (header letter + empty body)."""
    out = ""
    for k, d in enumerate(DAYS):
        x = CX0 + k * CW
        cell = (f'<rect x="{x}" y="{CY}" width="{CW-8}" height="210" rx="12" fill="{WHT}" stroke="{BLK}" stroke-width="6"/>'
                f'<rect x="{x}" y="{CY}" width="{CW-8}" height="62" rx="12" fill="{PNK if k == 0 else BLK}"/>' + txt(x + (CW - 8) / 2, CY + 46, d, 40, WHT))
        out += grp(x + CW / 2, CY + 105, pop(t, t0 + k * 0.04, 0.25), cell)
    return out


def tile(k, lab, col, dx=0.0, dy=0.0, s=1.0, fg=WHT, size=40):
    cx = CX0 + k * CW + (CW - 8) / 2 + dx
    cy = CY + 136 + dy
    return grp(cx, cy, s, f'<rect x="{cx-50:.1f}" y="{cy-56:.1f}" width="100" height="112" rx="12" fill="{col}" stroke="{BLK}" stroke-width="5"/>' + txt(cx, cy + size * 0.36, lab, size, fg))


def d0(t, T):
    out = head(t, "休日出勤のかわりの休み", 76, "名前で給料が変わる", 98)
    t1 = 0.5 * T
    for k, (lab, col, res, rc) in enumerate((("振替休日", BLU, "割増なし", BLK), ("代休", RED, "35%以上", PNK))):
        x = 100 + k * 460
        bob = 8 * math.sin(t * 3 + k * 3.1)
        inner = pill(x + 210, 620, lab, 56, 340, col)
        n = 3 if k == 0 else 4
        for j in range(n):
            extra = k == 1 and j == 3
            s = pop(t, t1 + 0.3, 0.3) if extra else 1
            inner += grp(x + 210, 820 - j * 34, s, coin(x + 210, 820 - j * 34, 46, PNK if extra else GLD, WHT if extra else BLK))
        inner += grp(x + 210, 915, pop(t, t1 + k * 0.3), txt(x + 210, 932, ("+" if k else "") + res, 58, rc))
        out += grp(x + 210, 750 + bob, pop(t, 0.05 + k * 0.1), card(x, 545, 420, 420, inner))
    return out


def d1(t, T):
    out = head(t, "振替休日は", 80, "前もって入れかえる", 98)
    out += cal(t)
    t1 = 0.45 * T
    p = prog(t, t1, 0.8)
    for k in (1, 2, 4, 5):
        out += tile(k, "出勤", GRY, s=pop(t, 0.3 + k * 0.03, 0.25), fg=BLK)
    out += tile(6, "休", PNK, s=pop(t, 0.5, 0.25), size=56)
    arc = math.sin(math.pi * p)
    if p <= 0:
        out += tile(0, "休", PNK, s=pop(t, 0.3, 0.25), size=56) + tile(3, "出勤", GRY, s=pop(t, 0.4, 0.25), fg=BLK)
    else:
        out += tile(3, "出勤", BLU, dx=-3 * CW * p, dy=85 * arc)
        out += tile(0, "休", PNK, dx=3 * CW * p, dy=-120 * arc, size=56)
    out += grp(540, 950, pop(t, 0.15 * T) * (1 + 0.03 * math.sin(t * 8)), pill(540, 950, "休日の前に 決めておく", 50, 640, PNK))
    return out


def d2(t, T):
    out = head(t, "休日労働にならない", 88, "休日の割増なし", 120)
    out += grp(540, 600, pop(t, 0.1), txt(130, 618, "入れかえた日の賃金", 50, BLK, "start"))
    out += hbar(130, 650, 560 * prog(t, 0.3, 0.7), GLD, 100)
    out += grp(410, 700, pop(t, 0.9, 0.3), txt(410, 722, "ふつうの賃金", 52, BLK))
    t1 = 0.5 * T
    ghost = f'<rect x="700" y="650" width="196" height="100" rx="8" fill="none" stroke="{BLK}" stroke-width="6" stroke-dasharray="18 12"/>' + txt(798, 720, "+35%", 54, BLK)
    out += grp(798, 700, pop(t, t1), ghost)
    q = prog(t, t1 + 0.5, 0.3)
    if q > 0:
        out += f'<line x1="700" y1="640" x2="{700+196*q:.1f}" y2="{640+120*q:.1f}" stroke="{PNK}" stroke-width="16" stroke-linecap="round"/>'
        out += f'<line x1="896" y1="640" x2="{896-196*q:.1f}" y2="{640+120*q:.1f}" stroke="{PNK}" stroke-width="16" stroke-linecap="round"/>'
    out += grp(540, 880, pop(t, t1 + 0.8) * (1 + 0.03 * math.sin(t * 8)), pill(540, 880, "その日は「労働日」になる", 46, 660))
    return out


def d3(t, T):
    out = head(t, "代休は", 76, "働いたあとで休む", 104)
    out += cal(t)
    for k in (1, 2, 4, 5):
        out += tile(k, "出勤", GRY, s=pop(t, 0.3 + k * 0.03, 0.25), fg=BLK)
    out += tile(6, "休", PNK, s=pop(t, 0.5, 0.25), size=56)
    t1, t2 = 0.15 * T, 0.4 * T
    out += tile(0, "出勤", RED, s=pop(t, t1) * (1 + 0.05 * math.sin(t * 9)))
    out += tile(3, "出勤", GRY, fg=BLK) if t < t2 else tile(3, "代休", BLU, s=pop(t, t2))
    t3 = 0.6 * T
    out += grp(250, 890, pop(t, t3 - 0.2, 0.3), txt(130, 868, "日曜の賃金", 44, BLK, "start"))
    out += hbar(130, 890, 480 * prog(t, t3, 0.5), GLD, 90)
    out += hbar(610, 890, 168 * prog(t, t3 + 0.5, 0.5), PNK, 90)
    out += grp(880, 935, pop(t, t3 + 1.0) * (1 + 0.04 * math.sin(t * 8)), txt(880, 925, "1.35倍", 58, PNK) + txt(880, 978, "以上", 44, PNK))
    return out


def d4(t, T):
    out = head(t, "ただし振替でも", 84, "週40時間超は割増", 100)
    x0, full = 130, 820
    lim = x0 + full * 40 / 48
    out += grp(540, 600, pop(t, 0.1), txt(130, 615, "その週にはたらいた時間", 46, BLK, "start"))
    out += grp(540, 720, pop(t, 0.1), f'<rect x="{x0}" y="650" width="{full}" height="140" rx="16" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>')
    p = prog(t, 0.2 * T, 1.6)
    hrs = 48 * p
    w = full * hrs / 48
    if w > 10:
        out += f'<rect x="{x0+4}" y="654" width="{min(w, lim-x0)-4:.1f}" height="132" rx="12" fill="{GLD}"/>'
    if hrs > 40:
        out += f'<rect x="{lim:.1f}" y="654" width="{w-(lim-x0)-4:.1f}" height="132" rx="8" fill="{PNK}"/>'
    out += f'<line x1="{lim:.1f}" y1="630" x2="{lim:.1f}" y2="810" stroke="{BLK}" stroke-width="8" stroke-dasharray="18 10"/>'
    out += grp(lim, 850, pop(t, 0.3), txt(lim, 862, "40時間", 46, BLK))
    out += grp(330, 720, pop(t, 0.3), txt(400, 750, f"{int(round(hrs))}時間", 84, BLK))
    out += grp(700, 950, pop(t, 0.2 * T + 1.6) * (1 + 0.04 * math.sin(t * 8)), pill(700, 950, "こえた分 25%以上", 46, 500, PNK))
    return out


def d5(t, T):
    out = head(t, "前もってなら振替", 84, "あとからなら代休", 104)
    for k, (lab, col) in enumerate((("前もって → 振替休日", BLU), ("あとから → 代休", RED))):
        cx = 540 + 30 * math.sin(t * 3 + k * 2.5)
        out += grp(540, 600 + k * 120, pop(t, 0.15 + k * 0.2), pill(cx, 600 + k * 120, lab, 50, 640, col))
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["休日出勤の、かわりの休み。", "ふりかえか、代休かで、給料が変わります。"], cap="振替休日と代休のちがい", note=NOTE, draw=d0,
         sfx=[(0.0, "whoosh"), (0.05, "pop"), (0.15, "pop"), ("f0.5", "tick"), ("f0.5+0.3", "ding")]),
    dict(narr=["ふりかえ休日は、前もって、休みと出勤日を入れかえること。"], cap="振替＝前もって入れかえ", draw=d1,
         sfx=[(0.0, "whoosh"), (0.3, "pop"), ("f0.15", "pop"), ("f0.45", "swish"), ("f0.45+0.8", "ding")]),
    dict(narr=["この日は、休日労働になりません。", "休日の割増も、なし。"], cap="休日の割増はつかない", draw=d2,
         sfx=[(0.0, "whoosh"), (0.3, "tick"), ("f0.5", "pop"), ("f0.5+0.5", "drop")]),
    dict(narr=["代休は、休日に働いたあとで、休むこと。", "法定休日なら、35パーセント以上の割増。"], cap="代休＝あとから休む", note=NOTE, draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.15", "pop"), ("f0.4", "pop"), ("f0.6", "tick"), ("f0.6+1.0", "ding")]),
    dict(narr=["ただし、ふりかえでも、週40時間をこえた分には、残業の割増。"], cap="週40時間超は割増", draw=d4,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), ("f0.2", "swish"), ("f0.2+1.6", "ding")]),
    dict(narr=["前もってなら、ふりかえ。あとからなら、代休。", "フォローして、学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), (0.35, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v149_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v149_furikaedaikyu.mp4")
