"""Unit tests for Day 6 Applied Lab (R27-T042): translate_points."""

import unittest

from example import translate_points


class TestTranslatePoints(unittest.TestCase):
    """Test suite covering normal, boundary, immutability, and invalid-input cases."""

    def test_issue_example(self):
        """Verify the exact example specified in GitHub Issue #16."""
        points = ((1, 2), (3, 4))
        result = translate_points(points, 2, -1)
        self.assertEqual(result, ((3, 1), (5, 3)))
        self.assertIsInstance(result, tuple)
        self.assertTrue(all(isinstance(p, tuple) for p in result))

    def test_original_input_unchanged(self):
        """Ensure the original tuple and its inner tuples remain unchanged."""
        original = ((1, 2), (3, 4))
        snapshot = tuple(original)
        result = translate_points(original, 5, -3)
        self.assertEqual(original, snapshot)
        self.assertIsNot(result, original)

    def test_positive_translation(self):
        """Translate points by positive dx and dy."""
        points = ((0, 0), (10, 20))
        self.assertEqual(translate_points(points, 3, 4), ((3, 4), (13, 24)))

    def test_negative_translation(self):
        """Translate points by negative dx and dy, including float values."""
        points = ((1, 2), (-3, -4))
        self.assertEqual(translate_points(points, -2, -5), ((-1, -3), (-5, -9)))
        self.assertEqual(translate_points(((1.5, 2.5),), -0.5, -1.5), ((1.0, 1.0),))

    def test_zero_translation_boundary(self):
        """Translating by (0, 0) returns a new tuple with equal coordinates."""
        points = ((4, -7),)
        result = translate_points(points, 0, 0)
        self.assertEqual(result, ((4, -7),))
        self.assertIsNot(result, points)

    def test_empty_tuple_boundary(self):
        """Empty tuple input () returns an empty tuple ()."""
        self.assertEqual(translate_points((), 2, -1), ())
        self.assertEqual(translate_points(tuple(), 0, 0), ())

    def test_invalid_points_container(self):
        """Non-tuple points container raises TypeError."""
        for bad_points in ([(1, 2)], None, "12", {(1, 2)}, 123):
            with self.subTest(bad_points=bad_points):
                with self.assertRaises(TypeError):
                    translate_points(bad_points, 1, 1)

    def test_invalid_point_element_type_and_arity(self):
        """Non-tuple point elements raise TypeError; wrong-length tuples raise ValueError."""
        with self.assertRaises(TypeError):
            translate_points(([1, 2],), 1, 1)
        for bad_arity in (((),), ((1,),), ((1, 2, 3),)):
            with self.subTest(bad_arity=bad_arity):
                with self.assertRaises(ValueError):
                    translate_points(bad_arity, 1, 1)

    def test_invalid_coordinate_and_offset_types(self):
        """Non-numeric or boolean coordinates/offsets raise TypeError."""
        with self.assertRaises(TypeError):
            translate_points(((1, 2),), True, 1)
        with self.assertRaises(TypeError):
            translate_points(((1, 2),), 1, "2")
        with self.assertRaises(TypeError):
            translate_points(((1, False),), 1, 1)
        with self.assertRaises(TypeError):
            translate_points((("1", 2),), 1, 1)

    def test_non_finite_numbers(self):
        """NaN or infinite coordinates/offsets raise ValueError."""
        for non_finite in (float("nan"), float("inf"), float("-inf")):
            with self.subTest(non_finite=non_finite):
                with self.assertRaises(ValueError):
                    translate_points(((1, 2),), non_finite, 0)
                with self.assertRaises(ValueError):
                    translate_points(((1, non_finite),), 0, 0)


if __name__ == "__main__":
    unittest.main()
