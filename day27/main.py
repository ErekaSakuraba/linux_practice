import cv2
import time
import os
import matplotlib.pyplot as plt


# ==============================
# 出力先フォルダの設定
# ==============================
#画像やグラフの保存先フォルダ
output_dir = "output"

#出力先フォルダが存在しない場合は作成
os.makedirs(output_dir,exist_ok=True)

#保存する画像の連番
save_count = 1

# ==============================
# カメラの起動
# ==============================
# カメラを起動する(0は通常、PC内臓・接続カメラの番号)
cap = cv2.VideoCapture(0)

# カメラが起動できているか確認する
if not cap.isOpened():
    print("カメラを起動できませんでした。")
    exit()

# ==============================
# 時間計測の初期設定
# ==============================

last_print_time = time.time()   # 幅・高さの定期表示用
last_sample_time = time.time()  # ピクセル値の記録用

# 取得したピクセル情報を保存するリスト
sampled_pixels = []

# BGR各チャンネルの値を保存するリスト
blue_values = []
green_values = []
red_values = []

# 色を取得する座標を指定
x = 300
y = 300

# ==============================
# カメラ映像の取得・表示
# ==============================

while True:
    # カメラから映像を1フレーム取得（ret：取得成功、frame：取得した画像データ）
    ret, frame = cap.read()

    # 映像を取得できなかった場合は終了
    if not ret:
        print("映像を取得できませんでした。")
        break

    # 指定した座標のピクセルの色を取得
    # NumPy配列では、y/xの順に指定する
    # OpenCVでは色の並びはBGR
    pixel = frame[y, x]

    # 現在の時刻を取得する
    current_time = time.time()

    # 前回の記録から1秒以上経過した場合にピクセル値を記録する
    if current_time - last_sample_time >= 1:

        # 取得したピクセルの色の情報を保存する
        sampled_pixels.append(pixel)

        # BGRそれぞれの値を個別のリストに保存する
        blue_values.append(pixel[0])
        green_values.append(pixel[1])
        red_values.append(pixel[2])

        # 現在までに取得したピクセル情報を表示する
        print(sampled_pixels)

        # 記録したピクセル数を表示する
        print(len(sampled_pixels))

        # BGR各チャンネルの値を表示する
        print(blue_values)
        print(green_values)
        print(red_values)

        # 次の記録感覚を計測するため、記録時刻を更新する
        last_sample_time = current_time

    # カメラ映像に座標とBGR値を文字で表示する
    cv2.putText(
    frame,
    # 表示する文字列
    f"x:{x},y:{y},B:{pixel[0]},G:{pixel[1]},R:{pixel[2]}",
    # 文字列の表示位置
    (10,30),
    #フォントの種類
    cv2.FONT_HERSHEY_SIMPLEX,
    #文字サイズ
    1,
    #文字色
    (255,255,255),
    #文字の太さ
    2
    )

    # 指定したピクセルの位置に円を描画する
    # 中心座標、半径、色、線の太さを指定する
    cv2.circle(frame, (x, y), 10, (0, 0, 255), 3)

    # 取得した映像を画面に表示する
    cv2.imshow("Camera", frame)
    

# ==============================
# キー入力の確認
# ==============================

    # キー入力を1ミリ秒待ち、入力されたキーを取得する
    # & 0xFF によりキーコードを扱いやすい形にする
    key = cv2.waitKey(1) & 0xFF

    # sキーが押されたら画像を保存
    if key == ord('s'):
        # 保存するファイル名を連番で作成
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

# ==============================
# グラフの作成
# ==============================

# 記録したピクセル数をもとに、横軸の値を作成する
# 1秒ごとに記録しているため、経過秒数の目安として使用
time_values = list(range(len(blue_values)))

# BGR各チャンネルの値を折れ線グラフとして描画する
plt.plot(time_values, blue_values,label="Blue",color="blue")
plt.plot(time_values, green_values,label="Green",color="green")
plt.plot(time_values, red_values,label="Red",color="red")

# 凡例を表示する
plt.legend()

# グラフタイトルを設定
plt.title("Pixel Color Change")

# 横軸・縦軸のラベルを設定
plt.xlabel("Time (seconds)")
plt.ylabel("Pixel Value (0-255)")

# グラフに格子線を表示する
plt.grid()

# 縦軸の表示範囲を0~255に設定
# 1チャンネルあたりの色の値は0~255で表される
plt.ylim(0, 255)

# 作成したグラフを画像として保存
plt.savefig("output/pixel_color_graph.png")

# グラフを画面に表示する
plt.show()