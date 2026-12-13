import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 3.1, "弾かなくなった楽器、部屋で場所をとっていませんか？"),
    (3.8, 3.2, "ギターやアンプ。使わない間は、預けるという選択。"),
    (7.5, 3.1, "預け先は、冷暖房と除湿機完備の屋内型。"),
    (11.1, 3.5, "池ノ上駅から徒歩三十秒。二十四時間、出し入れ自由。"),
    (15.1, 3.3, "ディーエストランクルーム代沢。二十四時間、ウェブ内覧予約。"),
], total=18.6, bgm="bgm.wav", out="audio.wav")
