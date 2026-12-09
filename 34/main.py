import sqlite3

# データベースに接続する
conn = sqlite3.connect("sample.db")
print("データベースに接続しました")

# テーブルを作成するSQL
sql = """
CREATE TABLE IF NOT EXISTS color_Data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    color TEXT,
    value INTEGER
)
"""

# SQLを実行する
conn.execute(sql)

# 変更を保存する
conn.commit()
print("テーブルを作成しました")

# データを登録するSQL
sql = "INSERT INTO color_data (color, value) VALUES (?, ?)"
#SQLを実行する
conn.execute(sql, ("red", 120))
# 変更を保存する
conn.commit()
print("データを登録しました")

# データを取得するSQL
sql = "SELECT * FROM color_data"
# SQLを実行する
sqlite3.Cursor = conn.execute(sql)
# 取得したデータをすべて取り出す
rows = sqlite3.Cursor.fetchall()
# 取得したデータを表示する
for row in rows:
    print(row)

# データベースとの接続を終了する
conn.close()
print("データベースを閉じました")