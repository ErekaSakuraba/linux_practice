import cv2
import numpy as np
import os
import matplotlib.pyplot as plt

# 画像を読み込む
image1 = cv2.imread("sample01.jpg")
image2 = cv2.imread("sample02.jpg")

# 保存先フォルダを作成
os.makedirs("output", exist_ok=True)

# BGRからHSVに変換する
hsv1 = cv2.cvtColor(image1, cv2.COLOR_BGR2HSV)
hsv2 = cv2.cvtColor(image2, cv2.COLOR_BGR2HSV)

# オレンジ色の範囲を指定
lower_orange = np.array([5, 80, 40])
upper_orange = np.array([20, 255, 255])

# オレンジ色を抽出
mask1 = cv2.inRange(hsv1, lower_orange, upper_orange)
mask2 = cv2.inRange(hsv2, lower_orange, upper_orange)

# 検出された画素数を数える
orange_pixels1 = cv2.countNonZero(mask1)
orange_pixels2 = cv2.countNonZero(mask2)

# 検出された画素数を表示
print("sample01のオレンジ色の画素数:", orange_pixels1)
print("sample02のオレンジ色の画素数:", orange_pixels2)

# 画像全体の画素数を取得する
total_pixels1 = mask1.size
total_pixels2 = mask2.size
# オレンジ色の割合を計算する
orange_ratio1 = orange_pixels1 / total_pixels1 * 100
orange_ratio2 = orange_pixels2 / total_pixels2 * 100

# オレンジ色の割合を比較する
if orange_ratio1 > orange_ratio2:
    print("sample01の方がオレンジ色が多いです")
elif orange_ratio1 < orange_ratio2:
    print("sample02の方がオレンジ色が多いです")
else:
    print("オレンジ色の割合は同じです")

#結果を表示
print("sample01のオレンジ色の割合:", round(orange_ratio1, 2),"%")
print("sample02のオレンジ色の割合:", round(orange_ratio2, 2),"%")

# マスク画像を使って元画像から色を抽出
result1 = cv2.bitwise_and(image1, image1, mask=mask1)
result2 = cv2.bitwise_and(image2, image2, mask=mask2)


# 画像の情報を表示する
print("BGR:", image1[100, 100])
print("HSV:", hsv1[100, 100])

print("BGR:", image2[100, 100])
print("HSV:", hsv2[100, 100])

# 画像を保存
cv2.imwrite(os.path.join("output", "output_hsv_01.jpg"), hsv1)
cv2.imwrite(os.path.join("output", "output_orange_mask_01.jpg"), mask1)
cv2.imwrite(os.path.join("output", "output_orange_result_01.jpg"), result1)

cv2.imwrite(os.path.join("output", "output_hsv_02.jpg"), hsv2)
cv2.imwrite(os.path.join("output", "output_orange_mask_02.jpg"), mask2)
cv2.imwrite(os.path.join("output", "output_orange_result_02.jpg"), result2)

cv2.imshow("HSV Image 01", hsv1)
cv2.imshow("Orange Mask 01", mask1)
cv2.imshow("Orange Result 01", result1)

cv2.imshow("HSV Image 02", hsv2)
cv2.imshow("Orange Mask 02", mask2)
cv2.imshow("Orange Result 02", result2)

cv2.waitKey(0)
cv2.destroyAllWindows()

# グラフに表示するデータ
image_names = ["sample01", "sample02"]
orange_ratios = [orange_ratio1, orange_ratio2]

# 棒グラフを作成
plt.bar(image_names, orange_ratios)
# グラフのタイトル
plt.title("Orange Detection Rate")
# 横軸と縦軸のラベル
plt.xlabel("image")
plt.ylabel("Orange Ratio (%)")

# グラフを保存
plt.savefig(os.path.join("output", "output_orange_graph.jpg"))

# グラフを表示
plt.show()
