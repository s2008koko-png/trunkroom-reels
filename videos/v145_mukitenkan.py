"""#145 無期転換ルール（有期契約が通算5年をこえたら）
厚生労働省「無期転換ルールについて」・リーフレット「無期転換ルール」:
・同一の使用者との間で、有期労働契約が更新されて通算5年を超えたときは、労働者の申込みにより、
  期間の定めのない労働契約（無期労働契約）に転換できる（平成25年4月1日以降に開始した有期労働契約が対象）。
・契約社員、パート、アルバイトなど名称にかかわらず対象。
・申込みは口頭でも法律上有効だが、書面での申込みがすすめられている。
・申込みをすると無期労働契約が成立し、使用者は断ることができない。
  無期に転換されるのは、申込み時の有期労働契約が終了する日の翌日から。
・無期転換後の労働条件は、「別段の定め」（労働協約・就業規則・個別の契約）がない限り、直前の有期労働契約と同一。
・特例：高度専門職・定年後再雇用（認定を受けた場合）、大学等の研究者・教員（10年）。
Sources (fetched 2026-12-29 JST):
厚生労働省 無期転換ルールについて https://www.mhlw.go.jp/stf/newpage_21917.html
厚生労働省 リーフレット 無期転換ルール https://www.mhlw.go.jp/content/12603000/001489766.pdf"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

SKIN = "#FFD9B0"
GRY = "#D8D8D8"


def person(cx, cy, col, happy=True):
    m = (f'<path d="M{cx-14:.1f} {cy-40:.1f} Q{cx:.1f} {cy-26:.1f} {cx+14:.1f} {cy-40:.1f}" fill="none" stroke="{BLK}" stroke-width="5" stroke-linecap="round"/>' if happy else
         f'<line x1="{cx-12:.1f}" y1="{cy-36:.1f}" x2="{cx+12:.1f}" y2="{cy-36:.1f}" stroke="{BLK}" stroke-width="5" stroke-linecap="round"/>')
    return (f'<path d="M{cx-64:.1f} {cy+110:.1f} L{cx-64:.1f} {cy+36:.1f} Q{cx-64:.1f} {cy-10:.1f} {cx:.1f} {cy-10:.1f} Q{cx+64:.1f} {cy-10:.1f} {cx+64:.1f} {cy+36:.1f} L{cx+64:.1f} {cy+110:.1f} Z" fill="{col}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
            f'<circle cx="{cx:.1f}" cy="{cy-56:.1f}" r="44" fill="{SKIN}" stroke="{BLK}" stroke-width="8"/>'
            f'<circle cx="{cx-15:.1f}" cy="{cy-60:.1f}" r="6" fill="{BLK}"/><circle cx="{cx+15:.1f}" cy="{cy-60:.1f}" r="6" fill="{BLK}"/>' + m)


def building(cx, cy, col=BLU, w=180, h=200):
    x, y = cx - w / 2, cy - h / 2
    g = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{col}" stroke="{BLK}" stroke-width="8"/>'
    for r in range(2):
        for c in range(3):
            g += f'<rect x="{x+22+c*(w-44-36)/2:.1f}" y="{y+24+r*52}" width="36" height="34" rx="4" fill="{WHT}" stroke="{BLK}" stroke-width="5"/>'
    g += f'<rect x="{cx-22}" y="{y+h-66}" width="44" height="66" fill="{BLK}"/>'
    return g


def check(cx, cy, p, r=30):
    if p <= 0:
        return ""
    a = clamp(p / 0.4)
    b = clamp((p - 0.4) / 0.6)
    d = f'M{cx-r} {cy} L{cx-r+r*0.7*a:.1f} {cy+r*0.7*a:.1f}'
    if b > 0:
        d += f' L{cx-r*0.3+r*1.4*b:.1f} {cy+r*0.7-r*1.5*b:.1f}'
    return f'<path d="{d}" fill="none" stroke="{GRN}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>'


def blocks(t, t0, step, y=600, h=130, bounce=False):
    """Five 1-year blocks filling in gold, then a sixth pink 無期 block. Returns (svg, n_filled, sixth_scale)."""
    out, n = "", 0
    for k in range(5):
        x = 112 + k * 144
        tk = t0 + k * step
        p = prog(t, tk, 0.3)
        if t >= tk:
            n = k + 1
        dy = -14 * abs(math.sin(t * 6 + k * 0.7)) if bounce else 0
        out += f'<rect x="{x}" y="{y+dy:.1f}" width="130" height="{h}" rx="14" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
        if p > 0:
            out += f'<rect x="{x+4}" y="{y+dy+4+(h-8)*(1-p):.1f}" width="122" height="{(h-8)*p:.1f}" rx="10" fill="{GLD}"/>'
        out += txt(x + 65, y + dy + h / 2 + 14, f"{k+1}年", 40, BLK)
    t6 = t0 + 5 * step + 0.15
    s = pop(t, t6)
    dy = -14 * abs(math.sin(t * 6 + 3.5)) if bounce else 0
    six = f'<rect x="832" y="{y+dy:.1f}" width="140" height="{h}" rx="14" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>' + txt(902, y + dy + h / 2 + 17, "無期", 50, WHT)
    out += grp(902, y + h / 2, s * (1 + 0.04 * math.sin(t * 9)), six)
    return out, n, s


def d0(t, T):
    out = head(t, "契約社員・パートの人", 76, "5年をこえたら無期へ", 88)
    b, n, s = blocks(t, 0.12 * T, 0.09 * T)
    out += b
    if s > 0:
        out += grp(540, 880, s, txt(540, 925, "5年をこえた！", 110, PNK))
    else:
        out += txt(540, 925, f"通算{n}年", 130, BLK)
    return out


def d1(t, T):
    out = head(t, "呼び名に関係なく", 80, "みんな対象", 130)
    for k, (cx, col, name) in enumerate(((230, BLU, "契約社員"), (540, GRN, "パート"), (850, RED, "アルバイト"))):
        t0 = 0.05 * T + k * 0.22 * T
        out += grp(cx, 760, pop(t, t0), person(cx, 740 - 14 * abs(math.sin(t * 5 + k)), col))
        out += grp(cx, 940, pop(t, t0 + 0.2), pill(cx, 940, name, 42, 280))
        out += check(cx + 5, 570, prog(t, t0 + 0.4, 0.4), 34)
    return out


def d2(t, T):
    out = head(t, "自動では変わらない", 88, "自分で申し込む", 120)
    sheet = f'<rect x="150" y="550" width="400" height="440" rx="14" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>' + txt(350, 630, "申込書", 56, PNK)
    out += grp(350, 770, pop(t, 0.1), sheet)
    t1 = 0.25 * T
    pen = None
    for k in range(4):
        tk = t1 + k * 0.45
        p = prog(t, tk, 0.4)
        w = 300 if k < 3 else 170
        y = 700 + k * 70
        if p > 0:
            out += f'<line x1="200" y1="{y}" x2="{200+w*p:.1f}" y2="{y}" stroke="{BLK}" stroke-width="12" stroke-linecap="round"/>'
            if p < 1 or k == 3:
                pen = (200 + w * p, y)
    if pen and t > 0.1 + 0.35:
        x, y = pen
        out += (f'<g transform="translate({x:.1f},{y:.1f}) rotate(35)"><polygon points="0,0 -12,-30 12,-30" fill="{SKIN}" stroke="{BLK}" stroke-width="5" stroke-linejoin="round"/>'
                f'<rect x="-12" y="-150" width="24" height="120" rx="4" fill="{PNK}" stroke="{BLK}" stroke-width="5"/></g>')
    out += grp(790, 620, pop(t, 0.15), pill(790, 620, "自動ではない", 44, 340, BLK))
    out += grp(790, 800, pop(t, 0.55 * T) * (1 + 0.03 * math.sin(t * 8)), pill(790, 800, "書面が", 50, 300, PNK) + pill(790, 905, "おすすめ", 50, 300, PNK))
    return out


def d3(t, T):
    out = head(t, "申し込まれた会社は", 80, "断れない", 140)
    out += grp(700, 790, pop(t, 0.1), building(700, 790, BLU, 260, 290))
    out += grp(700, 960, pop(t, 0.2), "")
    jump = 20 * abs(math.sin(t * 6)) if t > 0.6 * T else 0
    out += grp(250, 820, pop(t, 0.15), person(250, 810 - jump, PNK))
    t1, t2 = 0.12 * T, 0.38 * T
    q = prog(t, t2 + 0.5, 0.6)
    if q < 1:
        sign = pill(700, 585, "おことわり", 48, 340, BLK)
        x = prog(t, t2, 0.25)
        if x > 0:
            sign += (f'<line x1="{700-70*x:.1f}" y1="{585-50*x:.1f}" x2="{700+70*x:.1f}" y2="{585+50*x:.1f}" stroke="{PNK}" stroke-width="18" stroke-linecap="round"/>'
                     f'<line x1="{700+70*x:.1f}" y1="{585-50*x:.1f}" x2="{700-70*x:.1f}" y2="{585+50*x:.1f}" stroke="{PNK}" stroke-width="18" stroke-linecap="round"/>')
        out += grp(700, 585 + 0 * q, pop(t, t1) * (1 - q), sign, rot=40 * q)
    out += grp(700, 585, pop(t, 0.6 * T) * (1 + 0.03 * math.sin(t * 8)), pill(700, 585, "次の日から無期", 46, 420, GRN))
    return out


def d4(t, T):
    out = head(t, "給料などの条件は", 80, "原則 前と同じ", 120)
    for k, (x, lab, col) in enumerate(((110, "有期のとき", BLK), (590, "無期のあと", PNK))):
        t0 = 0.08 * T + k * 0.3 * T
        inner = pill(x + 190, 610, lab, 40, 300, col)
        inner += txt(x + 30, 715, "給料", 40, BLK, "start") + txt(x + 30, 825, "時間", 40, BLK, "start")
        c = card(x, 560, 380, 320, inner)
        out += grp(x + 190, 720, pop(t, t0), c)
        out += hbar(x + 130, 675, 210 * prog(t, t0 + 0.3, 0.5), GLD, 56)
        out += hbar(x + 130, 785, 150 * prog(t, t0 + 0.45, 0.5), BLU, 56)
    out += grp(540, 720, pop(t, 0.55 * T) * (1 + 0.08 * math.sin(t * 8)), f'<circle cx="540" cy="720" r="56" fill="{YEL}" stroke="{BLK}" stroke-width="8"/>' + txt(540, 752, "＝", 84, BLK))
    out += grp(540, 950, pop(t, 0.3 * T), pill(540, 950, "別の決まりがなければ", 42, 520))
    return out


def d5(t, T):
    out = head(t, "5年をこえたら", 80, "申込みを思い出そう", 96)
    b, n, s = blocks(t, 0.1, 0.08, y=610, h=120, bounce=True)
    return out + b + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["契約社員やパートで、同じ会社に通算5年をこえたら、期限のない契約に変えられます。"], cap="通算5年で無期転換", note="※有期契約の更新で通算5年超・特例あり", draw=d0,
         sfx=[(0.0, "whoosh")] + [(f"f{0.12+k*0.09:.2f}", "tick") for k in range(5)] + [("f0.57+0.15", "ding")]),
    dict(narr=["契約社員、パート、アルバイト。", "呼び名に関係なく、対象です。"], cap="パートもアルバイトも", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.05", "pop"), ("f0.27", "pop"), ("f0.49", "pop"), ("f0.49+0.4", "ding")]),
    dict(narr=["ただし、自動では変わりません。", "自分から、書面で申し込むのがおすすめ。"], cap="自分から申し込む", note="※口頭でも法律上は有効", draw=d2,
         sfx=[(0.0, "whoosh"), (0.1, "pop"), ("f0.25", "swish"), ("f0.55", "ding")]),
    dict(narr=["申し込まれたら、会社は断れません。", "今の契約が終わった次の日から、無期になります。"], cap="会社は断れない", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.12", "pop"), ("f0.38", "chomp"), ("f0.6", "ding")]),
    dict(narr=["給料などの条件は、別の決まりがなければ、前と同じです。"], cap="条件は原則そのまま", note="※就業規則などに別段の定めがなければ", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.08", "pop"), ("f0.38", "pop"), ("f0.55", "ding")]),
    dict(narr=["5年をこえたら、申込みを思い出して。", "フォローして、お金を学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.1, "tick"), (0.26, "tick"), (0.42, "tick"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v145_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v145_mukitenkan.mp4")
