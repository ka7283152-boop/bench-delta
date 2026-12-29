import unittest
from delta import compare


class Tests(unittest.TestCase):
    def test_threshold(self):
        for value, expected in [(105, False), (106, True), (80, False)]:
            self.assertEqual(compare({"a": [100]}, {"a": [value]}, 5)[0][-1], expected)

    def test_outlier(self):
        self.assertEqual(compare({"x": [1, 1, 99]}, {"x": [1]}, 0)[0][3], 0)

    def test_missing(self):
        with self.assertRaises(ValueError):
            compare({"x": [1]}, {"y": [1]}, 0)

    def test_invalid(self):
        for value in [[], [True], [0], [-1], [float("nan")], "slow"]:
            with self.assertRaises(ValueError):
                compare({"x": value}, {"x": [1]}, 0)
