import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 3.1, "在宅ワーク、集中できる場所はありますか？"),
    (3.9, 3.3, "仕事スペースが、モノで埋まっていませんか？"),
    (7.7, 3.3, "使わないモノは預けて、部屋にデスクを。"),
    (11.5, 4.1, "駅から徒歩三十秒。二十四時間出し入れ自由。空調も完備。"),
    (16.1, 3.5, "ディーエストランクルーム代沢。ウェブで内覧予約できます。"),
], total=19.8, bgm="bgm.wav", out="audio.wav")
