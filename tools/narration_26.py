import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 2.9, "年末年始、家に人が集まる、その前に。"),
    (3.7, 2.9, "リビング、モノでいっぱいじゃないですか？"),
    (7.1, 3.3, "使わないモノはいったん預けて、広々リビングでお迎え。"),
    (10.9, 3.8, "駅から徒歩三十秒。二十四時間、出し入れ自由の屋内型。"),
    (15.1, 3.3, "ディーエストランクルーム代沢。二十四時間、ウェブ内覧予約。"),
], total=18.6, bgm="bgm.wav", out="audio.wav")
