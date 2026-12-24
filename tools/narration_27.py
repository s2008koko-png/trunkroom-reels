import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 2.9, "釣り道具、どこに置いていますか？"),
    (3.7, 3.1, "長い釣りざおに、クーラーボックス。玄関がいっぱい。"),
    (7.3, 3.3, "釣りに行かない間は、預けて、玄関すっきり。"),
    (11.1, 3.5, "二十四時間、出し入れ自由。早朝でもサッと取り出せます。"),
    (14.95, 3.2, "ディーエストランクルーム代沢。二十四時間、ウェブ内覧予約。"),
], total=18.4, bgm="bgm.wav", out="audio.wav")
