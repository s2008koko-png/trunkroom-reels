"""#124 年金をもらうには10年が必要（受給資格期間）
老齢基礎年金を受けるには、保険料を納付した期間と免除された期間などを合算して10年以上が必要（平成29年8月1日より前は25年）。
国民年金だけでなく、厚生年金・共済組合の加入期間もすべて含まれる。免除された期間や合算対象期間も受給資格期間になる。
年金額：令和8年度の満額 年847,300円（昭和31年4月2日以後生まれ・40年〈480月〉納付）。
  計算式＝847,300円×納付月数÷480 → 納付10年（120月）のみなら 847,300×120/480＝211,825円（満額の4分の1）。
10年に足りない人は、60歳以上65歳未満の最大5年間、国民年金に任意加入できる（厚生年金・共済組合の加入者を除く）。
Sources (fetched 2026-12-22):
日本年金機構 老齢基礎年金の受給要件・支給開始時期・年金額 https://www.nenkin.go.jp/service/jukyu/seido/roureinenkin/jukyu-yoken/20150401-02.html
日本年金機構 受給資格期間 https://www.nenkin.go.jp/service/yougo/sagyo/jukyushikaku.html
日本年金機構 合算対象期間 https://www.nenkin.go.jp/service/jukyu/seido/roureinenkin/jukyu-yoken/20140421-05.html
日本年金機構 あと少しで年金を受け取れる方へ（国民年金任意加入のご案内） https://www.nenkin.go.jp/tokusetsu/voluntary_coverage.html"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

SKIN = "#FFD9B0"


def lock(cx, cy, open_=0.0, s=1.0):
    """Padlock; open_ 0→1 lifts and swings the shackle."""
    lift = 34 * open_
    g = (grp(cx + 46, cy - 40, 1, f'<path d="M{cx-46} {cy-30-lift:.1f} L{cx-46} {cy-80-lift:.1f} Q{cx-46} {cy-130-lift:.1f} {cx} {cy-130-lift:.1f} Q{cx+46} {cy-130-lift:.1f} {cx+46} {cy-80-lift:.1f} L{cx+46} {cy-30:.1f}" '
                                   f'fill="none" stroke="{BLK}" stroke-width="22" stroke-linecap="round"/>')
         + f'<rect x="{cx-84}" y="{cy-40}" width="168" height="140" rx="22" fill="{GLD if open_ > 0.5 else PNK}" stroke="{BLK}" stroke-width="8"/>'
         + f'<circle cx="{cx}" cy="{cy+18}" r="18" fill="{BLK}"/><rect x="{cx-8}" y="{cy+18}" width="16" height="44" rx="6" fill="{BLK}"/>')
    return grp(cx, cy, s, g)


def boxes(t, n, t0, step, x0=110, y=600, cols=None):
    """Ten year-boxes; the first n fill one by one."""
    g = ""
    for k in range(10):
        x = x0 + k * 86
        g += f'<rect x="{x}" y="{y}" width="76" height="110" rx="10" fill="{WHT}" stroke="{BLK}" stroke-width="6"/>'
        if k < n:
            s = pop(t, t0 + k * step, 0.25)
            col = cols[k] if cols else GLD
            g += grp(x + 38, y + 55, s, f'<rect x="{x+6}" y="{y+6}" width="64" height="98" rx="6" fill="{col}"/>')
        g += txt(x + 38, y + 150, str(k + 1), 34)
    return g + txt(x0 + 860 + 8, y + 150, "年", 34, BLK, "start")


def person(cx, cy, col, s=1.0):
    g = (f'<path d="M{cx-52} {cy+70} L{cx-52} {cy+16} Q{cx-52} {cy-22} {cx} {cy-24} Q{cx+52} {cy-22} {cx+52} {cy+16} L{cx+52} {cy+70} Z" fill="{col}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
         f'<circle cx="{cx}" cy="{cy-58}" r="36" fill="{SKIN}" stroke="{BLK}" stroke-width="7"/>')
    return grp(cx, cy, s, g)


def d0(t, T):
    out = head(t, "年金に入った期間が", 76, "10年ないと もらえない", 80)
    step = (0.45 * T) / 9
    out += boxes(t, 9, 0.3, step)
    te = 0.3 + 9 * step
    shake = 8 * math.sin(t * 40) * (1 - clamp((t - te) / 0.5)) if t > te else 0
    out += lock(330 + shake, 890, 0.0, 0.85)
    out += grp(700, 880, pop(t, te), txt(700, 925, "0円", 150, PNK))
    return out


def d1(t, T):
    out = head(t, "数えるのは", 76, "納めた期間＋免除", 104)
    cols = [GLD] * 7 + [BLU] * 3
    step = (0.6 * T) / 10
    out += boxes(t, 10, 0.3, step, cols=cols)
    out += grp(300, 850, pop(t, 0.3), pill(300, 850, "納めた期間", 44, 330, GLD, BLK))
    tb = 0.3 + 7 * step
    out += grp(700, 850, pop(t, tb), pill(700, 850, "免除の期間", 44, 330, BLU))
    te = 0.3 + 10 * step
    out += grp(540, 965, pop(t, te), txt(540, 985, "合わせて10年", 58, PNK))
    return out


def d2(t, T):
    out = head(t, "会社員の期間も", 76, "ぜんぶ合計", 120)
    base = 985
    out += f'<line x1="330" y1="{base+4}" x2="750" y2="{base+4}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    parts = [("国民年金 4年", 160, GRN, 0.15 * T), ("厚生年金 6年", 240, BLU, 0.45 * T)]
    y = base
    for lab, h, col, t0 in parts:
        p = prog(t, t0, 0.45)
        yy = y - h - 420 * (1 - p)
        if t > t0:
            out += f'<rect x="380" y="{yy:.1f}" width="320" height="{h}" rx="12" fill="{col}" stroke="{BLK}" stroke-width="8"/>' + txt(540, yy + h / 2 + 18, lab, 46, WHT)
        y -= h
    te = 0.45 * T + 0.5
    out += grp(860, 620, pop(t, te) * (1 + 0.04 * math.sin(t * 9)), pill(860, 620, "10年", 60, 220, PNK))
    if t > te:
        out += f'<line x1="330" y1="{base-400}" x2="{330+420*prog(t, te, 0.3):.1f}" y2="{base-400}" stroke="{PNK}" stroke-width="8" stroke-dasharray="18 12"/>'
    out += person(190, 880 - 8 * abs(math.sin(t * 5)), GRN, 0.8 * pop(t, 0.2))
    return out


def d3(t, T):
    out = head(t, "ただし10年だけだと", 76, "満額の4分の1", 110)
    rows = [("40年おさめた人（満額）", 840, GLD, "年847,300円", 0.08 * T), ("10年だけの人", 210, PNK, "年 約21万円", 0.5 * T)]
    for k, (lab, w, col, val, t0) in enumerate(rows):
        y = 560 + k * 220
        out += grp(300, y + 20, pop(t, t0, 0.3), txt(120, y + 40, lab, 46, BLK, "start"))
        out += hbar(120, y + 62, w * prog(t, t0 + 0.15, 0.7), col, h=76)
        if k == 0:
            out += grp(540, y + 100, pop(t, t0 + 0.8, 0.3), txt(540, y + 118, val, 50))
        else:
            out += grp(560, y + 100, pop(t, t0 + 0.8, 0.3), txt(360, y + 122, val, 64, PNK, "start"))
    return out


def d4(t, T):
    out = head(t, "足りない人は", 76, "60歳からも入れる", 100)
    x0, x1, y = 170, 910, 760
    out += f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{BLK}" stroke-width="12" stroke-linecap="round"/>'
    p = prog(t, 0.3 * T, 0.55 * T)
    for k in range(6):
        x = x0 + (x1 - x0) * k / 5
        out += f'<circle cx="{x:.1f}" cy="{y}" r="16" fill="{WHT}" stroke="{BLK}" stroke-width="6"/>'
        if k in (0, 5):
            out += txt(x, y + 80, f"{60+k}歳", 52)
        if 0 < k <= int(p * 5 + 0.001):
            xm = x - (x1 - x0) / 10
            out += grp(xm, y - 150, pop(t, 0.3 * T + (k / 5) * 0.55 * T * 0.6, 0.25), f'<rect x="{xm-52}" y="{y-190}" width="104" height="60" rx="10" fill="{GLD}" stroke="{BLK}" stroke-width="6"/>' + txt(xm, y - 146, "+1年", 34))
    px = x0 + (x1 - x0) * p
    out += person(px, y - 62 - 8 * abs(math.sin(t * 7)), PNK, 0.62 * pop(t, 0.2))
    out += grp(540, 930, pop(t, 0.5), pill(540, 930, "自分で入る＝任意加入", 46, 600))
    return out


def d5(t, T):
    out = head(t, "まずは自分の", 76, "期間をたしかめよう", 96)
    step = 0.12
    out += boxes(t, 10, 0.3, step, y=560)
    out += lock(170, 880, prog(t, 0.3 + 10 * step, 0.4), 0.6)
    return out + follow(t, 0.5 * T)


SCENES = [
    dict(narr=["年金は、入っていた期間が10年ないと、もらえません。"], cap="老齢年金は10年が必要", note="※納めた期間・免除の期間などの合計", draw=d0,
         sfx=[(0.0, "whoosh")] + [(f"f{0.05*k:.2f}+0.3", "tick") for k in range(9)] + [("f0.45+0.3", "drop")]),
    dict(narr=["数えるのは、保険料をおさめた期間。", "免除された期間も、足せます。"], cap="免除の期間も数える", draw=d1,
         sfx=[(0.0, "whoosh"), (0.3, "pop"), ("f0.42+0.3", "pop"), ("f0.6+0.3", "ding")]),
    dict(narr=["国民年金も、厚生年金も、ぜんぶ合計します。"], cap="国民年金＋厚生年金", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.15+0.4", "pop"), ("f0.45+0.4", "pop"), ("f0.45+0.5", "ding")]),
    dict(narr=["ただし、10年だけだと、年金は満額の4分の1。", "1年で約21万円です。"], cap="10年は「最低ライン」", note="※令和8年度 老齢基礎年金・納付10年の計算", draw=d3,
         sfx=[(0.0, "whoosh"), ("f0.08", "tick"), ("f0.5", "tick"), ("f0.5+0.8", "drop")]),
    dict(narr=["10年に足りない人は、60歳から65歳まで、自分で、はいれます。"], cap="国民年金の任意加入", note="※厚生年金に入っている人などは対象外", draw=d4,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.3", "swish"), ("f0.85", "ding")]),
    dict(narr=["まずは、自分の期間をたしかめよう。", "フォローして、お金を学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (1.5, "ding"), ("f0.5", "pop")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v124_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v124_nenkin10nen.mp4")
