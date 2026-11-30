employees = [
    {"name": "田中", "salary": 450000},
    {"name": "佐藤", "salary": 350000},
    {"name": "鈴木", "salary": 420000}
]

for employee in employees:
    print(employee["name"])
    print(employee.get("age", "年齢未登録"))