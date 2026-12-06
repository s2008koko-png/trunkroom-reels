"""#076 最低賃金 — 時給の最低ライン。令和8年度 全国加重平均1,177円（前年度1,121円）・東京1,280円〜宮崎1,085円・すべての労働者が対象・下回る約束は無効で差額の支払い・手当などは除いて比べる。
Sources (fetched 2026-12-06):
厚生労働省 全ての都道府県で地域別最低賃金の改定額が答申されました（令和8年度：全国加重平均1,177円・昨年度1,121円・最高1,280円・最低1,085円）
  https://www.mhlw.go.jp/stf/newpage_75950.html
厚生労働省 最低賃金制度サイト 地域別最低賃金の全国一覧（令和8年度：東京都1,280円・大阪府1,231円・北海道1,131円・宮崎県1,085円）
  https://saiteichingin.mhlw.go.jp/table/page_list_nationallist.html
厚生労働省 最低賃金制度とは（最低賃金未満の定めは無効・差額の支払い・地域別最低賃金は50万円以下の罰金）
  https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/chingin/newpage_43880.html
厚生労働省 最低賃金制度の概要（都道府県内の事業場で働くすべての労働者に適用・派遣労働者は派遣先の最低賃金・対象は毎月支払われる基本的な賃金）
  https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/chingin/newpage_43875.html
厚生労働省 最低賃金制度サイト よくあるご質問（通勤手当・賞与・割増賃金・家族手当・精皆勤手当は対象外）
  https://saiteichingin.mhlw.go.jp/faq/page_faq_02.html"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

GRY = "#BBBBBB"


def person(cx, cy, col):
    """Simple worker: head + rounded body, ~150 wide, 230 tall, centred on (cx, cy)."""
    return (f'<path d="M{cx-75} {cy+115} L{cx-75} {cy+20} Q{cx-75} {cy-40} {cx} {cy-40} Q{cx+75} {cy-40} {cx+75} {cy+20} L{cx+75} {cy+115} Z" fill="{col}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
            f'<circle cx="{cx}" cy="{cy-70}" r="48" fill="#FFD9B0" stroke="{BLK}" stroke-width="8"/>'
            f'<circle cx="{cx-16}" cy="{cy-74}" r="6" fill="{BLK}"/><circle cx="{cx+16}" cy="{cy-74}" r="6" fill="{BLK}"/>'
            f'<path d="M{cx-14} {cy-52} Q{cx} {cy-40} {cx+14} {cy-52}" fill="none" stroke="{BLK}" stroke-width="5" stroke-linecap="round"/>')


def d0(t, T):
    out = head(t, "時給には法律で決まった", 76, "最低ラインがある", 104)
    t0 = 0.5 * T
    p = prog(t, t0, 1.0)
    val = int(round(1121 + 56 * p))
    out += txt(540, 730, f"{val:,}円", 170, PNK if p >= 1 else BLK)
    fy = 965 - 55 * p
    floor_ = f'<line x1="110" y1="{fy:.1f}" x2="970" y2="{fy:.1f}" stroke="{PNK}" stroke-width="16" stroke-linecap="round" stroke-dasharray="46 26"/>'
    for k, x in enumerate((190, 310, 430)):
        out += coin(x, fy - 56 - 10 * abs(math.sin(t * 5 + k)), 44)
    out += floor_
    out += grp(760, 830, pop(t, t0 + 1.0), pill(760, 830, "去年より+56円", 44, 400))
    return out


def d1(t, T):
    out = head(t, "金額は", 84, "都道府県でちがう", 100)
    rows = [("東京", 1280, PNK), ("大阪", 1231, BLU), ("北海道", 1131, BLU), ("宮崎", 1085, GRN)]
    for k, (lab, v, col) in enumerate(rows):
        t0 = 0.1 * T + k * 0.17 * T
        y, w = 560 + k * 108, v * 0.36
        out += grp(190, y + 34, pop(t, t0, 0.3), txt(120, y + 52, lab, 48, BLK, "start"))
        out += hbar(290, y, w * prog(t, t0 + 0.1, 0.5), col, 70)
        out += grp(290 + w + 100, y + 34, pop(t, t0 + 0.45, 0.3), txt(290 + w + 18, y + 54, f"{v:,}円", 52, BLK, "start"))
    return out


def d2(t, T):
    out = head(t, "そこで働く", 84, "すべての人が対象", 100)
    for k, (cx, col, name) in enumerate(((230, PNK, "正社員"), (540, BLU, "パート"), (850, GLD, "アルバイト"))):
        t0 = 0.25 + k * 0.3
        out += grp(cx, 720, pop(t, t0), person(cx, 720 - 12 * abs(math.sin(t * 4 + k)), col))
        out += grp(cx, 925, pop(t, t0 + 0.2), pill(cx, 925, name, 44, 280))
    return out


def d3(t, T):
    out = head(t, "これより低い約束は", 84, "無効になる", 130)
    doc = card(150, 555, 440, 330) + txt(370, 625, "契約書", 52)
    doc += f'<line x1="190" y1="650" x2="550" y2="650" stroke="{BLK}" stroke-width="6"/>'
    doc += txt(370, 712, "時給", 44) + txt(370, 772, "最低より低い額", 44, BLU)
    out += grp(370, 720, pop(t, 0.2), doc)
    t1, t2 = 0.3 * T, 0.6 * T
    stamp = (f'<rect x="330" y="790" width="250" height="112" rx="16" fill="{WHT}" stroke="{PNK}" stroke-width="12"/>' + txt(455, 876, "無効", 84, PNK))
    out += grp(455, 846, pop(t, t1, 0.25), stamp, rot=-10)
    out += grp(800, 720, pop(t, t2), coin(800, 700 - 14 * abs(math.sin(t * 5)), 80) + txt(800, 850, "差額", 60, PNK))
    out += grp(690, 955, pop(t, t2 + 0.2), pill(690, 955, "会社は差額を払う", 44, 480))
    return out


def d4(t, T):
    out = head(t, "くらべるのは", 84, "基本の賃金だけ", 110)
    left = (f'<rect x="100" y="590" width="370" height="370" rx="20" fill="{WHT}" stroke="{PNK}" stroke-width="12"/>'
            + coin(285, 700, 66) + txt(285, 845, "基本の賃金", 56, PNK) + txt(285, 915, "これでくらべる", 38))
    out += grp(285, 775, pop(t, 0.2), left)
    for k, lab in enumerate(("通勤手当", "残業代", "ボーナス", "家族手当")):
        y = 615 + k * 100
        t0 = 0.3 * T + k * 0.14 * T
        off = t > t0 + 0.35
        p = pill(720, y, lab, 44, 360, GRY if off else BLK, BLK if off else WHT)
        if off:
            p += grp(895, y, pop(t, t0 + 0.35, 0.25), f'<circle cx="895" cy="{y}" r="30" fill="{PNK}" stroke="{BLK}" stroke-width="6"/><path d="M881 {y-14} L909 {y+14} M909 {y-14} L881 {y+14}" stroke="{WHT}" stroke-width="9" stroke-linecap="round"/>')
        out += grp(740, y, pop(t, t0, 0.3), p)
    return out


def d5(t, T):
    out = head(t, "自分の時給と", 90, "くらべてみよう", 110)
    a = 6 * math.sin(t * 2.6)
    plank = (f'<rect x="170" y="752" width="740" height="22" rx="11" fill="{BLK}"/>'
             + f'<rect x="190" y="630" width="290" height="120" rx="18" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>' + txt(335, 708, "自分の時給", 48)
             + f'<rect x="600" y="630" width="290" height="120" rx="18" fill="{PNK}" stroke="{BLK}" stroke-width="8"/>' + txt(745, 708, "最低賃金", 52, WHT))
    out += grp(540, 763, pop(t, 0.2), plank, rot=a)
    out += grp(540, 810, pop(t, 0.2), f'<polygon points="540,770 495,850 585,850" fill="{GLD}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>')
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["時給には、法律の最低ラインがあります。", "全国平均は、1,177円。"], cap="最低賃金は平均1,177円", note="※令和8年度 地域別最低賃金の全国加重平均", draw=d0,
         sfx=[(0.0, "whoosh"), ("f0.5", "drop"), ("f0.5+1.0", "ding")]),
    dict(narr=["東京は1,280円、宮崎は1,085円と、都道府県でちがいます。"], cap="1,085円〜1,280円", note="※令和8年度の地域別最低賃金（時間額）", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.1", "tick"), ("f0.27", "tick"), ("f0.44", "tick"), ("f0.61", "tick")]),
    dict(narr=["そこではたらく、すべての労働者が対象。", "派遣の人は、派遣先の金額です。"], cap="派遣は派遣先の金額", draw=d2,
         sfx=[(0.0, "whoosh"), (0.25, "pop"), (0.55, "pop"), (0.85, "pop")]),
    dict(narr=["これより低い約束は、無効。", "会社は、差額を払わなければなりません。"], cap="差額の支払いが必要", draw=d3,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.3", "chomp"), ("f0.6", "ding")]),
    dict(narr=["くらべるのは、基本の賃金だけ。", "通勤手当や残業代は、入れません。"], cap="手当などは入れない", note="※通勤手当・割増賃金・賞与・家族手当など", draw=d4,
         sfx=[(0.0, "whoosh"), (0.2, "pop")] + [(f"f{0.3+0.14*k:.2f}+0.35", "tick") for k in range(4)]),
    dict(narr=["自分の時給と、くらべてみよう。", "フォローして、学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v076_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v076_saichin.mp4")
