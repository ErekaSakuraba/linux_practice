# Queueを使ったデータの受け渡し

## 目次

- Queueとは
- Queueの基本
- Queueを使ったデータの受け渡し
- Producer/Consumer
- まとめ

## 1. Queueとは

Queue（キュー）とは、データを一時的に保存し、登録された順番に取り出すための仕組み。
Queueは**FIFO(First In, First Out)** という特徴を持つ。

- 最初に登録したデータが最初に取り出される
- データを登録するときは`put()`を使用する
- データを取り出すときは`get()`を使用する

## 2. Queueの基本

### Queueの作成とデータの登録

`queue.Queue()`を使用してQueueを作成する。

```python
import queue

# Queueを作成する
dat_queue = queue.Queue()

# データを登録する
data_queue.put("りんご")
data_queue.put("みかん")
data_queue.put("ぶどう")

# Queue内のデータ数を確認する
print("データ数：",data_queue.qsize())
```

実行結果：

```text
データ数：３
```

### データの取り出し

`get()`を使用すると、Queueから先に登録されたデータを取り出せる。

```python
# データを取り出す
item = data_queue.get()

print("取り出したデータ：",item)
print("残りのデータ数：",data_queue.qsize())
```

実行結果：

```text
取り出したデータ：りんご
残りのデータ数：２
```

### Queueが空の場合

`get()`はQueueが空の場合、データが登録されるまで待機する。
待機せずに取り出したい場合は、`get_nowait()`を使用する。
ただし、Queueが空の場合は`queue.Empty`例外が発生するため、例外処理が必要。
```python
try:
    item = data_queue.get_nowait()
    print("取り出したデータ：", item)

except queue.Empty:
    print("Queueにデータがありません")
```

## 3. Queueを使ったデータの受け渡し

Queueは、別のプロセス間でデータを受け渡すときにも使用できる。

`multiprocessing.Queue()` を使用すると、プロセス間で共有できるQueueを作成できる。

### Producer側でデータを登録する

```python
import multiprocessing

# データを登録する関数
def producer(data_queue):
    fruits = ["りんご", "みかん", "ぶどう"]

    for fruit in fruits:
        data_queue.put(fruit)

    # 終了の合図
    data_queue.put(None)


if __name__ == "__main__":
    data_queue = multiprocessing.Queue()

    # Producerプロセスを作成する
    process = multiprocessing.Process(
        target=producer,
        args=(data_queue,)
    )

    process.start()
    process.join()

    # Queueからデータを取り出す
    while True:
        item = data_queue.get()

        if item is None:
            break

        print("取り出したデータ：", item)
```

実行結果：

```text
取り出したデータ： りんご
取り出したデータ： みかん
取り出したデータ： ぶどう
```

### 学習したポイント

- `multiprocessing.Queue()`：プロセス間でデータを受け渡すQueueを作成する
- `multiprocessing.Process()`：別プロセスで関数を実行する
- `start()`：プロセスを開始する
- `join()`：プロセスの終了を待つ
- `None`：すべてのデータを登録したことを知らせる終了合図として利用できる

## 4. Producer / Consumer

Producer / Consumerとは、データを作る側と受け取って処理する側を分ける仕組み。

- Producer：データを作成してQueueに登録する
- Consumer：Queueからデータを取り出して処理する
- Queue：ProducerとConsumerの間でデータを受け渡す

### 基本的な処理

```python
import queue

# データを登録する側
def producer(data_queue):
    fruits = ["りんご", "みかん", "バナナ"]

    for fruit in fruits:
        print("データ登録：", fruit)
        data_queue.put(fruit)


# データを処理する側
def consumer(data_queue):
    while not data_queue.empty():
        item = data_queue.get()
        print("データを処理：", item)


if __name__ == "__main__":
    data_queue = queue.Queue()

    producer(data_queue)
    consumer(data_queue)
```

この例では、Producerがすべてのデータを登録した後にConsumerが処理を開始する。

### threadingを使った並行処理

`threading.Thread()` を使用すると、ProducerとConsumerを別々のスレッドで動かすことができる。

```python
import queue
import threading
import time


# データを登録する側
def producer(data_queue):
    fruits = ["りんご", "みかん", "バナナ"]

    for fruit in fruits:
        print("データ登録：", fruit)
        data_queue.put(fruit)

        time.sleep(0.5)

    # 終了の合図
    data_queue.put(None)


# データを処理する側
def consumer(data_queue):
    while True:
        item = data_queue.get()

        # 終了の合図を受け取ったらループを終了する
        if item is None:
            break

        print("データを処理：", item)

        time.sleep(2)


if __name__ == "__main__":
    data_queue = queue.Queue()

    # スレッドを作成する
    producer_thread = threading.Thread(
        target=producer,
        args=(data_queue,)
    )

    consumer_thread = threading.Thread(
        target=consumer,
        args=(data_queue,)
    )

    # スレッドを開始する
    producer_thread.start()
    consumer_thread.start()

    # 両方のスレッドの終了を待つ
    producer_thread.join()
    consumer_thread.join()

    print("すべての処理が終了しました")
```

実行結果の例：

```text
データ登録： りんご
データを処理： りんご
データ登録： みかん
データ登録： バナナ
データを処理： みかん
データを処理： バナナ
すべての処理が終了しました
```

※スレッドの実行タイミングによって、登録と処理の表示順序は変わる。

### 処理速度が異なる場合

ProducerとConsumerの処理速度を変えることで、Queueにデータが一時的にたまることを確認した。

- Producer：0.5秒ごとにデータを登録
- Consumer：1つのデータを処理するのに2秒かかる

Producerの方が速いため、Consumerが処理する前にQueueへ複数のデータが登録される。

Consumerの処理が追いつかなくても、データはQueueに残り、登録された順番に処理される。

### 学習したポイント

- `threading.Thread()`：別スレッドで関数を実行する
- `start()`：スレッドを開始する
- `join()`：スレッドの終了を待つ
- `time.sleep()`：指定した秒数だけ処理を一時停止する
- `get()`：Queueからデータを取り出す。Queueが空の場合はデータが入るまで待機する
- `break`：現在のループを終了する

## 5. まとめ

今回の学習では、Queueを使ったデータの登録・取り出しから、プロセス間・スレッド間でのデータの受け渡しまで学習した。

特にProducer / Consumerでは、データを作成する処理とデータを処理する処理を分けることで、それぞれを独立して動かせることを確認した。

Queueを間に挟むことで、ProducerとConsumerの処理速度が異なっていても、データを順番に受け渡すことができる。

次は、これまで学習したカメラ処理とQueueを組み合わせ、カメラ映像を別の処理へ受け渡す方法を学習する。