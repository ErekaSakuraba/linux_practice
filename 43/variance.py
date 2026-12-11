import math

data_a = [48,49,50,51,52]
data_b = [30, 40, 50, 60, 70]

#平均値を求める
average = sum(data_a)/len(data_a)

#平均値との差を2乗した合計
squared_total = 0

for data in data_a:
    difference = data - average
    squared_total += difference **2

#分散
variance = squared_total/len(data_a)

#標準偏差
standard_deviation = math.sqrt(variance)

print("平均値：",average)
print("分散：",variance)
print("標準偏差：",standard_deviation)

#正常範囲を計算する
lower_limit = average - (standard_deviation *2)
upper_limit = average + (standard_deviation *2)

print("正常範囲：",lower_limit,"～",upper_limit)

new_data = [48,50,52,55,45]

for data in new_data:
    if data >= lower_limit and data <= upper_limit:
        print("正常")
    else:
        print("異常")


