import unittest
from unittest import result
from anomaly import detect_anomaly

class TestAnomaly(unittest.TestCase):

    blue_range = (46, 52)
    green_range = (47, 51)
    red_range = (46, 52)

    def test_normal(self):
        result = detect_anomaly(
            [48, 49, 49],
            self.blue_range,
            self.green_range,
            self.red_range
        )
        self.assertEqual(result, [])

    def test_green_abnormal(self):
        result = detect_anomaly(
            [49, 60, 49],
            self.blue_range,
            self.green_range,
            self.red_range
        )
        self.assertEqual(result, ["G"])

    def test_all_abnormal(self):
        result = detect_anomaly(
            [200, 10, 10],
            self.blue_range,
            self.green_range,
            self.red_range
        )
        self.assertEqual(result, ["B", "G", "R"])

    def test_blue_abnormal(self):
        result = detect_anomaly(
            [200, 49, 49],
            self.blue_range,
            self.green_range,
            self.red_range
        )
        self.assertEqual(result, ["B"])

    def test_blue_lower_limit(self):
        # Bが下限値ちょうど
        result = detect_anomaly(
            [46, 49, 49],
            self.blue_range,
            self.green_range,
            self.red_range
        )
        self.assertEqual(result, [])

    def test_blue_upper_limit(self):
        # Bが上限値ちょうど
        result = detect_anomaly(
            [52, 49, 49],
            self.blue_range,
            self.green_range,
            self.red_range
        )
        self.assertEqual(result, [])

    def test_green_lower_limit(self):
        # Gが下限値ちょうど
        result = detect_anomaly(
            [49, 47, 49],
            self.blue_range,
            self.green_range,
            self.red_range
        )
        self.assertEqual(result, [])

    def test_green_upper_limit(self):
        # Gが上限値ちょうど
        result = detect_anomaly(
            [49, 51, 49],
            self.blue_range,
            self.green_range,
            self.red_range
        )
        self.assertEqual(result, [])

    def test_red_lower_limit(self):
        # Rが下限値ちょうど
        result = detect_anomaly(
            [49, 49, 46],
            self.blue_range,
            self.green_range,
            self.red_range
        )
        self.assertEqual(result, [])

    def test_red_upper_limit(self):
        # Rが上限値ちょうど
        result = detect_anomaly(
            [49, 49, 52],
            self.blue_range,
            self.green_range,
            self.red_range
        )
        self.assertEqual(result, [])

    def test_blue_below_limit(self):
        #B下限値未満
        result = detect_anomaly(
            [45, 49, 49],
            self.blue_range,
            self.green_range,
            self.red_range
        )
        self.assertEqual(result, ["B"])

    def test_blue_above_limit(self):
        #B上限値超過
        result = detect_anomaly(
            [53, 49, 49],
            self.blue_range,
            self.green_range,
            self.red_range
        )
        self.assertEqual(result, ["B"])

    def test_green_below_limit(self):
        #G下限値未満
        result = detect_anomaly(
            [49, 46, 49],
            self.blue_range,
            self.green_range,
            self.red_range
        )
        self.assertEqual(result, ["G"])

    def test_green_above_limit(self):
        #G上限値超過
        result = detect_anomaly(
            [49, 52, 49],
            self.blue_range,
            self.green_range,
            self.red_range
        )
        self.assertEqual(result, ["G"])

    def test_red_below_limit(self):
        #R下限値未満
        result = detect_anomaly(
            [49, 49, 45],
            self.blue_range,
            self.green_range,
            self.red_range
        )
        self.assertEqual(result, ["R"])

    def test_red_above_limit(self):
        #R上限値超過
        result = detect_anomaly(
            [49, 49, 53],
            self.blue_range,
            self.green_range,
            self.red_range
        )
        self.assertEqual(result, ["R"])

    def test_blue_green_abnormal(self):
        #BGチャンネル異常
        result = detect_anomaly(
            [200, 10, 49],
            self.blue_range,
            self.green_range,
            self.red_range
        )
        self.assertEqual(result, ["B", "G"])

    def test_green_red_abnormal(self):
        #GRチャンネル異常
        result = detect_anomaly(
            [49, 10, 10],
            self.blue_range,
            self.green_range,
            self.red_range
        )
        self.assertEqual(result, ["G", "R"])


if __name__ == "__main__":
    unittest.main()