import queue
import threading
import time

#Producer：データを作る側
def producer(data_queue):
    fruits = ["りんご","みかん","バナナ","ぶどう","いちご"]

    for fruit in fruits:
        print("データ登録：",fruit)
        data_queue.put(fruit)

        time.sleep(0.5)

    #終了の合図
    data_queue.put(None)

#Consumer：データを処理する側
def consumer(data_queue):
    while True:
        item = data_queue.get()

        if item is None:
            break

        print("データを処理：",item)
        time.sleep(2)

if __name__ == "__main__":
    #Queueを作成する
    data_queue = queue.Queue()
    #スレッド作成
    producer_thread = threading.Thread(
        target=producer,
        args=(data_queue,)
    )

    consumer_thread = threading.Thread(
        target=consumer,
        args=(data_queue,)
    )

    #スレッド開始
    producer_thread.start()
    consumer_thread.start()

    #スレッド終了を待つ
    producer_thread.join()
    consumer_thread.join()

    print("すべての処理が終了しました")

