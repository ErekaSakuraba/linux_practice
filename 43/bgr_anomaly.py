import math

from matplotlib.image import resample

normal_data =[
    [48,48,48],
    [50,49,48],
    [47,48,49],
    [51,50,48],
    [49,50,51]
]

#BGRそれぞれの合計値
blue_total = 0
green_total = 0
red_total = 0

#合計値を計算する
for data in normal_data:
    blue_total += data[0]
    green_total += data[1]
    red_total += data[2]

#平均値を計算する
data_count = len(normal_data)

blue_average = blue_total/data_count
green_average = green_total/data_count
red_average = red_total/data_count

print("B平均値：",blue_average)
print("G平均値：",green_average)
print("R平均値：",red_average)

# 平均値との差を2乗した合計
blue_squared_total = 0
green_squared_total = 0
red_squared_total = 0

for data in normal_data:
    blue_difference = data[0] - blue_average
    green_difference = data[1] - green_average
    red_difference = data[2] - red_average

    blue_squared_total += blue_difference ** 2
    green_squared_total += green_difference ** 2
    red_squared_total += red_difference ** 2

#分散
blue_variance = blue_squared_total/len(normal_data)
green_variance = green_squared_total/len(normal_data)
red_variance = red_squared_total/len(normal_data)


#標準偏差
blue_standard_deviation = math.sqrt(blue_variance)
green_standard_deviation = math.sqrt(green_variance)
red_standard_deviation = math.sqrt(red_variance)

print("B分散：", blue_variance)
print("G分散：", green_variance)
print("R分散：", red_variance)

print("B標準偏差：", blue_standard_deviation)
print("G標準偏差：", green_standard_deviation)
print("R標準偏差：", red_standard_deviation)

#正常範囲を計算する
blue_lower_limit = blue_average - (blue_standard_deviation *2)
green_lower_limit = green_average - (green_standard_deviation *2)
red_lower_limit = red_average - (red_standard_deviation *2)

blue_upper_limit = blue_average + (blue_standard_deviation *2)
green_upper_limit = green_average + (green_standard_deviation *2)
red_upper_limit = red_average + (red_standard_deviation *2)

print("B正常範囲：",blue_lower_limit,"～",blue_upper_limit)
print("G正常範囲：",green_lower_limit,"～",green_upper_limit)
print("R正常範囲：",red_lower_limit,"～",red_upper_limit)

new_data = [
    [48, 49, 49],
    [50, 50, 50],
    [200, 10, 10],
    [49, 48, 51]
]

for data in new_data:
    print("B:",data[0])
    print("G:",data[1])
    print("R:",data[2])

    abnormal_channels = []

    if data[0] < blue_lower_limit or data[0] > blue_upper_limit:
        abnormal_channels.append("B")
    if data[1] < green_lower_limit or data[1] > green_upper_limit:
        abnormal_channels.append("G")
    if data[2] < red_lower_limit or data[2] > red_upper_limit:
        abnormal_channels.append("R")

    if abnormal_channels:
        print("異常")
        print("異常箇所：",abnormal_channels)
    else:
        print("正常")
