import socket


# ソケットを作成する
server_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

print("ソケットを作成しました")

# IPアドレスとポート番号を設定
HOST = "127.0.0.1"
PORT = 50000

# IPアドレスとポート番号をソケットに紐づける
server_socket.bind((HOST, PORT))

# 接続を待ち受ける状態にする
server_socket.listen()

client_socket = None

try:
    # クライアントからの接続を受け付ける
    client_socket, address = server_socket.accept()

    print("クライアントが接続しました")
    print("接続元：", address)

    while True:
        # クライアントからデータを受信
        try:
            data = client_socket.recv(1024)

        except ConnectionResetError:
            print("クライアントが強制切断しました")
            break

        # クライアントが切断した場合
        if not data:
            print("クライアントが切断しました")
            break

        # バイト列を文字列に変換
        message = data.decode("utf-8")

        # 受信したメッセージを表示
        print("受信したメッセージ：", message)

        if message == "こんにちは":
            response = "こんにちは！"

        elif message == "おはよう":
            response = "おはようございます！"

        elif message == "おやすみ":
            response = "おやすみなさい！"

        elif message == "exit":
            break

        else:
            response = f"「{message}」を受信しました！"

        client_socket.sendall(response.encode("utf-8"))
        print("返信を送信しました")
finally:
    # クライアントとの接続を閉じる
    if client_socket is not None:
        client_socket.close()

    # サーバーの待ち受けを終了する
    server_socket.close()

    print("サーバーのソケットを閉じました")