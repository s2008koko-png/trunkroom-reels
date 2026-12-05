"""#074 残業代の割増 — 時間外25%以上・深夜（午後10時〜午前5時）25%以上・法定休日35%以上・月60時間超は50%以上。
Sources (fetched 2026-12-05):
厚生労働省 確かめよう労働条件「時間外・休日労働と割増賃金」（1日8時間・週40時間／25%・35%／深夜との重なり1.5倍／法定時間内残業は×1.00の例）
  https://www.check-roudou.mhlw.go.jp/study/roudousya_jikangai.html
厚生労働省 リーフレット「月60時間を超える時間外労働の割増賃金率が引き上げられます」（2023年4月1日から中小企業も50%・法定休日35%）
  https://www.mhlw.go.jp/content/000930914.pdf"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY, NAVY = "#BBBBBB", "#1E2A5A"


def clock(cx, cy, r, ang, face_=WHT):
    """Clock with one long hand at `ang` degrees (0 = 12 o'clock) and a short fixed hand."""
    g = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{face_}" stroke="{BLK}" stroke-width="{max(6, r*0.07):.0f}"/>'
    for k in range(12):
        a = k * math.pi / 6
        g += f'<line x1="{cx+r*0.8*math.sin(a):.1f}" y1="{cy-r*0.8*math.cos(a):.1f}" x2="{cx+r*0.9*math.sin(a):.1f}" y2="{cy-r*0.9*math.cos(a):.1f}" stroke="{BLK}" stroke-width="{max(4, r*0.04):.0f}" stroke-linecap="round"/>'
    a = math.radians(ang)
    g += f'<line x1="{cx}" y1="{cy}" x2="{cx+r*0.45:.1f}" y2="{cy-r*0.25:.1f}" stroke="{BLK}" stroke-width="{max(6, r*0.08):.0f}" stroke-linecap="round"/>'
    g += f'<line x1="{cx}" y1="{cy}" x2="{cx+r*0.72*math.sin(a):.1f}" y2="{cy-r*0.72*math.cos(a):.1f}" stroke="{PNK}" stroke-width="{max(6, r*0.07):.0f}" stroke-linecap="round"/>'
    return g + f'<circle cx="{cx}" cy="{cy}" r="{r*0.08:.1f}" fill="{BLK}"/>'


def segs(t, cols, t0, step, x0=110, y=670, sw=78, gap=8, h=120):
    """Row of hour blocks that fill one by one. cols = fill colour per block."""
    out = ""
    for k, col in enumerate(cols):
        x = x0 + k * (sw + gap)
        on = t > t0 + k * step
        out += f'<rect x="{x}" y="{y}" width="{sw}" height="{h}" rx="10" fill="{col if on else WHT}" stroke="{BLK}" stroke-width="7"/>'
        out += txt(x + sw / 2, y + h / 2 + 18, str(k + 1), 50, WHT if on and col != GRY else BLK)
    return out


def brace(x1, x2, y, label, size=46):
    return (f'<path d="M{x1} {y} L{x1} {y+22} L{x2} {y+22} L{x2} {y}" fill="none" stroke="{BLK}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
            + txt((x1 + x2) / 2, y + 22 + size * 1.15, label, size))


def d0(t, T):
    out = head(t, "残業の1時間は", 90, "時給の1.25倍以上", 100)
    out += grp(250, 760, pop(t, 0.15), clock(250, 760, 150, t * 240))
    out += grp(700, 620, pop(t, 0.3), txt(700, 640, "時給1,500円なら", 56))
    t0 = 0.5 * T
    out += grp(700, 735, pop(t, t0), pill(700, 735, "×1.25", 56, 260, PNK))
    val = int(round(1500 + 375 * prog(t, t0 + 0.2, 0.8)))
    out += grp(700, 880, pop(t, 0.4), txt(700, 925, f"{val:,}円", 124, PNK if val >= 1875 else BLK))
    return out


def d1(t, T):
    out = head(t, "割増がつくのは", 84, "1日8時間をこえた分", 92)
    step = 0.5 * T / 10
    out += segs(t, [BLU] * 8 + [PNK] * 2, 0.3, step)
    out += grp(450, 850, pop(t, 0.3 + 8 * step, 0.3), brace(114, 792, 806, "ふつうの8時間"))
    out += grp(884, 610, pop(t, 0.3 + 9 * step), pill(884, 610, "×1.25", 46, 200, PNK))
    out += grp(540, 950, pop(t, 0.72 * T), pill(540, 958, "週40時間をこえた分も", 42, 540))
    return out


def d2(t, T):
    out = head(t, "夜10時から朝5時は", 84, "さらに25%プラス", 100)
    night = f'<rect x="100" y="560" width="330" height="420" rx="24" fill="{NAVY}" stroke="{BLK}" stroke-width="8"/>'
    night += f'<circle cx="265" cy="720" r="86" fill="{YEL}"/><circle cx="305" cy="690" r="74" fill="{NAVY}"/>'
    for k, (sx, sy) in enumerate(((150, 620), (370, 610), (385, 800), (160, 850), (300, 900))):
        r = 7 + 5 * abs(math.sin(t * 4 + k * 1.3))
        night += f'<circle cx="{sx}" cy="{sy}" r="{r:.1f}" fill="{WHT}"/>'
    night += txt(265, 950, "深夜", 52, WHT)
    out += grp(265, 770, pop(t, 0.15), night)
    t1, t2, t3 = 0.2 * T, 0.4 * T, 0.6 * T
    out += grp(730, 875, pop(t, 0.3), f'<rect x="490" y="790" width="480" height="170" rx="14" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>' + txt(730, 895, "ふだんの時給", 56))
    out += grp(730, 740, pop(t, t1), f'<rect x="490" y="700" width="480" height="84" rx="14" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>' + txt(730, 760, "残業 +25%", 50, WHT))
    out += grp(730, 652, pop(t, t2), f'<rect x="490" y="610" width="480" height="84" rx="14" fill="{NAVY}" stroke="{BLK}" stroke-width="8"/>' + txt(730, 670, "深夜 +25%", 50, WHT))
    out += grp(730, 565, pop(t, t3) * (1 + 0.03 * math.sin(t * 9)), txt(730, 590, "合わせて1.5倍以上", 54, PNK))
    return out


def d3(t, T):
    out = head(t, "休日と長い残業は", 84, "もっと高い", 130)
    t2 = 0.48 * T
    cal = (f'<rect x="240" y="650" width="140" height="130" rx="14" fill="{WHT}" stroke="{BLK}" stroke-width="7"/>'
           f'<rect x="240" y="650" width="140" height="42" rx="14" fill="{RED}" stroke="{BLK}" stroke-width="7"/>' + txt(310, 765, "休", 64, RED))
    left = card(100, 560, 420, 425) + txt(310, 628, "法定休日", 50) + cal + txt(310, 900, "1.35倍", 100, PNK) + txt(310, 960, "以上", 40)
    out += grp(310, 772, pop(t, 0.2), left)
    right = (card(560, 560, 420, 425) + txt(770, 628, "月60時間ごえ", 50) + clock(770, 718, 64, t * 300)
             + txt(770, 900, "1.5倍", 100, PNK) + txt(770, 960, "以上", 40))
    out += grp(770, 772, pop(t, t2), right)
    return out


def d4(t, T):
    out = head(t, "ただし定時が7時間の会社は", 68, "8時間までは割増なしも", 80)
    step = 0.45 * T / 10
    out += segs(t, [BLU] * 7 + [GRY] + [PNK] * 2, 0.3, step)
    out += grp(410, 850, pop(t, 0.3 + 7 * step, 0.3), brace(114, 706, 806, "定時 7時間"))
    out += grp(757, 600, pop(t, 0.3 + 8 * step), pill(757, 600, "×1.0", 42, 150, BLK))
    out += grp(905, 600, pop(t, 0.3 + 10 * step), pill(905, 600, "×1.25", 40, 150, PNK))
    out += grp(757, 850, pop(t, 0.3 + 8 * step + 0.3), txt(800, 876, "8時間目", 44, BLK))
    out += grp(540, 950, pop(t, 0.7 * T), pill(540, 958, "8時間目は通常の賃金でもOK", 40, 660))
    return out


def d5(t, T):
    out = head(t, "給与明細の", 84, "残業時間を見てみよう", 88)
    doc = card(380, 550, 320, 300) + f'<rect x="380" y="550" width="320" height="64" rx="20" fill="{BLU}" stroke="{BLK}" stroke-width="8"/>' + txt(540, 597, "給与明細", 42, WHT)
    for k in range(4):
        doc += f'<line x1="412" y1="{660+k*48}" x2="{560}" y2="{660+k*48}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
        doc += f'<line x1="600" y1="{660+k*48}" x2="668" y2="{660+k*48}" stroke="{PNK if k == 2 else BLK}" stroke-width="8" stroke-linecap="round"/>'
    out += grp(540, 700, pop(t, 0.2), doc)
    mx, my = 610 + 40 * math.sin(t * 2.5), 740 + 22 * math.cos(t * 2.5)
    mag = (f'<line x1="{mx+42:.1f}" y1="{my+42:.1f}" x2="{mx+100:.1f}" y2="{my+100:.1f}" stroke="{BLK}" stroke-width="20" stroke-linecap="round"/>'
           f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="58" fill="{WHT}" fill-opacity="0.45" stroke="{BLK}" stroke-width="12"/>')
    out += grp(mx, my, pop(t, 0.4), mag)
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["残業の1時間は、時給の1.25倍以上。", "1,500円なら、1,875円。"], cap="残業は25%以上の割増", draw=d0,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.5", "pop"), ("f0.5+1.0", "ding")]),
    dict(narr=["対象は、1日8時間、週40時間をこえた分。"], cap="8時間をこえた分が対象", draw=d1,
         sfx=[(0.0, "whoosh")] + [(f"f{0.05*k:.2f}+0.3", "tick") for k in range(10)] + [("f0.72", "pop")]),
    dict(narr=["夜10時から朝5時は、さらに25パーセント。", "残業とかさなると、1.5倍以上。"], cap="残業+深夜で1.5倍以上", draw=d2,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.2", "pop"), ("f0.4", "pop"), ("f0.6", "ding")]),
    dict(narr=["法定休日は、1.35倍以上。", "月60時間をこえると、1.5倍以上。"], cap="休日と月60時間ごえ", note="※法定休日＝法律で決まった週1回などの休日", draw=d3,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.48", "pop")]),
    dict(narr=["ただし、定時が7時間の会社。", "8時間までは、割増なしのことも。"], cap="8時間までは割増なしも", note="※法定時間内の残業（1日8時間まで）", draw=d4,
         sfx=[(0.0, "whoosh")] + [(f"f{0.045*k:.3f}+0.3", "tick") for k in range(10)] + [("f0.7", "pop")]),
    dict(narr=["給与明細を、見てみよう。", "フォローして、学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.4, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v074_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v074_zangyo.mp4")
