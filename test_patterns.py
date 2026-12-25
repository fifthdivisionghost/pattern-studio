import unittest

import patterns


class PatternTests(unittest.TestCase):
    def test_pyramid_and_diamond(self):
        self.assertEqual(patterns.pyramid(3), ["  *", " ***", "*****"])
        self.assertEqual(patterns.diamond(2), [" *", "***", " *"])
        self.assertEqual(patterns.diamond(1), ["*"])

    def test_number_patterns(self):
        self.assertEqual(patterns.floyd(3), ["1", "2 3", "4 5 6"])
        self.assertEqual(patterns.pascal(4)[-1], "1 3 3 1")

    def test_shapes(self):
        self.assertEqual(patterns.hollow_rectangle(3, 4), ["****", "*  *", "****"])
        self.assertEqual(patterns.inverted_triangle(2), ["**", "*"])
        self.assertEqual(patterns.triangle(2), ["*", "**"])


if __name__ == "__main__":
    unittest.main()
