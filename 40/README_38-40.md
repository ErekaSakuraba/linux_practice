# DAY38～40：Queue/SQLite/複数処理の統合

## 目次

- カメラとQueueの連携
- SQLiteとの連携
- 複数処理の統合
- 学習のまとめ

---

## カメラとQueueの連携

### 1. 学習内容

カメラから取得した映像データをQueueで受け渡し、ProducerとConsumerに処理を分ける方法を学習した。

### 2. Queueを使用する目的

Queueは、データを一時的に保存し、別の処理へ受け渡すための仕組み。

今回の学習では、カメラから取得したフレームをQueueに登録し、Consumer側で取り出して表示した。

### 3. 処理の流れ

1. Producerがカメラ映像を取得する。
2. 取得したフレームをQueueに登録する。
3. ConsumerがQueueからフレームを取り出す。
4. OpenCVでカメラ映像を表示する。

### 4. ProducerとConsumer

- Producer：データを生成してQueueに登録する役割
- Consumer：Queueからデータを取り出して処理する役割

今回はProducerを別スレッドで実行し、Consumerはメインスレッドで実行した。

OpenCVの画面表示処理はメインスレッドで行う構成にした。

### 5. 使用した主な機能

| 機能 | 役割 |
|---|---|
|`queue.Queue()` | データ受け渡し用Queueの作成 |
|`put()` | Queueにデータを登録 |
|`get()` | Queueからデータを取得 |
|`threading.Thread()` | スレッドの作成 |
|`threading.Event()` | スレッドに停止を通知 |
|`join()` | スレッドの終了を待つ |
|`VideoCapture()` | カメラ映像の取得 |

### 6. 終了処理

Queueに`None`を登録することで、Consumerに処理終了を知らせる方法を学習した。

```python
frame_queue.put(None)
```

Consumer側では、取得したデータが`None`だった場合にループを終了する。

```python
if queue_frame is None:
    break
```

---

## SQLiteとの連携

### 1. 学習内容

DAY38で作成したカメラとQueueの仕組みにSQLiteを組み合わせ、カメラ映像から取得した色情報をデータベースに保存する方法を学習した。

### 2. SQLiteとは

SQLiteはPythonから利用できる軽量なデータベース。
Pythonの標準ライブラリである`sqlite3`を使用して、データベースやテーブルの作成、データの登録・取得ができる。

### 3. テーブルの作成

今回は、カメラから取得したBGR値を保存する`camera_data`テーブルを作成した。

```python
cursor.execute("""
    CREATE TABLE IF NOT EXISTS camera_data(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        blue INTEGER,
        green INTEGER,
        red INTEGER
    )
""")
```

各カラムの役割は以下のとおり。

| カラム | 内容 |
|---|---|
| id | データを識別するID |
| blue | 青色の画素値 |
| green |緑色の画素値 |
| red | 赤色の画素値 |

### 4. カメラから色情報を取得

取得したフレームの座標`(300, 300)`からBGR値を取得した。

```python
blue, green, red = queue_frame[300, 300]

color_data = (int(blue), int(green), int(red))
```

### 5. データの登録

SQLの`INSERT`文を使用してデータを登録した。

```python
cursor.execute(
    "INSERT INTO camera_data (blue,green,red) VALUES (?,?,?)",
    color_data
)
conn.commit()
```

`commit()`を実行することで、データベースへの変更を確定する。

### 6. データの取得と件数確認

`SELECT`文を使用して保存したデータを取得した。

```python
cursor.execute("SELECT * FROM camera_data")
rows = cursor.fetchall()

for row in rows:
    print(row)
```

また、`COUNT(*)`を使用して保存件数を取得した。

```python
cursor.execute("SELECT COUNT(*) FROM camera_data")
count = cursor.fetchone()[0]

print("保存件数：", count)
```

- `COUNT(*)`：データの件数を数える
- `fetchone()`：検索結果を1行取得する
- `[0]`：取得した1行の最初の値を取り出す

### 7. 実行結果

カメラ映像から取得したBGR値がSQLiteに保存され、SELECT文で登録内容を確認できた。
保存件数も取得できることを確認した。

---

## 複数処理の統合

### 1. 学習内容

DAY39で学習したthreading、Queue、SQLiteを組み合わせ、カメラ映像の取得・表示とデータベースへの保存を並行して実行する仕組みを作成した。

DAY39ではConsumerがBGR値を取得した後、そのままSQLiteに保存していた。
DAY40ではSQLiteへの保存処理を別スレッドに分けることで、処理を分担する構成に変更した。

### 2. 処理の流れ

今回のプログラムでは、2つのQueueを使用した。

**frame_queue**
カメラから取得した画像データを受け渡す。

**data_queue**
画像から取得したBGR値をDB保存スレッドに受け渡す。

全体は以下の通り。

```text
Producerスレッド
  ↓
カメラ映像を取得
  ↓
frame_queue
  ↓
メインスレッド
  ├─ カメラ映像を表示
  └─ BGR値を取得
       ↓
    data_queue
       ↓
    DB保存スレッド
       ↓
    SQLite

```

### 3. DB保存スレッドの作成

DB保存用の関数`db_writer()`を作成した。

```python
def db_writer(data_queue):
    conn = sqlite3.connect("camera.db")
    cursor = conn.cursor()

    while True:
        color_data = data_queue.get()

        if color_data is None:
            break

        cursor.execute(
            "INSERT INTO camera_data (blue, green, red) VALUES (?,?,?)",
            color_data
        )

    conn.commit()
    conn.close()
```

DB保存用スレッドでは、QueueからBGR値を取り出し、SQLiteに登録する。
データが`None`の場合は保存処理を終了する。

### 4. メインスレッドからDB保存用Queueへ登録

Consumerでは、BGR値を取得した後、SQLiteに直接登録せず、`data_queue`に登録するように変更した。

```python
blue, green, red = queue_frame[300,300]

color_data = (int(blue), int(green), int(red))

data_queue.put(color_data)
```

これにより、メインスレッドはDB保存処理を直接実行せず、DB保存スレッドにデータを渡せるようになった。

### 5. DB保存スレッドの起動

`threading.Thread()`を使用してDB保存スレッドを作成し、実行した。

```python
db_thread = threading.Thread(
    target = db_writer,
    args = (data_queue,)
)

db_thread.start()
```

DB保存スレッドとカメラ取得スレッドをそれぞれ起動し、メインスレッドではConsumerを実行する。

### 6. スレッドの終了処理

カメラ取得スレッドの終了を待った後、DB保存用Queueに`None`を登録する。

```python
producer_thread.join()

data_queue.put(None)
db_thread.join()
```

DB保存スレッドは`None`を受け取るとループを終了する。
`join()`を使用することで、各スレッドの処理が終了するまで待つことができる。

### 7. SQLite接続時の注意点

SQLiteの接続やカーソルは、基本的に作成したスレッド内で使用する。
今回のDB保存スレッドでは、関数内で新しく接続とカーソルを作成した。

```python
conn = sqlite3.connect("camera.db")
cursor = conn.cursor()
```

メインスレッドで作成したカーソルをDB保存スレッドに渡さず、それぞれのスレッドで役割を分けて使用した。

### 8. 実行結果

カメラ映像を表示しながら、BGR値をSQLiteに保存できることを確認した。
実行時には以下のように表示された。

```text
カメラを起動しました。
カメラを終了しました。
保存件数：53
...
すべての処理が終了しました。
```

※保存件数はカメラの実行時間や処理速度によって変化する。

---

## 学習のまとめ

今回のDAY38～40では、カメラ映像の取得からDBへの保存まで、一連の処理を段階的に作成した。

学習を通して理解できたことは以下のとおり。

- Queueを使用すると、異なる処理間でデータを受け渡せる。
- ProducerとConsumerに処理を分けることで、データの生成と処理を分担できる。
- threadingを使用すると、複数の処理を並行して実行できる。
- SQLiteを使用すると、取得したデータをDBに保存できる。
- `None`を終了合図として使用することで、Queueを利用した処理を終了できる。
- `join()`を使用すると、スレッドの終了を待つことができる。

DAY40では、DB保存処理を別スレッドに分けたことで、メインスレッドでのカメラ表示・データ取得とDB保存処理を並行して進められる構成を実装できた。

今後は、今回学習したQueue、threading、SQLiteの仕組みを組み合わせ、より実践的なデータ取得・処理プログラムに応用していきたい。