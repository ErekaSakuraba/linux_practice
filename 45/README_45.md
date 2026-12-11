# 高度なデバッグ

## 目次

- Tracebackによるエラー調査
- 複数の関数を経由するエラーの追跡
- loggingを使った処理状況の記録
- logging.exception()による例外情報の記録
- エラー発生後の処理制御
- 学習結果・まとめ

---

## 1. Tracebackによるエラー調査

### 1-1. エラーの種類と原因

Pythonでエラーが発生した場合、Tracebackを確認することで、エラーの種類や発生した場所を特定できる。

今回確認したエラー：

- `IndexError`
　- リストの範囲外のインデックスを指定した場合に発生する。
- `NameError`
　- 定義されていない変数や関数名を使用した場合に発生する。
- `ZeroDivisionError`
　- 0で割り算をした場合に発生する。

### 1-2. Tracebackの確認

例：

```python
numbers = [10, 20, 30]
print(numbers[5])
```

実行すると、次のエラーが発生する。

```text
IndexError: list index out of range
```

`numbers`には3つの要素しかないため、使用できるインデックスは`0、1、2`。

`numbers[5]`を指定したことでエラーが発生した。

Tracebackでは、エラーの種類だけではなく、エラーが発生したファイル名や行番号も確認できる。

---

## 2. 複数の関数を経由するエラーの追跡

複数の関数を呼び出すプログラムでは、Tracebackから関数の呼び出し順序を追跡できる。

今回使用した関数：

- `load_data()`：データの読み込み
- `process_data()`：データの加工
- `save_data()`：データの保存
- `main()`：各処理の実行

`process_data()`内でエラーが発生した場合、Tracebackから`main()`が`process_data()`を呼び出していることも確認できる。

### 学習したこと

- Tracebackを上から下まで確認する。
- 関数の呼び出し順序を追う。
- エラーが発生した行を特定する。
- 原因を修正して再実行し、正常終了することを確認する。

---

## 3. loggingを使った処理状況の記録

`logging`を使用すると、プログラムの処理状況やエラー情報をログとして記録できる。

主なログレベル：

| レベル | 役割 |
|---|---|
| DEBUG | 詳細なデバッグ情報 |
| INFO | 通常の処理状況 |
| WARNING | 注意が必要な状態 |
| ERROR | エラーが発生した状態 |
| CRITICAL | 重大なエラー |

### ログファイルへの出力

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s:%(message)s",
    filename="process.log",
    encoding="utf-8",
    filemode="w"
)
```

- `level`：記録するログレベルを指定する。
- `format`：ログの表示形式を指定する。
- `filename`：出力先のファイルを指定する。
- `encoding`：文字コードを指定する。
- `filemode="w"`：実行時にログファイルを上書きする。

### 処理状況の記録

処理の開始と終了にログを入れることで、どこまで正常に進んだかを確認できる。

```python
logging.info("データ読み込み開始")
logging.info("データ読み込み完了")

logging.info("データ加工開始")
logging.info("データ加工完了")

logging.info("データ保存開始")
logging.info("データ保存完了")
```

ログが途中で途切れている場合、最後に記録された処理の次の段階で問題が発生した可能性がある。

---

## 4. logging.exception()による例外情報の記録

`logging.exception()`は、例外処理の中で使用すると、指定したメッセージとエラーの詳細、Tracebackを記録できる。

```python
def process_data(data):
    logging.info("データ加工開始")

    try:
        result = data[5]

    except IndexError:
        logging.exception("データ加工中にエラーが発生しました")
        return None

    logging.info("データ加工完了")
    return result
```

### 学習したこと

- `try`：エラーが発生する可能性のある処理を記述する。
- `except`：指定した例外が発生した場合の処理を記述する。
- `logging.exception()`：例外の詳細とTracebackをログに記録する。
- `return None`：処理結果として None を返し、呼び出し元に処理が成功しなかったことを伝える。

通常の`logging.error()`と異なり、`logging.exception()`は例外情報のTracebackも記録できる。

---

## 5. エラー発生後の処理制御

データ加工に失敗した場合、そのデータを保存しないように処理を制御した。

```python
def main():
    data = load_data()
    result = process_data(data)

    if result is not None:
        save_data(result)
    else:
        logging.warning("データ加工に失敗したため、保存を中止しました")
```

### 学習したこと

- `return None`で処理の失敗を呼び出し元に伝える。
- `is not None`で処理結果が None ではないことを確認する。
- 加工に失敗した場合は保存処理を実行しない。
- `logging.warning()`で保存を中止したことを記録する。

### 実行結果

**エラー発生時**

```text
INFO:データ読み込み開始
INFO:データ読み込み完了
INFO:データ加工開始
ERROR:データ加工中にエラーが発生しました
Traceback (most recent call last):
  ...
IndexError: list index out of range
WARNING:データ加工に失敗したため、保存を中止しました
```

**正常終了時**

```text
INFO:データ読み込み開始
INFO:データ読み込み完了
INFO:データ加工開始
INFO:データ加工完了
INFO:データ保存開始
INFO:データ保存完了
```

エラー発生時と正常終了時でログの内容が変わることを確認した。

---

## 6. 学習結果・まとめ

今回の学習では、Tracebackやログを利用してエラーの原因を調査する方法を学んだ。

理解できたこと：

- Tracebackからエラーの種類や発生箇所を特定できる。
- 複数の関数を経由した処理でも、呼び出し順序を追跡できる。
- loggingを使って処理状況をファイルに記録できる。
- `logging.exception()`で例外の詳細とTracebackを記録できる。
- エラー発生後の処理を制御し、失敗したデータの保存を防止できる。

今回の学習を通して、エラーが発生したときに原因を特定するだけでなく、ログを残して状況を把握し、安全に処理を制御することの重要性を理解した。