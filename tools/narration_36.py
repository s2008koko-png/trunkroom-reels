import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 3.0, "初売りで、買いすぎていませんか？"),
    (3.7, 3.2, "新しいモノが増えて、部屋がいっぱい。"),
    (7.3, 3.2, "今は使わないモノは、預けましょう。"),
    (10.9, 3.5, "二十四時間出し入れ自由。池ノ上駅から徒歩三十秒。"),
    (14.7, 3.4, "ディーエストランクルーム代沢。二十四時間、ウェブ内覧予約。"),
], total=18.2, bgm="bgm.wav", out="audio.wav")
