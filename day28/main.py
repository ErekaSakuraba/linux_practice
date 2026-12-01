from concurrent.futures import thread
import time
import threading

# ==============================
# 処理1
# ==============================
def task1():
    for i in range(5):
        print("task1:", i)
        time.sleep(1)

# ==============================
# 処理2
# ==============================
def task2():
    for i in range(5):
        print("task2:", i)
        time.sleep(1)

# ==============================
# スレッドの作成・実行
# ==============================
# task1を実行するスレッドを作成する
thread1 = threading.Thread(target=task1)

#task2を実行するスレッドを作成する
thread2 = threading.Thread(target=task2)

#各スレッドを開始する
thread1.start()
thread2.start()

#両方のスレッドが終了するまで待機する
thread1.join()
thread2.join()

print("すべての処理が終了しました")