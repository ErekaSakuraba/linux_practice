employees = [
    {"name": "田中", "salary": 450000},
    {"name": "佐藤", "salary": 350000},
    {"name": "鈴木", "salary": 420000}
]

for employee in employees:
    salary = employee["salary"]

    if salary >= 400000:
        result = "高給与"
    else:
        result = "通常"

    print(employee["name"] + "：" + result)