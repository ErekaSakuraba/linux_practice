import re

from anomaly import detect_anomaly

blue_range = (46, 52)
green_range = (47, 51)
red_range = (46, 52)

result = detect_anomaly(
    [49,60,49],
    blue_range,
    green_range,
    red_range
)

print(result)