"""Day 22 Applied Lab (R27-T040): Bounded HTML Extraction — Regression-Focused Lab.

Standard library only. The HTML is a local string: no network request is made.
"""

from html.parser import HTMLParser
from urllib.parse import urljoin

BASE_URL = "https://example.invalid"

FIXTURE_HTML = """\
<ul>
  <li><a href="/docs">Docs</a></li>
  <li><a name="top">Anchor without href</a></li>
  <li><a href="guide/intro.html">Guide</a></li>
  <li><a href="https://other.invalid/page">External</a></li>
</ul>
"""


class _LinkParser(HTMLParser):
    """Collects {"title", "url"} records for every <a> tag that has an href."""

    def __init__(self, base_url):
        super().__init__()
        self.base_url = base_url
        self.links = []
        self._current = None  # the link being read, or None when outside a usable <a>

    def handle_starttag(self, tag, attrs):
        if tag != "a":
            return
        href = dict(attrs).get("href")
        if href is not None:  # DECISIVE CONDITION: only anchors with an href become records
            self._current = {"title": "", "url": urljoin(self.base_url, href)}

    def handle_data(self, data):
        if self._current is not None:
            self._current["title"] += data

    def handle_endtag(self, tag):
        if tag == "a" and self._current is not None:
            self._current["title"] = " ".join(self._current["title"].split())
            self.links.append(self._current)
            self._current = None


def extract_links(html, base_url):
    """Return a list of ``{"title": ..., "url": ...}`` dictionaries, in page order.

    - ``html`` is a string and ``base_url`` is the page's address.
    - Relative links are resolved with ``urllib.parse.urljoin``; absolute links are kept.
    - ``<a>`` tags without an ``href`` attribute are skipped.
    - Extra whitespace in the link text is collapsed to single spaces.
    - Empty HTML returns ``[]``. Nothing is downloaded.
    """
    parser = _LinkParser(base_url)
    parser.feed(html)
    parser.close()
    return parser.links


if __name__ == "__main__":
    print(f"Base URL: {BASE_URL}")
    print("HTML fixture:")
    print(FIXTURE_HTML)
    print("Extracted links:")
    for record in extract_links(FIXTURE_HTML, BASE_URL):
        print(f"  {record['title']!r} -> {record['url']}")
