from tkinter import Y

import cv2
import os
import numpy as np

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report


# 学習用画像のフォルダ
DATASET_DIR = "dataset/clothes"

# 学習データ
features = []
labels = []
features_hsv = []

# 色別フォルダの一覧を取得
color_folders = os.listdir(DATASET_DIR)
print(color_folders)

for color_name in color_folders:
    color_dir = os.path.join(DATASET_DIR, color_name)

    image_files = os.listdir(color_dir)

    for filename in image_files:
        image_path = os.path.join(color_dir, filename)

        image = cv2.imread(image_path)

        if image is None:
            print(f"画像を読み込めませんでした：{image_path}")
            continue

        # 画像の平均BGRを取得
        average_bgr = cv2.mean(image)[:3]

        # BGRをHSVに変換
        bgr_array = np.uint8([[average_bgr]])
        hsv = cv2.cvtColor(
            bgr_array, cv2.COLOR_BGR2HSV
        )[0][0]

        # BGRをLabに変換
        lab = cv2.cvtColor(
            bgr_array, cv2.COLOR_BGR2LAB
        )[0][0]

        # HSV + Lab
        feature_hsv_lab = np.concatenate((hsv, lab))

        # HSVのみ
        feature_hsv = hsv

        features.append(feature_hsv_lab)
        labels.append(color_name)
        features_hsv.append(feature_hsv)

print("特徴量の件数：", len(features))
print("ラベルの件数：" , len(labels))

# データを分割するためのインデックスを作成
indices = np.arange(len(labels))

train_indices, test_indices = train_test_split(
    indices,
    test_size=0.2,
    random_state=42,
    stratify=labels
)

# HSV+Lab
X_train = np.array(features)[train_indices]
X_test = np.array(features)[test_indices]

# HSVのみ
X_train_hsv = np.array(features_hsv)[train_indices]
X_test_hsv = np.array(features_hsv)[test_indices]

# 正解ラベル
y_train = np.array(labels)[train_indices]
y_test = np.array(labels)[test_indices]

print("学習用データ", len(X_train))
print("検証用データ", len(X_test))

# ランダムフォレストモデルを作成
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)
# 学習用データでモデルを学習
model.fit(X_train, y_train)

# HSVのみのモデル
model_hsv = RandomForestClassifier(n_estimators=100, random_state=42)
model_hsv.fit(X_train_hsv, y_train)

print("モデルの学習が完了しました！")

# HSV+Labで予測
y_pred = model.predict(X_test)
# HSVのみで予測
y_pred_hsv = model_hsv.predict(X_test_hsv)

# HSV+Labの評価
accuracy_hsv_lab = accuracy_score(y_test, y_pred)
# HSVのみの評価
accuracy_hsv = accuracy_score(y_test, y_pred_hsv)

print("\n===== 比較結果 =====")
print(f"HSVのみの正解率：{accuracy_hsv:.2%}")
print(f"HSV + Labの正解率：{accuracy_hsv_lab:.2%}")

print("\n===== HSVのみの分類レポート =====")
print(classification_report(y_test, y_pred_hsv, zero_division=0))

print("\n===== HSV + Labの分類レポート =====")
print(classification_report(y_test, y_pred, zero_division=0))

# 予測結果を1枚ずつ確認
for actual, predicted, feature in zip(y_test, y_pred, X_test):
    if actual in ["white", "gray", "ivory"]:
        print(
            f"正解：{actual} → 予測：{predicted}"
            f"特徴量：{feature}"
        )