# Day 22 Applied Lab (R27-T040): Bounded HTML Extraction — Regression-Focused Lab

## What this lab shows

This lab builds on **Day 22 — Web Scraping** (`22_Day_Web_scraping/22_web_scraping.md`). The lesson fetches pages with `requests` and reads them with BeautifulSoup. Here the HTML is a **local string**, so nothing is downloaded, and only Python's standard library is used (`html.parser` and `urllib.parse`). The main point is a **regression test**: a test that proves it would notice if one important line of code were broken.

## Problem

Write `extract_links(html, base_url)` that returns the title and full URL of every link on a page:

- Relative links such as `/docs` are turned into full URLs using the base URL.
- `<a>` tags **without** an `href` attribute are skipped.

## Sample HTML fixture and base URL

Base URL: `https://example.invalid`

```html
<ul>
  <li><a href="/docs">Docs</a></li>
  <li><a name="top">Anchor without href</a></li>
  <li><a href="guide/intro.html">Guide</a></li>
  <li><a href="https://other.invalid/page">External</a></li>
</ul>
```

## Expected output

```python
[
    {"title": "Docs",     "url": "https://example.invalid/docs"},
    {"title": "Guide",    "url": "https://example.invalid/guide/intro.html"},
    {"title": "External", "url": "https://other.invalid/page"},
]
```

The `Anchor without href` link is not in the result.

## How it works

- `HTMLParser` reads the HTML and calls `handle_starttag`, `handle_data` and `handle_endtag` as it meets tags and text.
- When an `<a>` tag starts, we look up its `href`. If there is one, we start a new record with the full URL; the text inside the tag becomes the title (extra whitespace is collapsed).
- `urljoin(base_url, href)` does the URL resolution:
  - `urljoin("https://example.invalid", "/docs")` gives `https://example.invalid/docs` (a path starting with `/` is attached to the site's origin).
  - `urljoin("https://example.invalid", "guide/intro.html")` gives `https://example.invalid/guide/intro.html`.
  - An already complete URL such as `https://other.invalid/page` is kept as it is.

## Why links without `href` are skipped

An `<a name="top">` tag is an anchor, not a link: it points nowhere. Without an `href` there is no URL to record. If we did not skip it, `urljoin` would quietly turn the missing address into the base URL itself, producing a wrong record.

## Why no network request is needed

Everything the function needs, the HTML text and the base URL, is passed in as plain strings. Resolving a URL is just text work; it never contacts the server. (The address `example.invalid` cannot be visited at all, which is why it is used for examples.) A test checks that no socket connection or hostname lookup happens.

## The regression experiment (mutant)

The **decisive condition** is this line in `example.py`:

```python
if href is not None:  # DECISIVE CONDITION
```

A **mutant** is a copy of the code with one deliberate, tiny bug. Here it replaces that line with:

```python
if True:
```

Now anchors without an `href` are no longer skipped. They get a record whose URL is wrongly the base URL.

The focused test `test_links_without_href_are_skipped` expects `[{"title": "Docs", ...}]` for `<a name="top">Top</a><a href="/docs">Docs</a>`, and `[]` for a page with only a no-`href` anchor.

- **On the correct code** the test passes.
- **On the mutant** the test fails: the result contains an extra `{"title": "Top", "url": "https://example.invalid"}` record.

The test file also contains `test_mutant_is_caught`, which makes the mutation in memory (it never edits `example.py`) and checks that the mutant gives the wrong answer, so the experiment is repeated on every test run. The real mutation run (on a temporary copy, with results) was recorded in the local verification notes.

## Run the example

```bash
python3 22_Day_Web_scraping/applied-labs/r27-t040/example.py
```

## Run the tests

```bash
python3 -m unittest discover -s 22_Day_Web_scraping/applied-labs/r27-t040 -p "test_*.py"
```

The command exits with a nonzero status if any assertion fails. No third-party packages are needed.
