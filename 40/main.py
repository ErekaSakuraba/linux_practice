import cv2
import queue
import threading
import sqlite3

#データベースに接続する
conn = sqlite3.connect("camera.db")

#SQLを実行するカーソルを作成
cursor = conn.cursor()

#テーブル作成
cursor.execute("""
    CREATE TABLE IF NOT EXISTS camera_data(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        blue INTEGER,
        green INTEGER,
        red INTEGER
    )
""")

#変更を確定
conn.commit()

#カメラフレーム受け渡し用Queue
frame_queue = queue.Queue()

#DB保存データ受け渡し用Queue
data_queue = queue.Queue()

#カメラ停止用Event
stop_event = threading.Event()

def producer(frame_queue):
    #カメラを起動
    cap = cv2.VideoCapture(0)

    #カメラを起動できたか確認する
    if not cap.isOpened():
        print("カメラを起動できませんでした")
        frame_queue.put(None)
        return

    print("カメラを起動しました")

    while not stop_event.is_set():
        #カメラ映像を取得する
        ret, frame = cap.read()

        if not ret:
            break

        #映像をQueueに登録する
        frame_queue.put(frame)

    #カメラを解放する
    cap.release()
    print("カメラを終了しました")

    #consumerに終了を知らせる
    frame_queue.put(None)

def consumer(frame_queue):
    while True:
        #Queueから映像を取り出す
        queue_frame = frame_queue.get()

        # 終了合図を受け取ったら終了
        if queue_frame is None:
            break

        #画素の色情報を取得
        blue, green, red = queue_frame[300, 300]
        color_data = (int(blue), int(green), int(red))
        data_queue.put(color_data)

        #取り出した映像を表示する
        cv2.imshow("Camera", queue_frame)

        #qキーで終了
        if cv2.waitKey(1) & 0xFF == ord("q"):
            stop_event.set()
            break

    cv2.destroyAllWindows()

def db_writer(data_queue):
    conn = sqlite3.connect("camera.db")
    cursor = conn.cursor()

    while True:
        color_data = data_queue.get()

        if color_data is None:
            break

        cursor.execute(
            "INSERT INTO camera_data(blue,green,red) VALUES (?,?,?)",
            color_data
        )
    conn.commit()
    conn.close()

#producer用のスレッドを作成
producer_thread = threading.Thread(
    target=producer,
    args=(frame_queue,)
)

db_thread = threading.Thread(
    target=db_writer,
    args=(data_queue,)
)
db_thread.start()

#producerスレッドを開始
producer_thread.start()

#consumerをメインスレッドで実行
consumer(frame_queue)

#producerスレッドの終了を待つ
producer_thread.join()

data_queue.put(None)
db_thread.join()

#保存されているデータ件数を取得
cursor.execute("SELECT COUNT(*) FROM camera_data")
count = cursor.fetchone()[0]
print("保存件数：", count)

# 保存したデータを取得する
cursor.execute("SELECT * FROM camera_data")

# 取得したデータをすべて読み込む
rows = cursor.fetchall()

# データを表示する
for row in rows:
    print(row)

print("すべての処理が終了しました")

# データベースを閉じる
conn.close()

#