import re
import sqlite3

def create_table():
    # データベースに接続する
    conn = sqlite3.connect("camera.db")
    
    #カーソルを作成する
    cursor = conn.cursor()

    # テーブルを作成する
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS camera_data(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        blue INTEGER,
        green INTEGER,
        red INTEGER
        )
    """)

    # 変更を確定する
    conn.commit()

    # 接続を閉じる
    conn.close()

def save_color(color_data):
    # データベースに接続する
    conn = sqlite3.connect("camera.db")

    # カーソルを作成する
    cursor = conn.cursor()

    # データを登録する
    cursor.execute(
        "INSERT INTO camera_data(blue,green,red)VALUES (?,?,?)",
        color_data
    )

    # 変更を確定する
    conn.commit()

    # 接続を閉じる
    conn.close()

def get_count():
    # データベースに接続する
    conn = sqlite3.connect("camera.db")

    # カーソルを作成する
    cursor = conn.cursor()

    # 保存件数を取得する
    cursor.execute("SELECT COUNT(*) FROM camera_data")
    count = cursor.fetchone()[0]

    # 接続を閉じる
    conn.close()

    #件数を返す
    return count

def get_all_data():
    # データベースに接続する
    conn = sqlite3.connect("camera.db")

    # カーソルを作成する
    cursor = conn.cursor()

    # 保存データを取得する
    cursor.execute("SELECT * FROM camera_data")
    rows = cursor.fetchall()

    # 接続を閉じる
    conn.close()

    # データを返す
    return rows