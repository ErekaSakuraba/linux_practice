import logging
from unittest import result

#ログの基本設定
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s:%(message)s",
    filename="app.log",
    encoding="utf-8",
    filemode="w"
)

def calculate():
    logging.info("計算処理を開始しました")

    numbers = [10, 20, 30]

    try:
        result = numbers[2]
    except IndexError:
        logging.exception("計算処理中にエラーが発生しました")

    logging.info("計算処理を終了しました")

calculate()

