import cv2

image = cv2.imread("./images/gray_3.jpg")

if image is None:
    print("画像を読み込めませんでした")
    exit()

roi = cv2.selectROI("画像の範囲選択", image, showCrosshair=True)

roi = cv2.selectROI(
    "画像の範囲選択",
    image,
    showCrosshair=True
)

x, y, w, h = roi

# 選択した範囲を切り抜く
clothing = image[y:y+h, x:x+w]

# 切り抜いた画像を表示
cv2.imshow("選択した服の範囲", clothing)
cv2.waitKey(0)
cv2.destroyAllWindows()

print("選択範囲：", roi)
print("プログラム終了")