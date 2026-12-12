import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 2.9, "トランクルームは、近さが大事。"),
    (3.7, 3.1, "池ノ上駅から、徒歩三十秒。"),
    (7.3, 3.3, "通勤の行き帰りにも、お出かけの前にも、サッと寄れます。"),
    (11.1, 3.6, "二十四時間、出し入れ自由。冷暖房と除湿機完備の屋内型。"),
    (15.1, 3.3, "ディーエストランクルーム代沢。二十四時間、ウェブ内覧予約。"),
], total=18.6, bgm="bgm.wav", out="audio.wav")
