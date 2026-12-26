import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 2.8, "自転車用品、どこに置いていますか？"),
    (3.6, 3.2, "ヘルメット、空気入れ、工具。玄関がいっぱい。"),
    (7.3, 3.0, "使わない間は、まとめて預けましょう。"),
    (10.8, 3.6, "二十四時間、出し入れ自由。週末の朝もサッと取り出せます。"),
    (14.9, 3.3, "ディーエストランクルーム代沢。二十四時間、ウェブ内覧予約。"),
], total=18.4, bgm="bgm.wav", out="audio.wav")
