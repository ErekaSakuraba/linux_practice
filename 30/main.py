import csv

import cv2
import numpy as np
import os

# 画像を読み込む
image = cv2.imread("sample02.jpg")

# 保存先フォルダを作成
os.makedirs("output", exist_ok=True)

# BGRからHSVに変換する
hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

# オレンジ色の範囲を指定
lower_orange = np.array([5, 80, 40])
upper_orange = np.array([20, 255, 255])

# オレンジ色を抽出
mask = cv2.inRange(hsv, lower_orange, upper_orange)

# マスク画像を使って元画像から色を抽出
result = cv2.bitwise_and(image, image, mask=mask)

# 画像の情報を表示する
print("BGR:", image[100, 100])
print("HSV:", hsv[100, 100])

# HSV画像を保存
cv2.imwrite(os.path.join("output", "output_hsv.jpg"), hsv)
# オレンジ色のマスク画像を保存
cv2.imwrite(os.path.join("output", "output_orange_mask.jpg"), mask)
# オレンジ色を抽出した画像を保存
cv2.imwrite(os.path.join("output", "output_orange_result.jpg"), result)

cv2.imshow("HSV Image", hsv)
cv2.imshow("Orange Mask", mask)
cv2.imshow("Orange Result", result)

cv2.waitKey(0)
cv2.destroyAllWindows()
