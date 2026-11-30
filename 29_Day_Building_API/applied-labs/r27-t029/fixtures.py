"""Inputs and expected word counts for the mini-package regression lab."""

EXPECTED_COUNTS = (
    ("a b a", 3),
    ("", 0),
    (" \t\n", 0),
    ("single", 1),
    (" leading\tmiddle\ntrailing ", 3),
)
