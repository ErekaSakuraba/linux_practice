def detect_anomaly(data, blue_range, green_range, red_range):

    abnormal_channels = []

    if data[0] < blue_range[0] or data[0] > blue_range[1]:
        abnormal_channels.append("B")

    if data[1] < green_range[0] or data[1] > green_range[1]:
        abnormal_channels.append("G")

    if data[2] < red_range[0] or data[2] > red_range[1]:
        abnormal_channels.append("R")

    return abnormal_channels