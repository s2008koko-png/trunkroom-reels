import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 3.1, "スーツケース、置き場所に困っていませんか？"),
    (3.9, 3.3, "使わないあいだは、トランクルームに預けましょう。"),
    (7.7, 3.3, "冷暖房と除湿機完備の、屋内型で保管。"),
    (11.5, 3.7, "池ノ上駅から徒歩三十秒。二十四時間、出し入れ自由。"),
    (15.7, 3.5, "ディーエストランクルーム代沢。ウェブで内覧予約できます。"),
], total=19.4, bgm="bgm.wav", out="audio.wav")
