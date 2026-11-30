import unittest

from example import (
    DEFAULTS,
    UnknownOptionError,
    merge_options,
    merge_options_original,
    reject_unknown_keys,
)

IMPLEMENTATIONS = (merge_options_original, merge_options)


class MergeContractTests(unittest.TestCase):
    """Same fixture is run against the original and the refactored version."""

    def test_override_limit(self):
        for merge in IMPLEMENTATIONS:
            with self.subTest(merge=merge.__name__):
                self.assertEqual(merge(DEFAULTS, limit=3), {"limit": 3, "reverse": False})

    def test_no_overrides_returns_defaults(self):
        for merge in IMPLEMENTATIONS:
            with self.subTest(merge=merge.__name__):
                self.assertEqual(merge(DEFAULTS), {"limit": 10, "reverse": False})

    def test_override_both_keys(self):
        for merge in IMPLEMENTATIONS:
            with self.subTest(merge=merge.__name__):
                self.assertEqual(merge(DEFAULTS, limit=1, reverse=True), {"limit": 1, "reverse": True})

    def test_unknown_key_limt_rejected(self):
        for merge in IMPLEMENTATIONS:
            with self.subTest(merge=merge.__name__):
                with self.assertRaises(UnknownOptionError):
                    merge(DEFAULTS, limt=3)

    def test_defaults_not_mutated(self):
        for merge in IMPLEMENTATIONS:
            before = dict(DEFAULTS)
            merge(DEFAULTS, limit=99)
            self.assertEqual(DEFAULTS, before)


class ExtractedResponsibilityTests(unittest.TestCase):
    def test_reject_unknown_keys_accepts_allowed(self):
        self.assertIsNone(reject_unknown_keys({"limit": 3}, {"limit", "reverse"}))

    def test_reject_unknown_keys_names_the_bad_key(self):
        with self.assertRaises(UnknownOptionError) as ctx:
            reject_unknown_keys({"limt": 3}, {"limit", "reverse"})
        self.assertEqual(ctx.exception.args[0], "limt")


if __name__ == "__main__":
    unittest.main()
