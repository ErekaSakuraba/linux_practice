from unittest import result


def load_data():
    print("データを読み込みます")
    data = [10, 20, 30]
    return data

def process_data(data):
    print("データを処理します")
    result = data[2]
    return result

def save_data(result):
    print("データを保存します")
    print(result)

def main():
    data = load_data()
    result = process_data(data)
    save_data(result)

main()
