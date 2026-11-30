import cv2
import time
import os


# ==============================
# 出力先フォルダの設定
# ==============================
output_dir = "output"

#出力先フォルダが存在しない場合は作成
os.makedirs(output_dir,exist_ok=True)

#保存する画像の連番
save_count = 1

# ==============================
# カメラの起動
# ==============================
cap = cv2.VideoCapture(0)

# カメラが起動できているか確認する
if not cap.isOpened():
    print("カメラを起動できませんでした。")
    exit()

# ==============================
# 時間計測の初期設定
# ==============================

# 最後に情報を表示した時刻
last_print_time = time.time()

# ==============================
# カメラ映像の取得・表示
# ==============================

while True:
    # カメラから映像を1フレーム取得
    ret, frame = cap.read()

    # 映像を取得できなかった場合は終了
    if not ret:
        print("映像を取得できませんでした。")
        break

    # 現在の時刻を取得する
    current_time = time.time()

    # 10秒経過したら映像サイズを表示する
    if current_time - last_print_time >= 10:
        height, width = frame.shape[:2]
        print(f"幅: {width}, 高さ: {height}")

        # 表示した時刻を更新する
        last_print_time = current_time
        
    # 取得した映像を画面に表示する
    cv2.imshow("Camera", frame)

# ==============================
# キー入力の確認
# ==============================

    key = cv2.waitKey(1) & 0xFF

    # sキーが押されたら画像を保存
    if key == ord('s'):
        # 保存するファイル名を作成
        filename = f"output_video_{save_count}.jpg"

        # 画像を保存
        cv2.imwrite(
                os.path.join(output_dir,filename),
                frame
            )

        # 保存結果を表示
        print(f"画像を保存しました：{filename}")
        
        # 保存番号を1増やす
        save_count += 1

    # qキーが押されたら終了
    elif key == ord('q'):
        break

# ==============================
# 終了処理
# ==============================

# カメラを解放する
cap.release()

# ウィンドウを閉じる
cv2.destroyAllWindows()