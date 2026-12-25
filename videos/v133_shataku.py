"""#133 社宅と税金（使用人に社宅や寮を貸したとき）
使用人から1か月当たり一定額の家賃（賃貸料相当額の50%以上）を受け取っていれば、給与として課税されない。
賃貸料相当額＝①その年度の建物の固定資産税の課税標準額×0.2%＋②12円×（建物の総床面積㎡／3.3㎡）＋③その年度の敷地の固定資産税の課税標準額×0.22%。
無償で貸す場合：賃貸料相当額が給与として課税。
家賃が賃貸料相当額の50%未満：賃貸料相当額と家賃の差額が給与として課税。50%以上：差額は課税されない。
国税庁の例（賃貸料相当額1万円）：無償→1万円が給与／家賃3,000円→差額7,000円が給与／家賃6,000円→差額4,000円は給与とされない。
現金で支給する住宅手当・入居者が直接契約している場合の家賃負担は、社宅の貸与とは認められず給与として課税。
Sources (fetched 2026-12-25 JST):
国税庁 No.2597 使用人に社宅や寮などを貸したとき（令和8年4月1日現在法令等） https://www.nta.go.jp/taxes/shiraberu/taxanswer/gensen/2597.htm"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#BDBDBD"


def maru(cx, cy, r=46, sw=16):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GRN}" stroke-width="{sw}"/>'


def batsu(cx, cy, r=42):
    return (f'<line x1="{cx-r}" y1="{cy-r}" x2="{cx+r}" y2="{cy+r}" stroke="{RED}" stroke-width="18" stroke-linecap="round"/>'
            f'<line x1="{cx+r}" y1="{cy-r}" x2="{cx-r}" y2="{cy+r}" stroke="{RED}" stroke-width="18" stroke-linecap="round"/>')


def shataku(cx, cy, t=0.0, s=1.0):
    """A 3-storey company flat with a sign; windows blink on one by one."""
    g = (f'<rect x="{cx-130}" y="{cy-130}" width="260" height="300" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
         f'<rect x="{cx-150}" y="{cy-170}" width="300" height="52" rx="8" fill="{BLU}" stroke="{BLK}" stroke-width="8"/>'
         + txt(cx, cy - 130, "社宅", 38, WHT))
    for r in range(3):
        for c in range(3):
            on = int(t * 2 + r * 3 + c) % 5 != 0
            g += f'<rect x="{cx-104+c*76}" y="{cy-96+r*72}" width="56" height="48" fill="{YEL if on else GRY}" stroke="{BLK}" stroke-width="6"/>'
    g += f'<rect x="{cx-24}" y="{cy+118}" width="48" height="52" fill="{BLK}"/>'
    return grp(cx, cy, s, g)


def rentbar(t, t0, pay, col):
    """Outline bar = 基準の家賃 10,000円 (x 130..930) with a 半分 line; inner bar grows to `pay`."""
    x, y, w, h = 130, 630, 800, 86
    out = grp(540, 590, pop(t, 0.15, 0.3), txt(130, 606, "基準の家賃 10,000円", 46, BLK, "start"))
    out += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    p = prog(t, t0, 0.8)
    ww = w * pay / 10000 * p
    if ww > 8:
        out += f'<rect x="{x+4}" y="{y+4}" width="{ww-8:.1f}" height="{h-8}" rx="8" fill="{col}"/>'
    out += f'<line x1="{x+w/2}" y1="{y-14}" x2="{x+w/2}" y2="{y+h+14}" stroke="{BLK}" stroke-width="7" stroke-dasharray="14 10"/>'
    out += grp(x + w / 2 + 120, y + h + 50, pop(t, 0.3, 0.3), txt(x + w / 2 + 14, y + h + 62, "半分 5,000円", 40, BLK, "start"))
    out += grp(x + 120, y + h + 50, pop(t, t0 + 0.7, 0.3), txt(x + 4, y + h + 62, f"はらう {pay:,}円", 40, col, "start"))
    return out


def d0(t, T):
    out = head(t, "会社の社宅 家賃を", 80, "半分はらえば税金なし", 86)
    out += shataku(280, 770, t, 1.0)
    # rent column filling up to the half line
    x, y, w, h = 620, 650, 150, 310
    out += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    t1 = 0.45 * T
    p = prog(t, t1, 1.0)
    hh = h * 0.5 * p
    if hh > 8:
        out += f'<rect x="{x+4}" y="{y+h-hh:.1f}" width="{w-8}" height="{hh-4:.1f}" rx="8" fill="{GRN if p >= 1 else GLD}"/>'
    out += f'<line x1="{x-20}" y1="{y+h/2}" x2="{x+w+20}" y2="{y+h/2}" stroke="{BLK}" stroke-width="7" stroke-dasharray="14 10"/>'
    out += txt(x + w + 30, y + h / 2 + 16, "半分", 48, BLK, "start")
    out += txt(x - 24, y + h - 10, "家賃", 46, BLK, "end")
    out += grp(800, 585, pop(t, t1 + 1.0), pill(800, 585, "税金なし", 50, 300, PNK))
    return out


def d1(t, T):
    out = head(t, "タダで住むと", 80, "家賃ぶんが給料あつかい", 80)
    out += shataku(260, 740, t, 0.85 * pop(t, 0.2))
    out += grp(260, 950, pop(t, 0.4), pill(260, 950, "家賃 0円", 46, 300))
    t1 = 0.45 * T
    p = prog(t, t1, 0.9)
    arrow = f'<polygon points="440,690 500,690 500,660 560,720 500,780 500,750 440,750" fill="{BLK}"/>'
    out += grp(500, 720, pop(t, t1 - 0.2), arrow)
    inner = txt(770, 650, "給料あつかい", 50, BLK) + txt(770, 745, f"+{int(round(10000*p)):,}円", 60, PNK)
    out += grp(770, 690, pop(t, t1), card(580, 585, 380, 200, inner))
    out += monster(770, 900, RED, t, 0.5 * pop(t, t1 + 0.9))
    return out


def d2(t, T):
    out = head(t, "基準の家賃の", 80, "半分以上はらえばOK", 92)
    t1 = 0.4 * T
    out += rentbar(t, t1, 6000, GRN)
    inner = txt(590, 920, "差額4,000円に税金なし", 50, BLK)
    out += grp(540, 900, pop(t, t1 + 1.1), card(130, 840, 820, 130, inner) + maru(205, 905, 40, 14))
    return out


def d3(t, T):
    out = head(t, "半分より少ないと", 80, "差額が給料あつかい", 96)
    t1 = 0.3 * T
    out += rentbar(t, t1, 3000, RED)
    inner = txt(590, 920, "差額7,000円が給料あつかい", 46, BLK)
    out += grp(540, 900, pop(t, t1 + 1.1), card(130, 840, 820, 130, inner) + batsu(200, 905, 30))
    return out


def d4(t, T):
    out = head(t, "ただし現金の住宅手当は", 76, "給料として税金がかかる", 80)
    out += grp(200, 690, pop(t, 0.2), card(110, 600, 180, 180, txt(200, 720, "会社", 64, BLU)))
    out += grp(880, 700, pop(t, 0.3) * 1.3, icon("wallet", 815, 620))
    out += monster(540, 780, RED, t, 0.55 * pop(t, 0.35 * T))
    # coins travel from the company to the wallet; every third one drops to the monster
    for k in range(4):
        cyc = ((t - 0.5 - k * 0.45) % 1.8) / 1.8
        if t < 0.5 + k * 0.45:
            continue
        if k == 2 and t > 0.35 * T:
            x, y = 300 + 240 * min(cyc * 2, 1), 640 + 110 * clamp(cyc * 2 - 1)
            if cyc < 0.95:
                out += coin(x, y, 28)
        else:
            out += coin(300 + 500 * cyc, 640 - 40 * math.sin(cyc * math.pi), 28)
    out += grp(540, 950, pop(t, 0.55 * T), pill(540, 950, "住宅手当は社宅とはべつ", 44, 600, RED))
    return out


def d5(t, T):
    out = head(t, "社宅は", 80, "家賃の半分がカギ", 110)
    out += shataku(300, 730 - 10 * abs(math.sin(t * 5)), t, 0.62 * pop(t, 0.2))
    # a key that wiggles
    kx, ky = 740, 700
    key = (f'<circle cx="{kx-70}" cy="{ky}" r="52" fill="{GLD}" stroke="{BLK}" stroke-width="8"/><circle cx="{kx-70}" cy="{ky}" r="18" fill="{YEL}" stroke="{BLK}" stroke-width="6"/>'
           f'<rect x="{kx-20}" y="{ky-14}" width="150" height="28" fill="{GLD}" stroke="{BLK}" stroke-width="8"/>'
           f'<rect x="{kx+70}" y="{ky+10}" width="22" height="36" fill="{GLD}" stroke="{BLK}" stroke-width="7"/><rect x="{kx+108}" y="{ky+10}" width="22" height="46" fill="{GLD}" stroke="{BLK}" stroke-width="7"/>')
    out += grp(kx, ky, pop(t, 0.35), key, rot=12 * math.sin(t * 6))
    return out + follow(t, 0.45 * T)


N2 = "※国税庁の例：基準1万円・家賃6千円"
N3 = "※国税庁の例：基準1万円・家賃3千円"
SCENES = [
    dict(narr=["会社の社宅。", "家賃を半分払えば、税金はかかりません。"], cap="社宅の家賃と税金", note="※基準＝国の式で出した家賃の50%以上", draw=d0,
         sfx=[(0.0, "whoosh"), ("f0.45", "drop"), ("f0.45+1.0", "ding")]),
    dict(narr=["会社からのおトクは、ふつう給料あつかい。", "タダで住むと、家賃ぶんに税金がかかります。"], cap="タダだと税金がかかる", note="※例：基準の家賃が月1万円のとき", draw=d1,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.45", "tick"), ("f0.45+0.9", "chomp")]),
    dict(narr=["基準は、国の式で出した家賃。", "その半分以上を払えば、差額に税金なし。"], cap="半分以上なら税金なし", note=N2, draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.4", "swish"), ("f0.4+1.1", "ding")]),
    dict(narr=["半分より少ないと、差額がまるごと給料あつかい。"], cap="半分未満は差額に税金", note=N3, draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.3", "swish"), ("f0.3+1.1", "drop")]),
    dict(narr=["ただし、現金でもらう住宅手当は別。", "給料として、税金がかかります。"], cap="住宅手当は税金がかかる", draw=d4,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.35", "chomp"), ("f0.55", "pop")]),
    dict(narr=["社宅は、家賃の半分がカギ。", "フォローして、お金の仕組みを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.35, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v133_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v133_shataku.mp4")
