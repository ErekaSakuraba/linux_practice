#DAY23：Queueの実践
import multiprocessing
from multiprocessing import process

# Queueにデータを追加する関数
def producer(data_queue):
    #追加するデータ
    fruits = ["りんご","みかん","ぶどう","いちご","バナナ"]

    #Queueにデータ追加
    for fruit in fruits:
        data_queue.put(fruit)

    #データをすべて登録したことを知らせる
    data_queue.put(None)
    print("全データを登録しました")

if __name__ == "__main__":
    
    #Queueを作成する
    data_queue = multiprocessing.Queue()
    #プロセスを作成
    process = multiprocessing.Process(
        target=producer,
        args=(data_queue,)
    )

    #プロセス開始
    process.start()

    #プロセス終了を待つ
    process.join()

    #Queueからデータを取り出す
    while True:
        item = data_queue.get()

        #Noneなら処理終了
        if item is None:
            break
        print("取り出したデータ：",item)