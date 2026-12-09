# リストと辞書を用いたデータ管理
employees = [
    {"name": "田中", "salary": 450000},
    {"name": "佐藤", "salary": 350000},
    {"name": "鈴木", "salary": 420000}
]

# 繰り返し処理・条件分岐
for employee in employees:
    salary = employee["salary"]

    if salary >= 400000:
        result = "高給与"
    else:
        result = "通常"

    print(employee["name"] + "：" + result)

# ファイルへの書き込み
try:
    with open("employee.txt", "w", encoding="utf-8") as file:
        for employee in employees:
            file.write(employee["name"] + "\n")

    print("ファイルへの書き込みが完了しました。")

    # ファイルの読み込み
    with open("employee.txt", "r", encoding="utf-8") as file:
        content = file.read()

    print("ファイルの内容：")
    print(content)

except OSError as e:
    print("ファイル操作中にエラーが発生しました。", e)