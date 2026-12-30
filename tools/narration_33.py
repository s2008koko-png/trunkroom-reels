import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 2.9, "ひな人形、飾らない間はどこに置いていますか？"),
    (3.7, 3.1, "出番は年に一度。大きな箱が押し入れを占領。"),
    (7.3, 3.1, "ひな人形も五月人形も、次の季節まで預けましょう。"),
    (10.9, 3.5, "冷暖房と除湿機完備の屋内型。防犯カメラとセコムで安心。"),
    (14.9, 3.3, "ディーエストランクルーム代沢。二十四時間、ウェブ内覧予約。"),
], total=18.4, bgm="bgm.wav", out="audio.wav")
