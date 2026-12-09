#正常データ
normal_data = [
    [48,48,49],
    [50,49,48],
    [47,48,49],
    [51,50,48],
    [49,50,51]
]

#判定対象のデータ
new_data = [
    [50,48,49],
    [200,10,10],
    [48,51,50]
]

#BGRそれぞれの合計値
blue_total = 0
green_total = 0
red_total = 0

#データを1件ずつ取り出す
for data in normal_data:
    blue_total += data[0]
    green_total += data[1]
    red_total += data[2]

#平均値を計算する
data_count = len(normal_data)

blue_average = blue_total/data_count
green_average = green_total/data_count
red_average = red_total/data_count

print("Bの平均値：",blue_average)
print("Gの平均値：",green_average)
print("Rの平均値：",red_average)

for data in new_data:
    #BGRそれぞれの差を計算
    blue_difference = abs(data[0] - blue_average)
    green_difference = abs(data[1] - green_average)
    red_difference = abs(data[2]- red_average)

    #異常判定
    if blue_difference >= 30 or green_difference >= 30 or red_difference >= 30:
        print("異常")
    else:
        print("正常")

