import socket


# 接続先の設定
HOST = "127.0.0.1"
PORT = 50000

# ソケットを作成
client_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)


try:
    # サーバーに接続
    client_socket.connect((HOST, PORT))
    print("サーバーに接続しました")

    while True:
        # キーボードからメッセージを入力
        message = input("サーバーに送るメッセージ：")

        # 入力したメッセージを送信
        try:
            client_socket.sendall(message.encode("utf-8"))

        except ConnectionResetError:
            print("サーバーが強制切断しました")
            break

        if message == "exit":
            break

        print("メッセージを送信しました")


        # サーバーからの返信を受信
        try:
            data = client_socket.recv(1024)

        except ConnectionResetError:
            print("サーバーが強制切断しました")
            break
        
        if not data:
            print("サーバーが切断しました")
            break

        # バイト列を文字列に変換
        response = data.decode("utf-8")

        print("サーバーからの返信：", response)

finally:
    # ソケットを閉じる
    client_socket.close()
    print("クライアントのソケットを閉じました")