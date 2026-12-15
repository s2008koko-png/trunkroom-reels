"""#102 暗号資産（ビットコインなど）の税金 — 売却・商品購入での使用・ほかの暗号資産との交換で、
取得価額より高くなっていた分が所得になる（国税庁FAQ 1-1〜1-3）。原則として雑所得（総合課税）で、
給与など他の所得と合算して所得税の税率（5%〜45%）がかかる。雑所得の損失は給与所得など他の所得と通算できない。
給与を1か所から受けていて、給与所得・退職所得以外の所得の合計額が20万円を超える人は確定申告が必要（No.1900）。
令和8年度税制改正：暗号資産取引業者を通じた特定暗号資産の譲渡は20%（所得税15%・住民税5%）の申告分離課税の
対象とされたが、適用開始は「金融商品取引法及び資金決済に関する法律の一部を改正する法律の施行の日の属する年の
翌年1月1日」以後の譲渡から（それまでは現行どおり）。
Sources (fetched 2026-12-15):
国税庁 暗号資産等に関する税務上の取扱い及び計算書について
  https://www.nta.go.jp/publication/pamph/shotoku/kakuteishinkokukankei/kasoutuka/
国税庁 暗号資産等に関する税務上の取扱いについて（FAQ）令和7年12月26日
  https://www.nta.go.jp/publication/pamph/pdf/virtual_currency_faq_03.pdf
国税庁 No.1524 暗号資産を使用することにより利益が生じた場合の課税関係 [令和8年4月1日現在法令等]
  https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1524.htm
国税庁 No.2260 所得税の税率 [令和8年4月1日現在法令等]
  https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2260.htm
国税庁 No.1900 給与所得者で確定申告が必要な人 [令和8年4月1日現在法令等]
  https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1900.htm
国税庁 株式等や土地・建物等を譲渡した場合の令和8年度税制改正のあらまし
  https://www.nta.go.jp/publication/pamph/joto-sanrin/r08aramashi.pdf"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

ORG = "#FF9A1F"


def ccoin(cx, cy, r=60, col=ORG, s=1.0, rot=0.0):
    """Generic digital coin (hexagon mark, no real logo)."""
    pts = " ".join(f"{cx + r * 0.5 * math.cos(math.radians(60 * k + 30)):.1f},{cy + r * 0.5 * math.sin(math.radians(60 * k + 30)):.1f}" for k in range(6))
    g = (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{col}" stroke="{BLK}" stroke-width="7"/>'
         f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r*0.8:.1f}" fill="none" stroke="{WHT}" stroke-width="4" opacity="0.7"/>'
         f'<polygon points="{pts}" fill="{WHT}" stroke="{BLK}" stroke-width="5" stroke-linejoin="round"/>')
    return grp(cx, cy, s, g, rot=rot)


def bag(cx, cy, s=1.0, col=PNK):
    g = (f'<path d="M{cx-45} {cy-70} Q{cx} {cy-160} {cx+45} {cy-70}" fill="none" stroke="{BLK}" stroke-width="12" stroke-linecap="round"/>'
         f'<rect x="{cx-100}" y="{cy-75}" width="200" height="190" rx="16" fill="{col}" stroke="{BLK}" stroke-width="8"/>'
         f'<rect x="{cx-100}" y="{cy-75}" width="200" height="40" fill="{PNK2}" stroke="{BLK}" stroke-width="8"/>')
    return grp(cx, cy, s, g)


def stamp(cx, cy, text, size=76, w=440, col=PNK):
    h = size * 1.7
    return (f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="16" fill="{WHT}" stroke="{col}" stroke-width="12"/>'
            + txt(cx, cy + size * 0.36, text, size, col))


def tri_down(cx, y, w=44, h=30):
    return f'<polygon points="{cx-w/2},{y} {cx+w/2},{y} {cx},{y+h}" fill="{BLK}"/>'


def d0(t, T):
    out = head(t, "ビットコインで買い物", 84, "それ 税金の対象かも", 92)
    t0 = 0.3 * T
    p = prog(t, t0, 0.8)
    out += pill(250, 600, "暗号資産", 44, 260)
    bounce = 1 + 0.12 * math.sin((t - t0 - 0.8) * 18) * clamp(1 - (t - t0 - 0.8) / 0.5) if t > t0 + 0.8 else 1
    out += bag(760, 730, bounce)
    out += f'<circle cx="250" cy="730" r="70" fill="none" stroke="{BLK}" stroke-width="6" stroke-dasharray="14 12" opacity="0.4"/>'
    if p < 0.98:
        out += ccoin(250 + 510 * p, 730 - 150 * math.sin(math.pi * p) + (6 * math.sin(t * 7) if p == 0 else 0), 70, s=1 - 0.35 * p, rot=360 * p)
    out += grp(540, 935, pop(t, t0 + 0.9) * (1 + 0.03 * math.sin(t * 8)), stamp(540, 935, "もうけが出たら課税", 66, 680), rot=-3)
    return out


def d1(t, T):
    out = head(t, "税金の対象になるのは", 84, "この3つのとき", 120)
    for k, lab in enumerate(("売る", "使う", "交換")):
        x, t0 = 100 + k * 300, (0.05 + 0.2 * k) * T
        cx = x + 140
        tgt = (coin(cx, 778, 44) if k == 0 else bag(cx, 790, 0.42, BLU) if k == 1 else ccoin(cx, 778, 44, BLU, rot=-t * 90))
        inner = (card(x, 550, 280, 350) + ccoin(cx, 628 + 6 * math.sin(t * 6 + k), 48, rot=t * 90 if k == 2 else 0)
                 + tri_down(cx, 692 + 5 * math.sin(t * 8 + k)) + tgt + txt(cx, 884, lab, 62))
        out += grp(cx, 725, pop(t, t0), inner)
    out += grp(540, 955, pop(t, 0.65 * T), pill(540, 955, "買った値段より高い分＝もうけ", 42, 700, PNK))
    return out


def d2(t, T):
    out = head(t, "20万円で買って", 96, "30万円で売ると？", 104)
    base = 985
    out += f'<line x1="130" y1="{base+4}" x2="700" y2="{base+4}" stroke="{BLK}" stroke-width="8" stroke-linecap="round"/>'
    h1 = 220 * prog(t, 0.08 * T, 0.6)
    h2 = 330 * prog(t, 0.38 * T, 0.7)
    if h1 > 1:
        out += f'<rect x="170" y="{base-h1:.1f}" width="200" height="{h1:.1f}" rx="8" fill="{BLU}" stroke="{BLK}" stroke-width="6"/>'
    if h1 > 90:
        out += txt(270, base - 30, "買った", 50, WHT)
    out += grp(270, base - 250, pop(t, 0.08 * T + 0.5, 0.3), txt(270, base - 248, "20万円", 60))
    if h2 > 1:
        lo = min(h2, 220)
        out += f'<rect x="460" y="{base-lo:.1f}" width="200" height="{lo:.1f}" rx="8" fill="{BLU}" stroke="{BLK}" stroke-width="6"/>'
        if h2 > 220:
            out += f'<rect x="460" y="{base-h2:.1f}" width="200" height="{h2-220:.1f}" rx="8" fill="{PNK}" stroke="{BLK}" stroke-width="6"/>'
    if h2 > 90:
        out += txt(560, base - 30, "売った", 50, WHT)
    out += grp(560, base - 360, pop(t, 0.38 * T + 0.6, 0.3), txt(560, base - 358, "30万円", 60))
    box = card(700, 640, 280, 210) + txt(840, 718, "もうけ", 56) + txt(840, 812, "10万円", 80, PNK)
    out += grp(840, 745, pop(t, 0.38 * T + 0.9) * (1 + 0.03 * math.sin(t * 8)), box)
    return out


def d3(t, T):
    out = head(t, "もうけは原則 雑所得", 88, "給料と合算して税率が決まる", 68)
    out += grp(235, 890, pop(t, 0.1), f'<rect x="110" y="800" width="250" height="180" rx="12" fill="{BLU}" stroke="{BLK}" stroke-width="8"/>' + txt(235, 912, "給料", 68, WHT))
    p = clamp((t - 0.15 * T) / 0.45) ** 2
    y = 540 + 150 * p
    if t > 0.15 * T - 0.3:
        sq = 1 + 0.08 * math.sin((t - 0.15 * T - 0.45) * 20) * clamp(1 - (t - 0.15 * T - 0.45) / 0.4) if p >= 1 else 1
        out += grp(235, y + 55, sq, f'<rect x="110" y="{y:.1f}" width="250" height="110" rx="12" fill="{ORG}" stroke="{BLK}" stroke-width="8"/>' + txt(235, y + 73, "もうけ", 52, BLK))
    r = [5, 10, 20, 23, 33, 40, 45]
    return out + vbars(t, r, [f"{v}%" for v in r], x0=450, t0=0.42 * T, step=(0.5 * T) / 7, hi=PNK)


def d4(t, T):
    out = head(t, "会社員は 給料以外で", 84, "20万円こえたら確定申告", 76)
    x0, w, y, h = 130, 820, 650, 90
    f = 25 / 30 * clamp((t - 0.1 * T) / (0.5 * T))
    over = f > 20 / 30
    out += f'<rect x="{x0}" y="{y}" width="{w}" height="{h}" rx="18" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    if f > 0.02:
        out += f'<rect x="{x0+4}" y="{y+4}" width="{w*f-8:.1f}" height="{h-8}" rx="14" fill="{PNK if over else GLD}"/>'
        out += ccoin(x0 + w * f, y + h / 2, 44, rot=t * 200)
    mx = x0 + w * 2 / 3
    out += f'<line x1="{mx:.1f}" y1="{y-30}" x2="{mx:.1f}" y2="{y+h+30}" stroke="{BLK}" stroke-width="8" stroke-dasharray="16 10"/>'
    out += grp(mx, 580, pop(t, 0.15), pill(mx, 580, "20万円", 50, 260, PNK if over else BLK))
    out += txt(x0, y + h + 62, "0円", 44, BLK, "start")
    tc = 0.1 * T + 0.5 * T * 0.8
    out += grp(540, 900, pop(t, tc + 0.1) * (1 + 0.03 * math.sin(t * 8)), stamp(540, 900, "確定申告が必要", 84, 700), rot=-3)
    return out


def d5(t, T):
    out = head(t, "このルールは今後", 92, "変わる予定", 130)
    a = card(90, 560, 400, 240) + txt(290, 640, "いま", 48) + txt(290, 740, "給料と合算", 66)
    b = card(590, 560, 400, 240) + txt(790, 640, "これから", 48, PNK) + txt(790, 736, "対象の取引は20%", 46)
    out += grp(290, 680, pop(t, 0.15), a)
    out += grp(540, 680, pop(t, 0.2 * T), f'<polygon points="{508+8*math.sin(t*8):.1f},640 {508+8*math.sin(t*8):.1f},720 {572+8*math.sin(t*8):.1f},680" fill="{BLK}"/>')
    out += grp(790, 680, pop(t, 0.3 * T), b)
    out += ccoin(455, 585, 34, rot=t * 120, s=pop(t, 0.3)) + ccoin(955, 585, 34, BLU, rot=t * 120, s=pop(t, 0.3 * T + 0.15))
    return out + follow(t, 0.5 * T)


SCENES = [
    dict(narr=["ビットコインで買い物。", "それだけで、税金の対象になることも。"], cap="買い物でも税金の対象に", draw=d0,
         sfx=[(0.0, "whoosh"), ("f0.3", "swish"), ("f0.3+0.8", "pop"), ("f0.3+0.9", "ding")]),
    dict(narr=["売る、使う、ほかのコインにかえる。", "買った値段より高い分が、もうけです。"], cap="値上がり分がもうけ", draw=d1,
         sfx=[(0.0, "whoosh"), ("f0.05", "pop"), ("f0.25", "pop"), ("f0.45", "pop"), ("f0.65", "ding")]),
    dict(narr=["20万円で買って、30万円で売ると、", "もうけは10万円。"], cap="もうけは差額の10万円", note="※手数料などを考えない単純な例", draw=d2,
         sfx=[(0.0, "whoosh"), ("f0.08", "tick"), ("f0.38", "tick"), ("f0.38+0.9", "ding")]),
    dict(narr=["もうけは原則、雑所得。", "給料と合わせて、5から45パーセントの税率。"], cap="給料と合算 5〜45%",
         note="※所得税。原則は雑所得で総合課税", draw=d3, sfx=[(0.0, "whoosh"), ("f0.15+0.45", "drop"), ("f0.92", "ding")]),
    dict(narr=["会社員は、給料以外の所得が1年で20万円をこえると、", "確定申告が必要。"], cap="20万円こえたら申告",
         note="※給料が1か所で年末調整を受ける人の場合", draw=d4, sfx=[(0.0, "whoosh"), ("f0.1", "swish"), ("f0.5+0.1", "ding")]),
    dict(narr=["このルール、今後変わる予定です。", "フォローして、最新をチェック。"], cap="フォローして最新を確認",
         note="※開始は関連する法律の施行の翌年から", draw=d5, sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.3", "pop"), ("f0.5", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v102_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v102_ango.mp4")
