import logging
from tkinter import NO

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s:%(message)s",
    filename="process.log",
    encoding="utf-8",
    filemode="w"
)

def load_data():
    logging.info("データ読み込み開始")
    data = [10, 20, 30]
    logging.info("データ読み込み完了")
    return data

def process_data(data):
    logging.info("データ加工開始")
    try:
        result = data[2]

    except IndexError:
        logging.exception("データ加工中にエラーが発生しました")
        return None
    
    logging.info("データ加工完了")
    return result

def save_data(result):
    logging.info("データ保存開始")
    logging.info("データ保存完了")

def main():
    data = load_data()
    result = process_data(data)

    if result is not None:
        save_data(result)
    else:
        logging.warning("データ加工に失敗したため、保存を中止しました")

main()