"""Unit tests for Day 5 Applied Lab (R27-T044): remove_duplicates.

Expected values below are written by hand from the contract in example.py;
none is produced by calling remove_duplicates.
"""

import unittest

from example import remove_duplicates

MANDATORY = [3, 1, 3, 2, 1]

# Hand-written state after processing each prefix MANDATORY[:1] .. MANDATORY[:5].
EXPECTED_PREFIX_STATES = [
    [3],
    [3, 1],
    [3, 1],
    [3, 1, 2],
    [3, 1, 2],
]

# (input, expected result) fixtures.
FIXTURES = (
    ([3, 1, 3, 2, 1], [3, 1, 2]),
    ([], []),
    ([1, 2, 3], [1, 2, 3]),
    (["a", "a", "a", "a"], ["a"]),
    ([1, 1, 2, 2, 3, 3], [1, 2, 3]),
    (["x", "y", "x", "z", "y", "x"], ["x", "y", "z"]),
    ([[1], [2], [1]], [[1], [2]]),
    ([1, "1", 1.0, True, None, None], [1, "1", None]),
)


class TestFixtures(unittest.TestCase):
    def test_every_fixture(self):
        for items, expected in FIXTURES:
            with self.subTest(items=items):
                self.assertEqual(remove_duplicates(items), expected)

    def test_mandatory_example(self):
        self.assertEqual(remove_duplicates([3, 1, 3, 2, 1]), [3, 1, 2])

    def test_empty_list(self):
        self.assertEqual(remove_duplicates([]), [])

    def test_no_duplicates(self):
        self.assertEqual(remove_duplicates([5, 4, 6]), [5, 4, 6])

    def test_all_identical(self):
        self.assertEqual(remove_duplicates([7, 7, 7]), [7])

    def test_consecutive_duplicates(self):
        self.assertEqual(remove_duplicates([1, 1, 2, 2]), [1, 2])

    def test_non_consecutive_duplicates(self):
        self.assertEqual(remove_duplicates([1, 2, 1, 3, 2]), [1, 2, 3])

    def test_mixed_types_use_equality_semantics(self):
        # 1 == 1.0 == True, so only the first (1) is kept; '1' is a different item.
        self.assertEqual(remove_duplicates([1, 1.0, True, "1"]), [1, "1"])
        result = remove_duplicates([True, 1])
        self.assertEqual(result, [True])
        self.assertIs(result[0], True)

    def test_non_list_raises_type_error(self):
        for bad in (None, (1, 2), "abc", {1, 2}):
            with self.subTest(bad=bad):
                with self.assertRaises(TypeError):
                    remove_duplicates(bad)


class TestInputAndOutputObjects(unittest.TestCase):
    def test_original_unchanged(self):
        original = [3, 1, 3, 2, 1]
        remove_duplicates(original)
        self.assertEqual(original, [3, 1, 3, 2, 1])

    def test_returns_new_list(self):
        original = [1, 2, 3]
        result = remove_duplicates(original)
        self.assertIsNot(result, original)
        result.append(99)
        self.assertEqual(original, [1, 2, 3])

    def test_nested_input_not_modified(self):
        original = [[1], [1], [2]]
        remove_duplicates(original)
        self.assertEqual(original, [[1], [1], [2]])


class TestInvariant(unittest.TestCase):
    """For every prefix, the result is the distinct items seen so far, in first-seen order."""

    def test_prefix_states_match_hand_written_table(self):
        for k, expected in enumerate(EXPECTED_PREFIX_STATES, start=1):
            with self.subTest(prefix_length=k):
                self.assertEqual(remove_duplicates(MANDATORY[:k]), expected)

    def test_new_element_appended_once_seen_element_changes_nothing(self):
        previous = []
        for k in range(1, len(MANDATORY) + 1):
            current = remove_duplicates(MANDATORY[:k])
            element = MANDATORY[k - 1]
            with self.subTest(step=k, element=element):
                if element in MANDATORY[: k - 1]:
                    self.assertEqual(current, previous)  # seen before: no change
                else:
                    self.assertEqual(current, previous + [element])  # new: appended once
                self.assertEqual(current.count(element), 1)
            previous = current

    def test_invariant_on_other_inputs(self):
        """Independent check: keep items[i] only if it does not occur in items[:i]."""
        for items in ([5, 5, 4, 5, 6, 4], ["b", "a", "b", "c"], [[1], [2], [1], [2]]):
            for k in range(len(items) + 1):
                prefix = items[:k]
                expected = [x for i, x in enumerate(prefix) if x not in prefix[:i]]
                with self.subTest(items=items, prefix_length=k):
                    self.assertEqual(remove_duplicates(prefix), expected)

    def test_input_unchanged_through_every_prefix(self):
        items = list(MANDATORY)
        for k in range(len(items) + 1):
            remove_duplicates(items[:k])
            self.assertEqual(items, [3, 1, 3, 2, 1])


if __name__ == "__main__":
    unittest.main()
