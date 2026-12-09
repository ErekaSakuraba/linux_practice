import sqlite3

# データベースに接続
conn = sqlite3.connect("aggregation.db")

#usersテーブル
conn.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY,
    name TEXT
)
""")

# color_dataテーブル
conn.execute("""
CREATE TABLE IF NOT EXISTS color_data(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    color TEXT,
    value INTEGER
) 
""")

#既存データを削除
conn.execute("DELETE FROM users")
conn.execute("DELETE FROM color_data")

# usersテーブルにデータを登録
conn.executemany(
    "INSERT INTO users (id, name) VALUES (?, ?)",
    [
        (1, "田中"),
        (2, "佐藤"),
        (3, "鈴木")
    ]
)

# color_dataテーブルにデータを登録
conn.executemany(
    "INSERT INTO color_data (user_id, color, value) VALUES (?,?,?)",
    [
        (1,"red",120),
        (2,"blue",80),
        (1, "green",150),
        (2,"red",100),
        (3,"blue",200),
        (3,"green",50)
    ]
)

# 変更を保存する
conn.commit()
print("データを登録しました")

# ユーザーごとのデータ件数を集計するSQL
sql = """
SELECT
    users.name,
    SUM(color_data.value) AS total_value
FROM users
INNER JOIN color_data
ON users.id = color_data.user_id
GROUP BY users.id
ORDER BY total_value DESC
"""

#SQLを実行
cursor = conn.execute(sql)
#データを取得する
rows = cursor.fetchall()
#結果を表示
for row in rows:
    print(row)

# データベースとの接続を終了する
conn.close()