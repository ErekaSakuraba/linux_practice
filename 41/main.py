import repository
import cv2
import queue
import threading


#カメラフレーム受け渡し用Queue
frame_queue = queue.Queue()

#DB保存データ受け渡し用Queue
data_queue = queue.Queue()

#カメラ停止用Event
stop_event = threading.Event()

def producer(frame_queue):
    # カメラを起動
    cap = cv2.VideoCapture(0)

    # カメラを起動できたか確認する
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
        
        #Noneなら終了
        if queue_frame is None:
            break

        #BGR値を取得
        blue, green, red = queue_frame[300, 300]
        color_data = (int(blue), int(green), int(red))

        #data_queueに登録
        data_queue.put(color_data)

        #カメラ映像を表示
        cv2.imshow("camera", queue_frame)

        #qキーで終了
        if cv2.waitKey(1) & 0xFF == ord("q"):
            stop_event.set()
            break

    cv2.destroyAllWindows()

def db_writer(data_queue):

    while True:
        color_data = data_queue.get()

        if color_data is None:
            break
        repository.save_color(color_data)


if __name__ == "__main__":
    repository.create_table()
    #DB Writer用スレッドを作成
    db_thread = threading.Thread(
        target=db_writer,
        args=(data_queue,)
    )

    #Producer用スレッドを作成
    producer_thread = threading.Thread(
        target=producer,
        args=(frame_queue,)
    )

    db_thread.start()
    producer_thread.start()

    consumer(frame_queue)

    #スレッドの終了を待つ
    producer_thread.join()
    data_queue.put(None)
    db_thread.join()

    #保存件数を取得
    count = repository.get_count()

    print("保存件数：", count)

    #保存されたデータを取得
    rows = repository.get_all_data()

    for row in rows:
        print(row)
