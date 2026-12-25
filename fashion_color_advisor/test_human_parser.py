from fashn_human_parser import FashnHumanParser, IDS_TO_LABELS
import numpy as np

# AIモデルを読み込む
parser = FashnHumanParser()

# 画像を指定
image_path = "dataset/clothes/white/white_3.jpg"

# AIで画像を解析
segmentation = parser.predict(image_path)

print("解析完了！")
print("画像サイズ：", segmentation.shape)
print("検出された領域：")

for class_id in np.unique(segmentation):
    print(class_id, IDS_TO_LABELS[class_id])

# トップスの部分だけを抽出
top_mask = segmentation == 3

# 元画像を読み込む
import cv2
image = cv2.imread(image_path)

# トップス以外を黒くする
top_image = np.zeros_like(image)
top_image[top_mask] = image[top_mask]

# トップス部分だけの平均色を計算
average_color = np.mean(image[top_mask], axis=0)
print("トップスの平均BGR：", average_color)

# 平均BGRを整数に変換
average_bgr = np.uint8([[average_color]])

# BGRからHSVに変換
average_hsv = cv2.cvtColor(average_bgr, cv2.COLOR_BGR2HSV)
print("トップスの平均HSV：", average_hsv[0][0])

# ボトムスの部分だけを抽出
bottoms_mask = segmentation == 6

# ボトムスの平均色を計算
bottoms_average_color = np.mean(image[bottoms_mask], axis=0)
print("ボトムスの平均BGR：", bottoms_average_color)

# ボトムスだけの画像を作成
bottoms_image = np.zeros_like(image)
bottoms_image[bottoms_mask] = image[bottoms_mask]

# 画像を表示
cv2.imshow("Bottoms only", bottoms_image)

# 結果を表示
cv2.imshow("Top only", top_image)
cv2.waitKey(0)
cv2.destroyAllWindows()