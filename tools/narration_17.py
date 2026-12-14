import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 3.1, "同棲や結婚でふたり暮らし。荷物も、ふたり分に？"),
    (3.9, 3.1, "服や趣味の道具で、気づけば部屋がいっぱい。"),
    (7.5, 3.1, "どちらも捨てずに、預けるという選択。"),
    (11.1, 3.5, "池ノ上駅から徒歩三十秒。二十四時間、出し入れ自由。"),
    (15.1, 3.3, "ディーエストランクルーム代沢。二十四時間、ウェブ内覧予約。"),
], total=18.6, bgm="bgm.wav", out="audio.wav")
