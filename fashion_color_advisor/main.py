import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from color_analyzer import analyze_color
from camera_test import capture_image

recommendations = {
    "黒": ["白", "ベージュ", "赤"],
    "白": ["黒", "ネイビー", "水色"],
    "グレー": ["白", "黒", "ピンク"],
    "赤": ["白", "ネイビー", "黒"],
    "オレンジ": ["白", "ネイビー", "ブラウン"],
    "黄色": ["ネイビー", "グレー", "白"],
    "緑": ["ベージュ", "白", "ネイビー"],
    "水色": ["白", "グレー", "ネイビー"],
    "青": ["白", "ベージュ", "グレー"],
    "黄緑":["白", "ベージュ", "ネイビー"],
    "紫": ["白", "グレー", "ベージュ"],
    "藤色": ["白", "ベージュ", "グレー"],
    "ラベンダー": ["白", "グレー", "ネイビー"],
}

color_samples = {
    "白": (255, 255, 255),
    "黒": (0, 0, 0),
    "ネイビー": (128, 0, 0),
    "ベージュ": (190, 220, 245),
    "赤": (0, 0, 255),
    "グレー": (128, 128, 128),
    "水色": (255, 200, 100),
    "ピンク": (180, 105, 255),
    "ブラウン": (19, 69, 139),
    "黄緑": (5, 200, 150),
    "紫": (128, 0, 128)
}

#画像を読み込む
image = capture_image()

#画像が読み込めたか確認
if image is None:
    print("画像を読み込めませんでした")
else:
    print("画像を読み込みました")
    print("画像サイズ：", image.shape)

    # 服の範囲をマウスで選択
    roi = cv2.selectROI(
        "服の範囲を選択",
        image,
        showCrosshair=True
    )

    # 選択範囲を取得
    x, y, w, h = roi

    # 選択範囲を切り抜く
    clothing = image[y:y+h, x:x+w]

    # 切り抜いた服の画像を分析
    color_name, average_color, hsv_color = analyze_color(clothing)

    print("判定した服の色：", color_name)
    print("Tシャツの代表BGR値：", average_color)
    print("Tシャツの代表HSV値：", hsv_color)

    # 代表色の画像を作成
    color_image = np.zeros((200, 200, 3), dtype=np.uint8)

    # 代表BGR値の設定
    color_image[:] = average_color

    recommended_colors = recommendations.get(color_name, [])

    if recommended_colors:
        for color in recommended_colors:
            print("・", color)
    else:
        print("おすすめできる組み合わせカラーがありません")

    color_images = []

    font = ImageFont.truetype("C:/Windows/Fonts/meiryo.ttc", 16)
    for color in recommended_colors:
        bgr = color_samples[color]

        sample_image = np.zeros((100, 100, 3), dtype=np.uint8)
        sample_image[:] = bgr

        b, g, r = bgr

        pil_image = Image.fromarray(cv2.cvtColor(sample_image, cv2.COLOR_BGR2RGB))

        draw = ImageDraw.Draw(pil_image)

        if b > 120 and g > 120 and r > 120:
            text_color = (0,0,0) # 黒文字
        else:
            text_color = (255,255,255) # 白文字
        
        draw.text((10, 70), color, font=font, fill=text_color)

        sample_image = cv2.cvtColor(np.array(pil_image), cv2.COLOR_RGB2BGR)

        color_images.append(sample_image)

    if color_images:
        recommended_image = np.hstack(color_images)
        cv2.imshow("Recommended Colors", recommended_image)

    #画像を表示
    cv2.imshow("Representative Color", color_image)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

