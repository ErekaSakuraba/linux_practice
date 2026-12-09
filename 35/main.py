#DAY22：Queue入門
import queue

# Queueを作成する
data_queue = queue.Queue()

# Queueにデータを追加する
data_queue.put("りんご")
data_queue.put("みかん")
data_queue.put("ぶどう")

# Queueに入っているデータ数を確認する
print("データ数：", data_queue.qsize())

# Queueからデータを取り出す
for i in range(data_queue.qsize()):
    item = data_queue.get()
    print("取り出したデータ：", item)

try:
    item = data_queue.get_nowait()
    print("取り出したデータ：", item)

except queue.Empty:
    print("Queueにデータがありません")