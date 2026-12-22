"""Offline regression test for local HTML links and fragments."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import unittest

ROOT = Path(__file__).resolve().parents[1]

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links = set(), []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        for name in ("href", "src"):
            if attrs.get(name):
                self.links.append(attrs[name])

class SiteTests(unittest.TestCase):
    def test_internal_links_and_fragments(self):
        pages = {}
        for file in ROOT.glob("*.html"):
            page = Page()
            page.feed(file.read_text(encoding="utf-8"))
            pages[file.name] = page
        self.assertIn("index.html", pages)
        self.assertGreaterEqual(len(pages), 7)
        for name, page in pages.items():
            for link in page.links:
                with self.subTest(page=name, link=link):
                    url = urlsplit(link)
                    if url.scheme or url.netloc:
                        continue
                    path = unquote(url.path) or name
                    self.assertTrue((ROOT / path).exists(), f"Missing local resource: {path}")
                    if url.fragment and path in pages:
                        self.assertIn(unquote(url.fragment), pages[path].ids)

if __name__ == "__main__":
    unittest.main()
