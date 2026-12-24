"""#131 高年齢求職者給付金（65歳以上で失業したとき）
雇用保険：65歳以上の被保険者＝高年齢被保険者。失業すると基本手当に代えて高年齢求職者給付金が一時金として支給される。
額：被保険者であった期間 1年未満＝基本手当日額の30日分／1年以上＝50日分。
要件：離職の日以前1年間に被保険者期間が通算6か月以上・ハローワークへ求職の申込み・失業の状態にあること。
受給期限は離職日の翌日から1年（延長できない）。待期は7日間。
基本手当（一般の被保険者）の所定給付日数は90日〜360日。
Sources (fetched 2026-12-24 JST):
厚生労働省 離職されたみなさまへ〈高年齢求職者給付金のご案内〉 https://www.mhlw.go.jp/content/11600000/000695108.pdf
ハローワークインターネットサービス 基本手当について https://www.hellowork.mhlw.go.jp/insurance/insurance_basicbenefit.html
愛知労働局 高年齢求職者給付金はこんな制度です https://jsite.mhlw.go.jp/aichi-hellowork/content/contents/001906161.pdf"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#BDBDBD"


def bag(cx, cy, s=1.0, label="¥"):
    g = (f'<path d="M{cx-34} {cy-70} L{cx+34} {cy-70} L{cx+18} {cy-40} L{cx-18} {cy-40} Z" fill="{GLD}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
         f'<path d="M{cx-22} {cy-40} C{cx-120} {cy+10} {cx-100} {cy+100} {cx} {cy+100} C{cx+100} {cy+100} {cx+120} {cy+10} {cx+22} {cy-40} Z" fill="{GLD}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         + txt(cx, cy + 62, label, 84, BLK))
    return grp(cx, cy, s, g)


def old(cx, cy, s=1.0):
    return grp(cx, cy, s, icon("old", cx - 65, cy - 70))


def office(cx, cy, s=1.0):
    g = (f'<rect x="{cx-170}" y="{cy-70}" width="340" height="190" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
         f'<rect x="{cx-190}" y="{cy-130}" width="380" height="64" rx="10" fill="{GRN}" stroke="{BLK}" stroke-width="8"/>'
         + txt(cx, cy - 84, "ハローワーク", 42, WHT)
         + f'<rect x="{cx-30}" y="{cy+20}" width="60" height="100" fill="{BLK}"/>'
         f'<rect x="{cx-136}" y="{cy-36}" width="70" height="60" fill="{BLU}" stroke="{BLK}" stroke-width="6"/>'
         f'<rect x="{cx+66}" y="{cy-36}" width="70" height="60" fill="{BLU}" stroke="{BLK}" stroke-width="6"/>')
    return grp(cx, cy, s, g)


def d0(t, T):
    out = head(t, "65歳をすぎて失業", 84, "最大50日分を一度に", 96)
    out += old(250, 760 - 8 * abs(math.sin(t * 4)), 1.8)
    t1 = 0.5 * T
    p = prog(t, t1, 1.0)
    out += bag(720, 720, 1.15 + 0.35 * p)
    n = int(round(50 * p))
    out += grp(720, 950, 1 + 0.1 * (1 if 0 < p < 1 else 0), txt(720, 975, f"{n}日分" if p > 0 else "？日分", 84, PNK if p >= 1 else BLK))
    return out


def d1(t, T):
    out = head(t, "名前は", 76, "高年齢求職者給付金", 96)
    out += grp(230, 700, pop(t, 0.2), card(110, 600, 240, 200, txt(230, 690, "雇用", 60, GRN) + txt(230, 760, "保険", 60, GRN)))
    out += old(860, 680, 1.2 * pop(t, 0.35))
    t1 = 0.4 * T
    # five coins leave, merging into one bag on arrival
    p = prog(t, t1, 1.1)
    if 0 < p < 1:
        for k in range(5):
            spread = (k - 2) * 46 * (1 - p)
            out += coin(370 + 250 * p, 700 + spread - 50 * math.sin(p * math.pi), 28)
    out += bag(620, 700, 0.75 * pop(t, t1 + 1.0))
    out += grp(540, 945, pop(t, t1 + 1.2), pill(540, 945, "まとめて1回で出る", 46, 540, PNK))
    out += grp(860, 830, pop(t, 0.6), pill(860, 830, "65歳以上", 40, 240))
    return out


def d2(t, T):
    out = head(t, "入っていた期間で", 80, "30日分か50日分", 104)
    base = 960
    out += f'<line x1="150" y1="{base+4}" x2="930" y2="{base+4}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    for k, (lab, v, col, t0) in enumerate((("1年未満", 30, BLK, 0.18 * T), ("1年以上", 50, PNK, 0.55 * T))):
        cx = 330 + k * 400
        p = prog(t, t0, 0.7)
        h = v * 5.6 * p
        if p > 0:
            out += f'<rect x="{cx-110}" y="{base-h:.1f}" width="220" height="{h:.1f}" rx="10" fill="{col}" stroke="{BLK}" stroke-width="7"/>'
            # day-lines inside the bar (every 10 days)
            for d in range(10, v, 10):
                if d * 5.6 < h:
                    out += f'<line x1="{cx-106}" y1="{base-d*5.6:.1f}" x2="{cx+106}" y2="{base-d*5.6:.1f}" stroke="{WHT}" stroke-width="4" opacity="0.6"/>'
            out += txt(cx, base - h - 22, f"{int(round(v*p))}日分", 66, col)
        out += grp(cx, base - 40, pop(t, t0 - 0.1, 0.3), txt(cx, base - 24, lab, 44, WHT))
    return out


def d3(t, T):
    out = head(t, "条件は", 76, "直前1年に6か月以上", 92)
    out += grp(540, 590, pop(t, 0.2), txt(540, 608, "やめる前の1年間", 50))
    t1 = 0.3 * T
    for k in range(12):
        x = 108 + k * 73
        on = k >= 6 and t > t1 + (k - 6) * 0.16
        sc = 1 + 0.25 * max(0, 1 - abs(t - t1 - (k - 6) * 0.16 - 0.08) / 0.1) if k >= 6 else 1
        g = f'<rect x="{x}" y="650" width="62" height="90" rx="10" fill="{GRN if on else WHT}" stroke="{BLK}" stroke-width="6"/>' + txt(x + 31, 712, str(k + 1), 36, WHT if on else GRY)
        out += grp(x + 31, 695, pop(t, 0.25 + k * 0.03, 0.2) * sc, g)
    out += grp(730, 790, pop(t, t1 + 1.1), txt(765, 806, "6か月以上 入っていた", 44, GRN))
    t2 = 0.68 * T
    out += grp(540, 915, pop(t, t2), card(130, 860, 820, 120, txt(540, 940, "＋ ハローワークで求職の申込み", 46)))
    return out


def d4(t, T):
    out = head(t, "ただし ふつうの失業手当は", 70, "90日から。日数は少なめ", 80)
    rows = [("ふつうの失業手当（基本手当）", 90, BLK, "90日〜", 0.1 * T), ("65歳からの給付金", 50, PNK, "30・50日", 0.38 * T)]
    for k, (lab, v, col, val, t0) in enumerate(rows):
        y = 560 + k * 150
        out += grp(300, y + 20, pop(t, t0, 0.3), txt(130, y + 36, lab, 40, BLK, "start"))
        w = v * 6.2 * prog(t, t0 + 0.15, 0.6)
        out += hbar(130, y + 52, w, col, h=64)
        if k == 0 and w > 500:  # arrow head: "and more"
            out += f'<polygon points="{130+w+8:.0f},{y+52} {130+w+60:.0f},{y+84} {130+w+8:.0f},{y+116}" fill="{BLK}"/>'
        out += grp(130 + v * 6.2 + 140, y + 84, pop(t, t0 + 0.6, 0.3), txt(130 + v * 6.2 + (76 if k == 0 else 22), y + 102, val, 50, col, "start"))
    t2 = 0.7 * T
    out += grp(540, 930, pop(t, t2), pill(540, 930, "期限：やめた翌日から1年", 46, 680, PNK))
    return out


def d5(t, T):
    out = head(t, "やめたら まず", 80, "ハローワークへ", 120)
    out += office(700, 700, pop(t, 0.2))
    # the pensioner walks toward the office
    p = prog(t, 0.4, 0.45 * T)
    out += old(180 + 260 * p, 760 - 12 * abs(math.sin(t * 8)) * (1 if p < 0.99 else 0.3), 0.9)
    return out + follow(t, 0.5 * T)


SCENES = [
    dict(narr=["65歳からの失業にも、お金が出ます。", "最大50日分を、一度に。"], cap="65歳からの失業のお金", note="※失業手当の1日分×最大50日", draw=d0,
         sfx=[(0.0, "whoosh"), ("f0.5", "drop"), ("f0.5+1.0", "ding")]),
    dict(narr=["名前は、高年齢求職者給付金。", "65歳以上の人が対象です。"], cap="高年齢求職者給付金", draw=d1,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.35, "pop"), ("f0.4", "swish"), ("f0.4+1.0", "ding")]),
    dict(narr=["加入が1年未満なら30日分。", "1年以上なら50日分。"], cap="1年以上なら50日分", note="※失業手当の1日分×日数", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.18", "tick"), ("f0.55", "tick"), ("f0.55+0.7", "ding")]),
    dict(narr=["条件は、直前の1年間に、6か月以上の加入。", "ハローワークへの申込みも必要。"], cap="6か月以上＋求職の申込み", csize=56, draw=d3,
         sfx=[(0.0, "whoosh")] + [(f"f0.3+{k*0.16:.2f}", "tick") for k in range(6)] + [("f0.68", "pop")]),
    dict(narr=["ただし、ふつうの失業手当は90日から。", "期限は、やめた次の日から1年。"], cap="期限は翌日から1年", draw=d4,
         sfx=[(0.0, "whoosh"), ("f0.1", "tick"), ("f0.38", "tick"), ("f0.7", "ding")]),
    dict(narr=["やめたら、まずハローワークへ。", "フォローして、お金の仕組みを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.5", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v131_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v131_konenreikyushoku.mp4")
