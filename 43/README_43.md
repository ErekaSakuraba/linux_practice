# AI・異常検知入門

## 目次

- 異常検知とは
- 平均値・分散・標準偏差
- 正常範囲の設定
- BGRデータを使った異常検知

---

## 異常検知とは

異常検知とは、通常のデータや動作のパターンと異なるものを見つける仕組みである。

### 主な活用例

- 機械の温度や振動の異常検知
- 製品の品質検査
- ネットワークの不正アクセス検知
- カメラ映像から取得した色の変化の検知

### 今回の学習で使用したデータ

通常の色データと、異常と考えられるデータを用意した。

```python
normal_data = [
    [48, 48, 48],
    [50, 49, 48],
    [47, 48, 49],
    [51, 50, 48],
    [49, 50, 51]
]

new_data = [
    [48, 49, 49],
    [50, 50, 50],
    [200, 10, 10],
    [49, 48, 51]
]
```

- `normal_data`：正常な状態となるBGRデータ
- `new_data`：判定対象となるBGRデータ

---

## 平均値・分散・標準偏差

正常なデータの特徴を数値で把握するため、平均値・分散・標準偏差を計算した。

### 1. 平均値

データの合計をデータ数で割った値。

```python
average = sum(data) / len(data)
```

### 2. 分散

データが平均値からどの程度散らばっているかを表す値。
各データと平均値の差を2乗し、その平均を求める。

```python
variance = sum(
    (value - average) ** 2 for value in data
) / len(data)
```

### 3. 標準偏差

分散の平方根。データの散らばり具合を元のデータと同じ単位で表す。

```python
import math

standard_deviation = math.sqrt(variance)
```

### 計算結果

| 項目 | B | G | R |
|---|---:|---:|---:|
| 平均値 | 49.0 | 49.0 | 48.8 |
| 分散 | 2.0 | 0.8 | 1.36 |
| 標準偏差 | 1.41 | 0.89 | 1.17 |

標準偏差が大きいほど、データの散らばりが大きいことを意味する。

---

# 正常範囲の設定

今回は、平均値を中心に標準偏差の2倍を加減した範囲を正常範囲として設定した。

**正常範囲 = 平均値 ± 標準偏差 × 2** **

```python
lower_limit = average - standard_deviation * 2
upper_limit = average + standard_deviation * 2
```

### BGRそれぞれの正常範囲

| 色成分 | 下限値 | 上限値 |
|---|---:|---:|
| B | 46.17 | 51.83 |
| G | 47.21 | 50.79 |
| R | 46.47 | 51.13 |

この範囲から外れた値を異常の候補として判定する。

※今回は異常検知の仕組みを理解するための簡易的な判定方法であり、すべてのデータに適用できる基準ではない。

---

## BGRデータを使った異常検知

取得したBGRデータが、それぞれの正常範囲内にあるかを判定する。

```python
if(
    data[0] < blue_lower_limit or
    data[0] > blue_upper_limit or
    data[1] < green_lower_limit or
    data[1] > green_upper_limit or
    data[2] < red_lower_limit or
    data[2] > red_upper_limit
):
    print("異常")
else:
    print("正常")
```

`or`を使用することで、B・G・Rのうち1つでも正常範囲から外れた場合に異常と判定できる。

---

## 異常箇所の特定

異常と判定された場合、どの色の成分が正常範囲から外れているかを確認できるようにした。

```python
abnormal_channels = []

if data[0] < blue_lower_limit or data[0] > blue_upper_limit:
    abnormal_channels.append("B")

if data[1] < green_lower_limit or data[1] > green_upper_limit:
    abnormal_channels.append("G")

if data[2] < red_lower_limit or data[2] > red_upper_limit:
    abnormal_channels.append("R")

if abnormal_channels:
    print("異常")
    print("異常箇所：", abnormal_channels)
else:
    print("正常")
```

### 使用した処理

- `append()`：リストに要素を追加する。
- `abnormal_channels`：異常と判定された色成分を格納するリスト。
- `if abnormal_channels`：リストに要素が入っているかを判定する。

B・G・Rをそれぞれ独立して判定することで、複数の色成分が異常だった場合もすべて検出できる。

また、異常箇所を記録するリストは、データごとに空にする必要があるため、`for`文の内側で初期化する。

### 実行結果

```text
B: 48
G: 49
R: 49
正常

B: 50
G: 50
R: 50
正常

B: 200
G: 10
R: 10
異常
異常箇所： ['B', 'G', 'R']

B: 49
G: 48
R: 51
正常
```

B・G・Rのすべてが正常範囲から外れたデータを異常と判定できた。

また、Gだけが正常範囲から外れた場合は、異常箇所として`['G']`が記録されることも確認した。

