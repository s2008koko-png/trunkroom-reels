import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 3.1, "クリスマスツリー、出番は年に数週間だけ。"),
    (3.9, 3.1, "しまう場所に、困っていませんか？"),
    (7.5, 3.3, "季節の飾りは預けて、お部屋すっきり。"),
    (11.3, 4.0, "駅から徒歩三十秒。二十四時間出し入れ自由。空調も完備。"),
    (15.7, 3.3, "ディーエストランクルーム代沢。ウェブで内覧予約できます。"),
], total=19.2, bgm="bgm.wav", out="audio.wav")
