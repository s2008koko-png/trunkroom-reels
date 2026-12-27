import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 2.8, "その箱の中身、覚えていますか？"),
    (3.5, 3.5, "収納の小ワザ。箱のサイズをそろえると、きれいに積めます。"),
    (7.4, 3.6, "中身をラベルに書いて、よく使う箱は手前に。"),
    (11.4, 3.5, "入りきらない箱は預けましょう。二十四時間、出し入れ自由。"),
    (15.2, 3.1, "ディーエストランクルーム代沢。二十四時間、ウェブ内覧予約。"),
], total=18.6, bgm="bgm.wav", out="audio.wav")
