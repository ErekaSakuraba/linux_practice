# AIによる衣服領域の抽出と色分析

## 1. 取り組みの目的

これまで開発してきたFashion Color Advisorでは、画像内の指定した範囲から平均色を取得し、HSVの値をもとに色を判定していた。

しかし、画像全体や指定範囲の平均色を使用すると、服以外の背景・顔・髪などの色も分析結果に影響する可能性がある。

そこで、AIを活用して画像内の衣服だけを抽出し、衣服部分の色を分析する仕組みを試すことにした。

今回の目標は、人物画像からトップスとボトムスをそれぞれ認識し、衣服部分だけの平均色を取得することである。

## 2. 使用したライブラリ・モデル

今回使用した主なライブラリは以下の通り。

| ライブラリ・モデル | 用途 |
|---|---|
| FASHN Human Parser | 人物画像から服や身体の領域を認識する |
| OpenCV | 画像の読み込み・表示・色変換 |
| NumPy | 画像データの加工・平均値の計算 |

### 2.1 FASHN Human Parserのインストール

ターミナルで以下のコマンドを実行した。

```bash
py -m pip install fashn-human-parser
```

インストール後、以下のコードでライブラリを読み込めることを確認した。

```python
from fashn_human_parser import FashnHumanParser

print("FASHN Human Parserの読み込み完了")
```

### 2.2 AIモデルの読み込み確認

```python
from fashn_human_parser import FashnHumanParser

# AIモデルを読み込む
parser = FashnHumanParser()

print("FASHN Human Parserの読み込み成功！")
print("AIモデルの準備ができました！")
```

実行結果：

```text
FASHN Human Parserの読み込み成功！
AIモデルの準備ができました！
```

AIモデルを正常に読み込めることを確認した。

## 3. 人物画像の解析

まず、画像をAIモデルに渡して解析し、どのような領域が検出されるか確認した。

### 3.1 解析コード

```python
from fashn_human_parser import FashnHumanParser
import numpy as np

# AIモデルを読み込む
parser = FashnHumanParser()

# 画像を指定
image_path = "dataset/clothes/white/white_3.jpg"

# AIで画像を解析
segmentation = parser.predict(image_path)

print("解析完了！")
print("画像サイズ：", segmentation.shape)
print("検出されたクラスID：", np.unique(segmentation))
```

### 3.2 実行結果

```text
解析完了！
画像サイズ： (600, 500)
検出されたクラスID： [ 0  1  2  3  6 12 13 16 17]
```

解析結果として、600×500の領域情報が取得できた。

`segmentation`には、画像の各ピクセルがどの領域に属するかを示すクラスIDが格納されている。

### 3.3 クラスIDを名前で表示

数字だけでは何を認識したのかわかりにくいため、クラスIDを領域名に変換して表示した。

```python
from fashn_human_parser import FashnHumanParser, IDS_TO_LABELS
import numpy as np

# AIモデルを読み込む
parser = FashnHumanParser()

# 画像を指定
image_path = "dataset/clothes/white/white_3.jpg"

# AIで画像を解析
segmentation = parser.predict(image_path)

print("解析完了！")
print("画像サイズ：", segmentation.shape)

print("検出された領域：")

for class_id in np.unique(segmentation):
    print(class_id, IDS_TO_LABELS[class_id])
```

実行結果：

```text
解析完了！
画像サイズ： (600, 500)
検出された領域：
0 background
1 face
2 hair
3 top
6 pants
12 arms
13 hands
16 torso
17 jewelry
```

今回の画像では、顔・腕・髪などに加えて、トップスとボトムスも認識できていることが分かった。

今回使用したモデルのクラスIDでは、以下の2つを衣服の抽出対象とした。

| クラスID | 領域名 | 用途 |
|---:|---|---|
| 3 | top | トップス |
| 6 | pants | ボトムス |

### 4.1 トップスの抽出コード

```python
# トップスの部分だけを抽出
top_mask = segmentation == 3

# もとがぞうを読み込む
import cv2

image = cv2.imread(image_path)

# トップス以外を黒くする
top_image = np.zeros_like(image)
top_image[top_mask] = image[top_mask]

# 結果を表示
cv2.imshow("Top only", top_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
```

### 4.2 処理の内容

- `segmentation == 3`：トップスに該当するピクセルをTrue、それ以外をFalseにする。
- `np.zeros_like(image)`：元画像と同じサイズの黒画像を作成する。
- `top_image[top_mask] = image[top_mask]`：トップスに該当する部分だけ、元画像の色を残す。

この処理によって、AIが認識したトップス部分だけを残した画像を作成できた。

## 5. トップスの平均色を取得

抽出したトップス部分だけを対象に、平均BGRを計算した。

### 5.1 平均BGRの取得コード

```python
# トップス部分だけの平均色を計算
average_color = np.mean(image[top_mask], axis=0)

print("トップスの平均BGR：", average_color)
```

実行結果：

```text
トップスの平均BGR：
[206.57149341 205.82248631 207.07399499]
```

BGRは、青・緑・赤の順番で色を表す。

今回の結果は3つの値がほぼ同じであり、色味が少ない明るい色であることが分かった。

### 5.2 HSVへの変換

既存の色分析処理ではHSVを使用しているため、今回取得した平均BGRもHSVに変換した。

```python
# 平均BGRを整数に変換
average_bgr = np.uint8([[average_color]])

# BGRからHSVに変換
average_hsv = cv2.cvtColor(
    average_bgr,
    cv2.COLOR_BGR2HSV
)

print("トップスの平均HSV：", average_hsv[0][0])
```

実行結果：

```text
トップスの平均HSV：
[165   2 207]
```

HSVは以下の3つの成分で構成される。

| 成分 | 値 | 意味 |
|---|---:|---|
| H | 165 | 色相 |
| S | 2 | 彩度 |
| V | 207 | 明度 |

今回のS（彩度）は2と非常に低く、色味がほとんどないことが分かった。

## 6. ボトムス部分の抽出

トップスだけでなく、ボトムスについても同じ方法で抽出できるようにした。

今回使用したモデルでは、パンツのクラスIDが6だったため、変数名はアプリ内でわかりやすいように`bottoms`とした。

### 6.1 ボトムスの抽出・平均色取得コード

```python
# ボトムスの部分だけを抽出
bottoms_mask = segmentation == 6

# ボトムスの平均色を計算
bottoms_average_color = np.mean(
    image[bottoms_mask],
    axis=0
)

print("ボトムスの平均BGR：", bottoms_average_color)

# ボトムスだけの画像を作成
bottoms_image = np.zeros_like(image)
bottoms_image[bottoms_mask] = image[bottoms_mask]

# 画像を表示
cv2.imshow("Bottoms only", bottoms_image)
```

### 6.2 実行結果

```text
ボトムスの平均BGR：
[103.68685666 111.97720119 120.02790302]
```

ボトムスについても、AIが認識した領域だけを取り出し、平均BGRを計算できた。

また、トップスと同じように画像として表示し、衣服部分だけが切り抜かれていることを確認した。

## 7. 今回の実装結果

今回の取り組みでは、FASHN Human Parserを利用して、人物画像からトップスとボトムスをそれぞれ抽出できることを確認した。

また、抽出した領域だけを対象に平均BGRを取得し、トップスについてはHSVへの変換も実施できた。

これにより、画像全体の色を分析するのではなく、衣服部分だけに限定して色を分析する仕組みの基礎を作ることができた。

### 今回確認できた処理の流れ

```text
人物画像を読み込む
       ↓
AIモデルで画像を解析
       ↓
トップス・ボトムスの領域を特定
       ↓
衣服部分だけを抽出
       ↓
それぞれの平均BGRを取得
       ↓
HSV・Labなどの特徴量に変換
       ↓
機械学習による色分類へ
```

## 8. 今後の課題・実装予定

今回の処理は動作確認用のプログラムとして作成したため、今後は既存のFashion Color Advisorに組み込めるように整理していく。

今後の実装予定は以下のとおり。

1. トップス・ボトムスの抽出処理を関数化する。
2. それぞれの衣服からBGR・HSV・Labの特徴量を取得する。
3. 衣服部分だけを使用して機械学習モデルの学習データを作り直す。
4. 学習済みモデルを使って衣服の色を分類する。
5. GUIにトップスとボトムスの分析結果を表示する。

なお、現在の機械学習モデルは画像全体から取得した特徴量で学習しているため、衣服部分だけを使った特徴量に変更する場合は、学習データの作成からやり直す必要がある。

また、今回のFASHN Human Parserは人物が着用している衣服の領域抽出に使用しているため、平置きの商品写真などについては、別の方法も検討する必要がある。