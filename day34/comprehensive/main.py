import sqlite3
import matplotlib.pyplot as plt

# 日本語フォントを設定する
plt.rcParams["font.family"] = "Yu Gothic"

#データベースに接続
conn = sqlite3.connect("../aggregation/aggregation.db")

#SQLでユーザーごとの合計値を集計する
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

#SQL実行
cursor = conn.execute(sql)
#集計結果を全取得
rows = cursor.fetchall()
#結果表示
for row in rows:
    print(row)

#グラフ用データを作成
names = []
total_values =[]

for row in rows:
    names.append(row[0])
    total_values.append(row[1])

print(names)
print(total_values)

#棒グラフの作成
plt.bar(names, total_values)
#グラフタイトルと軸ラベルの設定
plt.title("Total Value by User")
plt.xlabel("User")
plt.ylabel("Total Value")

#グラフ画像の保存
plt.savefig("output_total_value.png")
#グラフの表示
plt.show()

#データベースを閉じる
conn.close()