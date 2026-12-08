import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 2.8, "部屋を広く見せる、三つのコツ。"),
    (3.2, 2.8, "ひとつめ。床にモノを置かない。"),
    (6.5, 3.2, "ふたつめ。使う頻度で分ける。"),
    (10.0, 5.3, "みっつめ。たまに使うモノは預ける。駅から徒歩三十秒、二十四時間出し入れ自由。"),
    (15.6, 3.4, "ディーエストランクルーム代沢。二十四時間、ウェブ内覧予約。"),
], total=19.2, bgm="bgm.wav", out="audio.wav")
