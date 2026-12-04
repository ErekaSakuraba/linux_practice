import sqlite3

# データベースに接続する
conn = sqlite3.connect("join.db")

# usersテーブルを作成
conn.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    name TEXT
)
""")

# color_dataテーブルを作成
conn.execute("""
CREATE TABLE IF NOT EXISTS color_data(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    color TEXT,
    value INTEGER
)
""")

# 既存データを削除する
conn.execute("DELETE FROM users")
conn.execute("DELETE FROM color_data")

# usersテーブルにデータを登録する
conn.execute(
    "INSERT INTO users (id, name) VALUES (?, ?)",
    (1, "田中")
)
conn.execute(
    "INSERT INTO users (id, name) VALUES (?, ?)",
    (2, "佐藤")
)
conn.execute(
    "INSERT INTO users (id, name) VALUES (?, ?)",
    (3, "鈴木")
)

# color_dataテーブルにデータを登録する
conn.execute(
    "INSERT INTO color_data (user_id, color, value) VALUES (?, ?, ?)",
    (1, "red", 120)
)
conn.execute(
    "INSERT INTO color_data (user_id, color, value) VALUES (?, ?, ?)",
    (2, "blue", 80)
)
conn.execute(
    "INSERT INTO color_data (user_id, color, value) VALUES (?, ?, ?)",
    (1, "green", 150)
)

#変更を保存
conn.commit()
print("テーブルを作成しました")

# 2つのテーブルを結合するSQL
sql = """
SELECT
    users.name,
    color_data.color,
    color_data.value
FROM users
INNER JOIN color_data
ON users.id = color_data.user_id
"""
# SQLを実行する
Cursor = conn.execute(sql)
# 取得したデータをすべて取り出す
rows = Cursor.fetchall()
# 取得したデータを表示する
for row in rows:
    print(row)

# データベースとの接続を終了する
conn.close()
