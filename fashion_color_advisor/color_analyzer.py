import cv2
import numpy as np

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

def analyze_color(image):

    # BGR・HSV値を取得
    average_color = cv2.mean(image)
    average_color = tuple(round(value) for value in average_color[:3])

    bgr_array = np.uint8([[average_color]])
    hsv_color = cv2.cvtColor(bgr_array, cv2.COLOR_BGR2HSV)
    hsv_color = hsv_color[0][0]

    # HSV値から色判定
    h, s, v = hsv_color

    if v < 50:
        color_name = "黒"
    elif 10 <= h <= 25 and 20 <= s <= 60 and v >= 200:
        color_name = "アイボリー"
    elif s < 40 and v > 200:
        color_name = "白"
    elif s < 40:
        color_name = "グレー"
    elif h <= 10 or h >= 170:
        color_name = "赤"
    elif 35 <= h <= 60:
        color_name = "黄緑"
    elif 61 <= h <= 85:
        color_name = "緑"
    elif 86 <= h <= 102:
        color_name = "水色"
    elif 120 <= h <= 125 and s <= 60 and v >= 220:
        color_name = "ラベンダー"
    elif 120 <= h <= 125 and s <= 100 and v >= 180:
        color_name = "藤色"
    elif 103 <= h <= 125:
        color_name = "青"
    elif 126 <= h <= 169:
        color_name = "紫"
    elif 11 <= h <= 35 and s <= 100 and v >= 150:
        color_name = "ベージュ"
    elif 11 <= h <= 19:
        color_name = "オレンジ"
    elif 20 <= h <= 35:
        color_name = "黄色"
    else:
        color_name = "その他の色"

    return color_name, average_color, hsv_color