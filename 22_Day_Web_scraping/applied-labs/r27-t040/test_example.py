"""Unit tests for Day 22 Applied Lab (R27-T040): extract_links.

Expected values are written by hand. The regression focus is
test_links_without_href_are_skipped, which fails if the decisive condition in
example.py (``if href is not None:``) is mutated.
"""

import socket
import unittest
from pathlib import Path
from unittest import mock

import example
from example import BASE_URL, FIXTURE_HTML, extract_links

EXPECTED_FIXTURE_LINKS = [
    {"title": "Docs", "url": "https://example.invalid/docs"},
    {"title": "Guide", "url": "https://example.invalid/guide/intro.html"},
    {"title": "External", "url": "https://other.invalid/page"},
]

DECISIVE_LINE = "if href is not None:"


class TestExtractLinks(unittest.TestCase):
    def test_mandatory_docs_link(self):
        html = '<a href="/docs">Docs</a>'
        self.assertEqual(
            extract_links(html, "https://example.invalid"),
            [{"title": "Docs", "url": "https://example.invalid/docs"}],
        )

    def test_docs_resolves_to_origin_plus_path(self):
        result = extract_links('<a href="/docs">Docs</a>', "https://example.invalid")
        self.assertEqual(result[0]["url"], "https://example.invalid/docs")

    def test_exact_local_fixture(self):
        self.assertEqual(extract_links(FIXTURE_HTML, BASE_URL), EXPECTED_FIXTURE_LINKS)

    def test_multiple_links_in_page_order(self):
        html = '<a href="/a">A</a> text <a href="/b">B</a>'
        self.assertEqual(
            extract_links(html, "https://example.invalid"),
            [
                {"title": "A", "url": "https://example.invalid/a"},
                {"title": "B", "url": "https://example.invalid/b"},
            ],
        )

    def test_title_text_preserved_and_whitespace_collapsed(self):
        html = '<a href="/x">  Read\n   <b>the</b>  docs </a>'
        self.assertEqual(
            extract_links(html, "https://example.invalid")[0]["title"], "Read the docs"
        )

    def test_empty_html_returns_empty_list(self):
        self.assertEqual(extract_links("", BASE_URL), [])
        self.assertEqual(extract_links("<p>no links</p>", BASE_URL), [])

    def test_empty_href_is_still_a_link(self):
        self.assertEqual(
            extract_links('<a href="">Home</a>', "https://example.invalid"),
            [{"title": "Home", "url": "https://example.invalid"}],
        )

    def test_no_network_requests(self):
        with mock.patch.object(socket.socket, "connect") as connect, mock.patch.object(
            socket, "getaddrinfo"
        ) as getaddrinfo:
            extract_links(FIXTURE_HTML, BASE_URL)
        connect.assert_not_called()
        getaddrinfo.assert_not_called()


class TestRegressionNoHref(unittest.TestCase):
    """Focused regression test for the decisive 'skip links without href' condition."""

    def test_links_without_href_are_skipped(self):
        html = '<a name="top">Top</a><a href="/docs">Docs</a>'
        self.assertEqual(
            extract_links(html, "https://example.invalid"),
            [{"title": "Docs", "url": "https://example.invalid/docs"}],
        )
        self.assertEqual(extract_links('<a name="x">Only anchor</a>', BASE_URL), [])

    def test_mutant_is_caught(self):
        """Mutate the decisive line in memory and show the focused check fails on it."""
        source = Path(example.__file__).read_text(encoding="utf-8")
        self.assertEqual(source.count(DECISIVE_LINE), 1)

        mutant_namespace = {}
        exec(compile(source.replace(DECISIVE_LINE, "if True:"), "<mutant>", "exec"), mutant_namespace)
        mutant_result = mutant_namespace["extract_links"]('<a name="x">Only anchor</a>', BASE_URL)

        # Correct code returns []; the mutant wrongly keeps the link without href.
        self.assertNotEqual(mutant_result, [])
        self.assertEqual(mutant_result, [{"title": "Only anchor", "url": BASE_URL}])


if __name__ == "__main__":
    unittest.main()
