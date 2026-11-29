"""#055 教育訓練給付金 — 厚生労働大臣が指定する教育訓練を修了すると、受講費用の一部が雇用保険から支給される。
一般教育訓練：教育訓練経費の20%（上限10万円）。
特定一般教育訓練：40%（上限20万円）。資格取得等＋修了後1年以内に被保険者として雇用で50%（上限25万円）。
専門実践教育訓練：50%（年間上限40万円）。資格取得等＋修了後1年以内に雇用で70%（年間上限56万円）。
さらに賃金が受講開始前とくらべ5%以上上昇で80%（年間上限64万円）※令和6年10月以降に開講（受講開始）した場合。
条件：受講開始日に雇用保険の加入期間3年以上（初めては一般・特定一般1年以上／専門実践2年以上）。離職後1年以内も可。
特定一般・専門実践は受講開始日の2週間前までにハローワークで受給資格確認の手続き。4千円を超えない場合は支給なし。
Sources (fetched 2026-11-29): 厚生労働省 教育訓練給付金 https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/jinzaikaihatsu/kyouiku.html /
ハローワークインターネットサービス 教育訓練給付金 https://www.hellowork.mhlw.go.jp/insurance/insurance_education.html"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#BDBDBD"
NOTE = "※専門実践教育訓練で条件を満たした場合"


def capm(cx, cy, s=1.0, col=BLK, rot=0.0):
    """Original graduation cap ~220px wide at s=1."""
    c = (f'<path d="M{cx-70} {cy+10} L{cx-70} {cy+62} Q{cx} {cy+100} {cx+70} {cy+62} L{cx+70} {cy+10} Z" fill="{col}" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
         f'<polygon points="{cx-110},{cy} {cx},{cy-50} {cx+110},{cy} {cx},{cy+50}" fill="{col}" stroke="{WHT}" stroke-width="5" stroke-linejoin="round"/>'
         f'<line x1="{cx}" y1="{cy}" x2="{cx+92}" y2="{cy+10}" stroke="{GLD}" stroke-width="7"/>'
         f'<line x1="{cx+92}" y1="{cy+10}" x2="{cx+92}" y2="{cy+70}" stroke="{GLD}" stroke-width="7" stroke-linecap="round"/>'
         f'<circle cx="{cx+92}" cy="{cy+78}" r="13" fill="{GLD}" stroke="{BLK}" stroke-width="5"/>')
    return grp(cx, cy, s, c, rot=rot)


def book(cx, cy, s=1.0):
    """Original open book ~220x150."""
    b = (f'<path d="M{cx} {cy-50} Q{cx-60} {cy-80} {cx-110} {cy-60} L{cx-110} {cy+60} Q{cx-60} {cy+40} {cx} {cy+70} Z" fill="{WHT}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<path d="M{cx} {cy-50} Q{cx+60} {cy-80} {cx+110} {cy-60} L{cx+110} {cy+60} Q{cx+60} {cy+40} {cx} {cy+70} Z" fill="{WHT}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>')
    for k in range(3):
        b += f'<line x1="{cx-88}" y1="{cy-30+k*28}" x2="{cx-22}" y2="{cy-22+k*28}" stroke="{BLU}" stroke-width="6" stroke-linecap="round"/>'
        b += f'<line x1="{cx+88}" y1="{cy-30+k*28}" x2="{cx+22}" y2="{cy-22+k*28}" stroke="{BLU}" stroke-width="6" stroke-linecap="round"/>'
    return grp(cx, cy, s, b)


def d0(t, T):
    out = head(t, "資格講座の受講料", 90, "最大80%が出る", 110)
    out += capm(215, 620, 0.8 * pop(t, 0.1))
    out += grp(620, 620, pop(t, 0.2), txt(620, 640, "受講料", 64, BLK))
    t0 = 0.4 * T
    p = prog(t, t0, 1.0)
    out += f'<rect x="130" y="700" width="820" height="130" rx="12" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    w = 812 * 0.8 * p
    if w > 6:
        out += f'<rect x="134" y="704" width="{w:.1f}" height="122" rx="8" fill="{PNK}"/>'
    for k in range(1, 10):
        out += f'<line x1="{130+82*k}" y1="704" x2="{130+82*k}" y2="826" stroke="{BLK}" stroke-width="3" opacity="0.35"/>'
    out += grp(458, 765, pop(t, t0 + 0.9), txt(458, 786, "雇用保険から", 58, WHT))
    out += grp(868, 765, pop(t, t0 + 1.0), txt(868, 782, "自分", 46, BLK))
    out += grp(540, 930, pop(t, t0), txt(540, 965, f"最大 {int(round(80*p))}%", 110, PNK if p >= 1 else BLK))
    return out


def d1(t, T):
    out = head(t, "名前は", 76, "教育訓練給付金", 120)
    out += book(230, 740, pop(t, 0.15))
    out += grp(230, 900, pop(t, 0.3), pill(230, 900, "指定の講座", 42, 270))
    out += grp(390, 740, pop(t, 0.3 * T), txt(390, 770, "→", 80))
    ts = 0.4 * T
    stamp = (f'<circle cx="540" cy="740" r="92" fill="{WHT}" stroke="{PNK}" stroke-width="12"/>' + txt(540, 766, "修了", 76, PNK))
    out += grp(540, 740, pop(t, ts), stamp, rot=-12)
    out += grp(690, 740, pop(t, 0.6 * T), txt(690, 770, "→", 80))
    for k in range(3):
        out += grp(850, 780 - k * 62, pop(t, 0.68 * T + k * 0.15), coin(850, 780 - k * 62, 52))
    out += grp(850, 900, pop(t, 0.68 * T + 0.4), pill(850, 900, "給付金", 42, 220, PNK))
    return out


def d2(t, T):
    out = head(t, "講座は3種類", 100, "20%・40%・50%", 104)
    rows = [("一般", 20, "上限10万円", BLK), ("特定一般", 40, "上限20万円", BLU), ("専門実践", 50, "年上限40万円", PNK)]
    for k, (lab, v, capt, col) in enumerate(rows):
        y, t0 = 548 + k * 148, (0.15 + k * 0.22) * T
        out += grp(250, y + 24, pop(t, t0, 0.3), txt(130, y + 42, lab, 48, BLK, "start"))
        out += grp(780, y + 24, pop(t, t0 + 0.5, 0.3), txt(950, y + 42, capt, 42, BLK, "end"))
        w = v * 11
        out += hbar(130, y + 60, w * prog(t, t0 + 0.1, 0.6), col, 66)
        out += grp(130 + w + 90, y + 94, pop(t, t0 + 0.5, 0.3), txt(130 + w + 20, y + 116, f"{v}%", 64, col, "start"))
    return out


def d3(t, T):
    out = head(t, "資格をとって就職で", 90, "さらに上がる", 120)
    base = 965
    steps = [(150, 200, "50%", "修了", BLK, 0.1), (410, 280, "70%", "資格＋就職", BLU, 0.38), (670, 330, "80%", "賃金5%アップ", PNK, 0.62)]
    out += f'<line x1="130" y1="{base+4}" x2="950" y2="{base+4}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    cx, cy = 280, base - 200 - 95
    for k, (x, h, pc, lab, col, f) in enumerate(steps):
        t0 = f * T
        p = prog(t, t0, 0.5)
        if p > 0:
            out += f'<rect x="{x}" y="{base-h*p:.1f}" width="260" height="{h*p:.1f}" fill="{col}" stroke="{BLK}" stroke-width="6"/>'
        out += grp(x + 130, base - 80, pop(t, t0 + 0.35), txt(x + 130, base - 52, pc, 84, WHT))
        out += grp(x + 130, base - h + 40, pop(t, t0 + 0.45), txt(x + 130, base - h + 54, lab, 36 if k == 2 else 40, WHT))
        if t >= t0 + 0.2:
            cx, cy = x + 130, base - h - 62
    hop = 16 * abs(math.sin(t * 6))
    out += capm(cx, cy - hop, 0.55 * pop(t, 0.1 * T + 0.2))
    return out


def d4(t, T):
    out = head(t, "ただし条件あり", 90, "雇用保険に3年以上", 96)
    out += grp(540, 585, pop(t, 0.15), txt(540, 603, "雇用保険に入っていた期間", 50))
    for k in range(3):
        x, t0 = 130 + k * 280, (0.2 + k * 0.14) * T
        p = prog(t, t0, 0.5)
        out += f'<rect x="{x}" y="640" width="260" height="130" rx="12" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
        if p > 0:
            out += f'<rect x="{x+4}" y="644" width="{252*p:.1f}" height="122" rx="8" fill="{GRN}"/>'
        out += grp(x + 130, 705, pop(t, t0 + 0.3), txt(x + 130, 728, f"{k+1}年", 66, WHT))
    out += grp(540, 860, pop(t, 0.7 * T), pill(540, 860, "はじめてなら 1年以上", 52, 640, PNK))
    out += grp(540, 960, pop(t, 0.7 * T + 0.3), txt(540, 978, "申請はハローワークへ", 48, BLK))
    return out


def d5(t, T):
    out = head(t, "学び直しに", 100, "雇用保険が使える", 110)
    for k, cx in enumerate((250, 540, 830)):
        cy = 690 - 34 * abs(math.sin(t * 6 + k * 0.9))
        out += capm(cx, cy, 0.85 * pop(t, 0.2 + k * 0.15), (BLK, BLU, PNK)[k], rot=-8 + 8 * k)
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["資格の講座の受講料、最大80パーセントが、雇用保険から出ます。"], cap="受講料の一部が出る", note=NOTE, draw=d0,
         sfx=[(0.0, "whoosh"), ("f0.4", "swish"), ("f0.4+1.0", "ding")]),
    dict(narr=["名前は、教育訓練給付金。", "国が指定した講座を、修了すると出ます。"], cap="指定講座を修了すると", draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.4", "chomp"), ("f0.68", "pop"), ("f0.68+0.15", "pop"), ("f0.68+0.3", "pop")]),
    dict(narr=["講座は3種類。", "受講料の20パーセント、40パーセント、50パーセントが出ます。"], cap="種類で割合がちがう",
         note="※教育訓練経費に対する割合と上限額", draw=d2, sfx=[(0.0, "whoosh"), ("f0.15", "tick"), ("f0.37", "tick"), ("f0.59", "tick")]),
    dict(narr=["資格をとって就職すると、70パーセント。", "賃金も上がると、最大80パーセントです。"], cap="50%→70%→80%",
         note="※専門実践教育訓練の場合・年間上限あり", draw=d3, sfx=[(0.0, "whoosh"), ("f0.1", "pop"), ("f0.38", "pop"), ("f0.62", "pop"), ("f0.62+0.4", "ding")]),
    dict(narr=["ただし、条件があります。", "雇用保険に3年以上、はじめてなら1年以上です。"], cap="加入期間の条件がある",
         note="※専門実践は初回2年以上・事前手続きも", draw=d4, sfx=[(0.0, "whoosh"), ("f0.2", "tick"), ("f0.34", "tick"), ("f0.48", "tick"), ("f0.7", "pop")]),
    dict(narr=["学び直しに、雇用保険が使える。", "フォローして学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.35, "pop"), (0.5, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v055_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v055_kyoiku.mp4")
