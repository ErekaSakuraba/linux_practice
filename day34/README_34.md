# SQLite・SQL応用・データ可視化（DAY14補完・DAY19〜21）

## 目次

- [1. 学習目的](#1-学習目的)
- [2. SQLiteとは](#2-sqliteとは)
- [3. データベースへの接続](#3-データベースへの接続)
- [4. テーブルの作成](#4-テーブルの作成)
- [5. データの登録（INSERT）](#5-データの登録insert)
- [6. データの取得（SELECT）](#6-データの取得select)
- [7. テーブルの結合（JOIN）](#7-テーブルの結合join)
- [8. データの集計（GROUP BY・SUM・COUNT）](#8-データの集計group-by・sum・count)
- [9. データの並び替え（ORDER BY）](#9-データの並び替えorder-by)
- [10. Pythonによるデータ取得と加工](#10-pythonによるデータ取得と加工)
- [11. Matplotlibによるグラフ作成](#11-matplotlibによるグラフ作成)
- [12. 実行結果](#12-実行結果)
- [13. 学習のまとめ](#13-学習のまとめ)

## 1. 学習目的

- PythonからSQLiteデータベースに接続し、データを管理する方法を学ぶ。
- SQLを使用したテーブルの作成、データの登録、取得方法を理解する。
- 複数のテーブルを結合し、データを集計する方法を学ぶ。
- SQLで集計したデータをPythonで取得・加工する方法を理解する。
- Matplotlibを使用して、集計結果をグラフとして可視化する。

## 2. SQLiteとは

SQLiteは、軽量なデータベース管理システム。

- データベースをファイルとして管理できる。
- 別途データベースサーバーを起動する必要がない。
- Pythonでは標準ライブラリの`sqlite3`を使用して操作できる。

## 3. データベースへの接続

`sqlite3.connect()`を使用してデータベースに接続する。

```python
import sqlite3

# データベースに接続する
conn = sqlite3.connect("sample.db")
```

- `sqlite3.connect()`：データベースに接続する。
- 指定したファイルが存在しない場合は、新しく作成される。
- `conn`：データベースとの接続を管理するオブジェクト。

## 4. テーブルの作成

SQLの`CREATE TABLE`を使用してテーブルを作成する。

```python
# テーブルを作成するSQL
sql = """
CREATE TABLE IF NOT EXISTS color_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    color TEXT,
    value INTEGER
)
"""

# SQLを実行する
conn.execute(sql)

# 変更を保存する
conn.commit()
```

作成したテーブルの構成は以下の通り。

| 列名 | データ型 | 説明 |
|---|---|---|
| id | INTEGER | 自動で付与される番号 |
| color | TEXT | 色の名前 |
| value | INTEGER | 数値 |

- `CREATE TABLE`：テーブルを作成する。
- `IF NOT EXISTS`：同じ名前のテーブルが存在しない場合のみ作成する。
- `PRIMARY KEY`：主キーを指定する。
- `AUTOINCREMENT`：番号を自動で増加させる。
- `commit()`：変更内容を保存する。

## 5. データの登録（INSERT）

SQLの`INSERT INTO`を使用してデータを登録する。

```python
# データを登録するSQL
sql = "INSERT INTO color_data (color, value) VALUES (?, ?)"

# SQLを実行する
conn.execute(sql, ("red", 120))

# 変更を保存する
conn.commit()
```

- `INSERT INTO`：テーブルにデータを追加する。
- `?`：値を後から渡すためのプレースホルダー。
- `("red", 120)`：登録する値。
- `commit()`：登録内容を保存する。

## 6. データの取得（SELECT）

SQLの`SELECT`を使用して登録したデータを取得する。

```python
# データを取得するSQL
sql = "SELECT * FROM color_data"

# SQLを実行する
cursor = conn.execute(sql)

# 検索結果をすべて取得する
rows = cursor.fetchall()

# 取得データを表示する
for row in rows:
    print(row)
```

実行結果：

```text
(1, 'red', 120)
(2, 'red', 120)
```

※上記はデータを2回登録した場合の実行結果。

- `SELECT *`：テーブルの全列を取得する。
- `fetchall()`：検索結果をすべて取得する。
- `for row in rows`：取得したデータを1件ずつ表示する。

## 7. テーブルの結合（JOIN）

複数のテーブルに分かれているデータを、関連する列を基準に結合する方法を学習した。

今回は、ユーザー情報を管理する`users`テーブルと、色の数値を管理する`color_data`テーブルを使用した。

### 使用したテーブル

**users**

| id | name |
|---|---|
| 1 | 田中 |
| 2 | 佐藤 |
| 3 | 鈴木 |

**color_data**

| id | user_id | color | value |
|---|---|---|---|
| 1 | 1 | red | 120 |
| 2 | 2 | blue | 80 |
| 3 | 1 | green | 150 |

### JOINの実行

```sql
SELECT
    users.name,
    color_data.color,
    color_data.value
FROM users
INNER JOIN color_data
ON users.id = color_data.user_id
```

実行結果：

```text
('田中', 'red', 120)
('佐藤', 'blue', 80)
('田中', 'green', 150)
```

- `INNER JOIN`：両方のテーブルで条件が一致するデータを取得する。
- `ON`：テーブルを結合する条件を指定する。
- `users.id = color_data.user_id`：ユーザーIDを基準に結合する。

INNER JOINでは、結合条件に一致するデータのみ取得されるため、色データが登録されていない鈴木の情報は表示されない。

## 8. データの集計（GROUP BY・SUM・COUNT）

`GROUP BY`を使用して、ユーザーごとにデータをまとめる方法を学習した。

### COUNTによる件数の集計

```sql
SELECT
    users.name,
    COUNT(*) AS data_count
FROM users
INNER JOIN color_data
ON users.id = color_data.user_id
GROUP BY users.id
```

実行結果：

```text
('田中', 2)
('佐藤', 1)
('鈴木', 0)
```

※INNER JOINを使用している場合、鈴木は集計結果に含まれない。実際の演習では、各ユーザーに2件ずつデータを登録した状態で実行した。

### SUMによる合計値の集計

```sql
SELECT
    users.name,
    SUM(color_data.value) AS total_value
FROM users
INNER JOIN color_data
ON users.id = color_data.user_id
GROUP BY users.id
```

実行結果：

```text
('田中', 270)
('佐藤', 180)
('鈴木', 250)
```

- `GROUP BY`：指定した列の値ごとにデータをグループ化する。
- `COUNT(*)`：グループ内のデータ件数を数える。
- `SUM()`：グループ内の数値を合計する。
- `AS`：取得結果の列に別名を付ける。

## 9. データの並び替え（ORDER BY）

`ORDER BY`を使用して、集計結果を指定した項目で並び替える方法を学習した。

```sql
SELECT
    users.name,
    SUM(color_data.value) AS total_value
FROM users
INNER JOIN color_data
ON users.id = color_data.user_id
GROUP BY users.id
ORDER BY total_value DESC
```

実行結果：

```text
('田中', 270)
('鈴木', 250)
('佐藤', 180)
```

- `ORDER BY`：指定した列を基準に並び替える。
- `DESC`：降順（大きい順）。
- `ASC`：昇順（小さい順）。

## 10. Pythonによるデータ取得と加工

SQLで集計した結果をPythonで取得し、グラフ作成に使用できる形式に加工した。

```python
# SQLを実行する
cursor = conn.execute(sql)

# 集計結果をすべて取得する
rows = cursor.fetchall()

# グラフ用のデータを作成する
names = []
total_values = []

for row in rows:
    names.append(row[0])
    total_values.append(row[1])
```

取得したデータ：

```python
names = ["田中", "鈴木", "佐藤"]
total_values = [270, 250, 180]
```

- `fetchall()`：検索結果をすべて取得する。
- `row[0]`：タプルの先頭にあるユーザー名を取得する。
- `row[1]`：タプルの2番目にある合計値を取得する。
- `append()`：リストの末尾にデータを追加する。

SQLの検索結果はタプルとして取得されるため、インデックスを指定して必要なデータを取り出した。

## 11. Matplotlibによるグラフ作成

Pythonで取得・加工したデータを、Matplotlibを使用して棒グラフにした。

```python
import matplotlib.pyplot as plt

# 日本語フォントを設定する
plt.rcParams["font.family"] = "Yu Gothic"

# 棒グラフを作成する
plt.bar(names, total_values)

# グラフのタイトルと軸ラベルを設定する
plt.title("ユーザーごとの合計値")
plt.xlabel("ユーザー")
plt.ylabel("合計値")

# グラフを画像として保存する
plt.savefig("output_total_value.png")

# グラフを表示する
plt.show()
```

- `plt.bar()`：棒グラフを作成する。
- `plt.title()`：グラフのタイトルを設定する。
- `plt.xlabel()`：横軸のラベルを設定する。
- `plt.ylabel()`：縦軸のラベルを設定する。
- `plt.savefig()`：グラフを画像ファイルとして保存する。
- `plt.show()`：グラフを画面に表示する。
- `plt.rcParams["font.family"]`：グラフに使用するフォントを指定する。

日本語が文字化けしたため、Windowsに標準搭載されている「Yu Gothic」を指定して表示を改善した。

## 12. 実行結果

SQLでユーザーごとの合計値を集計し、Pythonで取得したデータを棒グラフとして表示・保存できた。

**図1：ユーザーごとの合計値**

![ユーザーごとの合計値](./comprehensive/output_total_value.png)

実行結果：

| ユーザー | 合計値 |
|---|---:|
| 田中 | 270 |
| 鈴木 | 250 |
| 佐藤 | 180 |

## 13. 学習のまとめ

- Pythonの`sqlite3`を使用してデータベースに接続できることを学んだ。
- SQLの`CREATE TABLE`を使用してテーブルを作成できた。
- `INSERT INTO`を使用してデータを登録できた。
- `SELECT`と`fetchall()`を使用してデータを取得できた。
- `INNER JOIN`を使用して複数のテーブルを結合できた。
- `GROUP BY`、`COUNT()`、`SUM()`を使用してデータを集計できた。
- `ORDER BY`を使用して集計結果を並び替えられた。
- SQLで集計した結果をPythonで受け取り、リストに加工できた。
- Matplotlibを使用して集計結果を棒グラフとして可視化できた。
- グラフを画像ファイルとして保存できた。

今回の演習を通して、データベースへのデータ登録から、SQLによる検索・集計、Pythonでのデータ加工、グラフによる可視化までの一連の流れを理解した。

※本学習では、提出済み学習計画のDAY14（SQLite入門）で未実施だった内容を補完するとともに、DAY19（JOIN）、DAY20（GROUP BY・集計・ORDER BY）、DAY21（総合演習）に相当する内容を学習した。