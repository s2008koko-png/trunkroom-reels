"""#110 埋葬料（健康保険から5万円）— 協会けんぽ
被保険者が業務外の事由で亡くなった場合：生計を維持されていた方に「埋葬料」50,000円。
  生計維持＝生活費の一部でも維持されていればよい（民法上の親族・同一世帯かは問わない）。
  埋葬料を申請できる方がいない場合：埋葬を行った方に「埋葬費」＝実際に埋葬に要した費用（上限50,000円）。
被扶養者が亡くなった場合：被保険者に「家族埋葬料」50,000円。
申請が必要（健康保険埋葬料（費）支給申請書を協会けんぽ支部へ）。
時効：受けることができるようになった日の翌日から2年。起算日は埋葬料＝死亡した日の翌日（埋葬費は埋葬を行った日の翌日）。
Sources (fetched 2026-12-17):
協会けんぽ ご本人・ご家族が亡くなったとき
  https://www.kyoukaikenpo.or.jp/benefit/burial_charges/index.html
協会けんぽ よくあるご質問（埋葬料・埋葬費）
  https://www.kyoukaikenpo.or.jp/faq/benefit/008/index.html
協会けんぽ よくあるご質問 健康保険給付について（申請期限・時効の起算日）
  https://www.kyoukaikenpo.or.jp/g6/cat620/r304/"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zeikit import *  # noqa: F401,F403

SKIN, GRY, LAV = "#FFD9B0", "#9AA0A6", "#B9A7F0"
NOTE = "※協会けんぽの場合"


def person(cx, cy, col=GRN, s=1.0, op=1.0):
    g = (f'<path d="M{cx-66} {cy+105} L{cx-66} {cy+28} Q{cx-66} {cy-16} {cx} {cy-16} Q{cx+66} {cy-16} {cx+66} {cy+28} L{cx+66} {cy+105} Z" fill="{col}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>'
         f'<circle cx="{cx}" cy="{cy-58}" r="48" fill="{SKIN}" stroke="{BLK}" stroke-width="8"/>'
         f'<circle cx="{cx-16}" cy="{cy-62}" r="6" fill="{BLK}"/><circle cx="{cx+16}" cy="{cy-62}" r="6" fill="{BLK}"/>')
    return grp(cx, cy, s, g, op=op)


def flower(cx, cy, s=1.0, rot=0.0):
    g = f'<path d="M{cx} {cy+20} Q{cx+14} {cy+80} {cx} {cy+130}" fill="none" stroke="{GRN}" stroke-width="10" stroke-linecap="round"/>'
    for k in range(6):
        a = k * math.pi / 3
        g += f'<circle cx="{cx+34*math.cos(a):.1f}" cy="{cy+34*math.sin(a):.1f}" r="24" fill="{WHT}" stroke="{BLK}" stroke-width="6"/>'
    g += f'<circle cx="{cx}" cy="{cy}" r="22" fill="{GLD}" stroke="{BLK}" stroke-width="6"/>'
    return grp(cx, cy + 40, s, g, rot=rot)


def kenpo(cx, cy, s=1.0):
    """Health-insurance office: building with a cross sign, ~190 wide."""
    g = (f'<rect x="{cx-95}" y="{cy-90}" width="190" height="200" rx="10" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
         f'<rect x="{cx-95}" y="{cy-90}" width="190" height="62" rx="10" fill="{GRN}" stroke="{BLK}" stroke-width="8"/>'
         + txt(cx, cy - 45, "健康保険", 38, WHT)
         + f'<rect x="{cx-14}" y="{cy-8}" width="28" height="80" fill="{PNK}"/><rect x="{cx-40}" y="{cy+18}" width="80" height="28" fill="{PNK}"/>')
    return grp(cx, cy, s, g)


def envelope(cx, cy, text, s=1.0, rot=0.0):
    g = (f'<rect x="{cx-170}" y="{cy-95}" width="340" height="190" rx="14" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
         f'<path d="M{cx-170} {cy-88} L{cx} {cy-10} L{cx+170} {cy-88}" fill="none" stroke="{BLK}" stroke-width="7" stroke-linejoin="round"/>'
         + txt(cx, cy + 68, text, 76, PNK))
    return grp(cx, cy, s, g, rot=rot)


def form(cx, cy, s=1.0, rot=0.0):
    g = (f'<rect x="{cx-110}" y="{cy-140}" width="220" height="280" rx="12" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
         f'<rect x="{cx-88}" y="{cy-118}" width="176" height="50" rx="8" fill="{PNK}"/>' + txt(cx, cy - 80, "申請書", 38, WHT))
    for k in range(4):
        g += f'<line x1="{cx-80}" y1="{cy-30+k*42}" x2="{cx+80-(50 if k == 3 else 0)}" y2="{cy-30+k*42}" stroke="{BLK}" stroke-width="8" opacity="0.4" stroke-linecap="round"/>'
    return grp(cx, cy, s, g, rot=rot)


def flow(t, t0, x0, y0, x1, y1, n=3, r=38):
    """Coins hopping from (x0,y0) to (x1,y1) on a loop after t0."""
    out = ""
    if t <= t0:
        return out
    for k in range(n):
        ph = ((t - t0) * 0.7 - k / n) % 1
        if (t - t0) * 0.7 < k / n:
            continue
        out += coin(x0 + (x1 - x0) * ph, y0 + (y1 - y0) * ph - 110 * math.sin(math.pi * ph), r)
    return out


def d0(t, T):
    out = head(t, "家族が亡くなったとき", 84, "健康保険から5万円", 100)
    out += flower(230, 700, 1.25, rot=5 * math.sin(t * 2))
    t0 = 0.3 * T
    out += envelope(650, 720 - 8 * abs(math.sin(t * 4)), "5万円", 1.25 * pop(t, t0), rot=-4)
    out += grp(650, 925, pop(t, t0 + 0.5) * (1 + 0.03 * math.sin(t * 8)), pill(650, 925, "埋葬料", 56, 300, PNK))
    return out


def d1(t, T):
    out = head(t, "もらえるのは", 100, "生活を支えられていた人", 82)
    out += kenpo(210, 720)
    out += person(540, 600, GRY, 0.55 * pop(t, 0.15), op=0.45)
    out += grp(540, 690, pop(t, 0.35), txt(540, 700, "亡くなった人", 30, BLK))
    out += person(850, 740 - 6 * abs(math.sin(t * 5)), LAV, pop(t, 0.25 * T))
    out += flow(t, 0.45 * T, 330, 860, 760, 860)
    out += grp(540, 945, pop(t, 0.45 * T + 0.4), pill(540, 945, "生活費の一部でもOK", 46, 560, BLK, YEL))
    return out


def d2(t, T):
    out = head(t, "扶養の家族のときも", 92, "本人に5万円", 130)
    out += kenpo(210, 720)
    out += person(850, 740 - 6 * abs(math.sin(t * 5)), BLU, pop(t, 0.15))
    out += grp(850, 890, pop(t, 0.4), pill(850, 890, "加入している本人", 34, 330))
    out += flow(t, 0.35 * T, 330, 830, 760, 830)
    out += grp(540, 600, pop(t, 0.35 * T + 0.5) * (1 + 0.03 * math.sin(t * 8)), envelope(540, 600, "5万円", 0.55))
    return out


def d3(t, T):
    out = head(t, "ただし 申請が必要", 100, "期限は2年", 140)
    out += form(250, 740, pop(t, 0.2), rot=3 * math.sin(t * 3))
    t0 = 0.4 * T
    p = prog(t, t0, 1.4)
    out += f'<rect x="440" y="640" width="500" height="90" rx="16" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    out += hbar(440, 640, 500 * p, PNK, 90)
    out += f'<line x1="690" y1="644" x2="690" y2="726" stroke="{BLK}" stroke-width="4" opacity="0.4"/>'
    out += grp(690, 590, pop(t, t0 - 0.2), txt(440, 610, "亡くなった日の翌日から", 40, BLK, "start"))
    out += grp(565, 790, pop(t, t0 + 0.6, 0.3), txt(565, 800, "1年", 50, BLK))
    out += grp(815, 800, pop(t, t0 + 1.4, 0.3) * (1 + 0.04 * math.sin(t * 9)), txt(815, 830, "2年", 96, PNK))
    out += grp(690, 930, pop(t, t0 + 1.7), pill(690, 930, "自動では入らない", 46, 480, BLK, YEL))
    return out


def d4(t, T):
    out = head(t, "支えられていた人がいないとき", 62, "埋葬した人に実費", 104)
    r = (f'<path d="M150 560 L410 560 L410 900 L384 880 L358 900 L332 880 L306 900 L280 880 L254 900 L228 880 L202 900 L176 880 L150 900 Z" '
         f'fill="{WHT}" stroke="{BLK}" stroke-width="8" stroke-linejoin="round"/>' + txt(280, 625, "領収書", 42, BLK))
    for k in range(3):
        r += f'<line x1="185" y1="{680+k*52}" x2="{375-(60 if k == 2 else 0)}" y2="{680+k*52}" stroke="{BLK}" stroke-width="8" opacity="0.4" stroke-linecap="round"/>'
    out += grp(280, 730, pop(t, 0.2), r, rot=2 * math.sin(t * 3))
    t0 = 0.4 * T
    p = prog(t, t0, 1.0)
    out += f'<rect x="500" y="640" width="440" height="90" rx="16" fill="{WHT}" stroke="{BLK}" stroke-width="8"/>'
    out += hbar(500, 640, 440 * p, GLD, 90)
    out += f'<line x1="940" y1="600" x2="940" y2="770" stroke="{PNK}" stroke-width="12" stroke-linecap="round"/>'
    out += grp(720, 590, pop(t, t0 - 0.2), txt(500, 610, "かかった費用", 44, BLK, "start"))
    out += grp(760, 850, pop(t, t0 + 1.0) * (1 + 0.03 * math.sin(t * 8)), pill(760, 850, "上限 5万円", 60, 400, PNK))
    return out


def d5(t, T):
    out = head(t, "申請しないと", 100, "もらえないお金", 120)
    out += form(280, 700, 0.85 * pop(t, 0.2), rot=4 * math.sin(t * 3))
    out += envelope(690, 700 - 16 * abs(math.sin(t * 5)), "5万円", 0.95 * pop(t, 0.35), rot=-4)
    return out + follow(t, 0.45 * T)


SCENES = [
    dict(narr=["健康保険に入っている人が亡くなると、5万円が出ます。"], cap="埋葬料 5万円", note="※協会けんぽ・仕事以外で亡くなった場合", draw=d0,
         sfx=[(0.0, "whoosh"), ("f0.3", "pop"), ("f0.3+0.5", "ding")]),
    dict(narr=["もらえるのは、その人に生活を支えられていた人です。"], cap="生活を支えられていた人", note=NOTE, draw=d1,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.25", "pop"), ("f0.45", "tick"), ("f0.45+0.4", "pop")]),
    dict(narr=["扶養している家族が亡くなったときも、加入している本人に5万円。"], cap="家族のときも5万円", note="※家族埋葬料", draw=d2,
         sfx=[(0.0, "whoosh"), (0.15, "pop"), ("f0.35", "tick"), ("f0.35+0.5", "ding")]),
    dict(narr=["ただし、自動では入りません。", "申請が必要で、期限は亡くなった日の翌日から2年です。"], cap="申請の期限は2年", note=NOTE, draw=d3,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.4", "drop"), ("f0.4+1.4", "ding")]),
    dict(narr=["支えられていた人が、いないときは、埋葬をした人に、実費で5万円まで。"], cap="実費で5万円まで", note="※埋葬費", draw=d4,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), ("f0.4", "drop"), ("f0.4+1.0", "pop")]),
    dict(narr=["申請しないと、もらえないお金です。", "フォローして、お金のしくみを学ぼう。"], cap="フォローして学ぼう", draw=d5,
         sfx=[(0.0, "whoosh"), (0.2, "pop"), (0.35, "pop"), ("f0.45", "ding")]),
]

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    if sys.argv[1:] == ["preview"]:
        print(preview(SCENES, "out/v110_sheet.png"))
    elif sys.argv[1:] == ["readings"]:
        readings(SCENES)
    else:
        build(SCENES, "out/v110_maisoryo.mp4")
