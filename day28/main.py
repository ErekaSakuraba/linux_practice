import time
import threading

# スレッド間で共有するデータ
pixel_value =  [0, 0, 0]

# ==============================
# 終了合図を管理するEventを作成
# ==============================
stop_event = threading.Event()

# ==============================
# wokerスレッド：画素取得役
# ==============================
def sample_pixel():
    global pixel_value

    # 終了の合図が届くまで繰り返す
    while not stop_event.is_set():
        pixel_value[0] += 10
        pixel_value[1] += 20
        pixel_value[2] += 30
        print("worker:画素値を取得", pixel_value)

        # 1秒間、終了合図を待つ
        stop_event.wait(1)

# ==============================
# スレッドの作成・実行
# ==============================

# worker関数を実行するスレッドを作成
thread = threading.Thread(target=sample_pixel)

#スレッドを開始する
thread.start() 

# ==============================
# メインスレッド側の処理
# ==============================

for i in range(5):
    print("main:映像表示中/現在の画素値", pixel_value)
    time.sleep(1)

# ==============================
# 終了合図を送る
# ==============================

# EventをONにする
stop_event.set()

#workerの終了を待つ
thread.join()

print("すべての処理が終了しました")