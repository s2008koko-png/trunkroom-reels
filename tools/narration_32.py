import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration import build
build(lines=[
    (0.3, 2.9, "留学中、部屋の荷物はどうしますか？"),
    (3.7, 3.2, "実家に送る？処分する？どちらも悩みますよね。"),
    (7.3, 3.4, "帰国する日まで、まとめて預けるという方法も。"),
    (11.1, 3.6, "冷暖房と除湿機完備の屋内型。防犯カメラとセコムで安心。"),
    (15.1, 3.3, "ディーエストランクルーム代沢。二十四時間、ウェブ内覧予約。"),
], total=18.6, bgm="bgm.wav", out="audio.wav")
