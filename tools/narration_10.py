import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 3.1, "本や漫画、本棚からあふれていませんか？"),
    (3.9, 3.1, "捨てられない本は、預けるという選択。"),
    (7.4, 3.6, "本は湿気が苦手。冷暖房と除湿機完備の屋内型です。"),
    (11.3, 3.5, "駅から徒歩三十秒。二十四時間、出し入れ自由。"),
    (15.3, 3.3, "ディーエストランクルーム代沢。ウェブで内覧予約できます。"),
], total=18.8, bgm="bgm.wav", out="audio.wav")
