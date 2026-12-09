import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 2.8, "荷物を取り出せる時間、気にしていませんか？"),
    (3.5, 3.0, "二十四時間、三百六十五日、出し入れ自由。"),
    (6.9, 3.4, "早朝でも、深夜でも、休日でも。"),
    (10.6, 4.2, "池ノ上駅から徒歩三十秒。アイシーカードキーと防犯カメラで安心。"),
    (15.1, 3.3, "ディーエストランクルーム代沢。二十四時間、ウェブ内覧予約。"),
], total=18.6, bgm="bgm.wav", out="audio.wav")
