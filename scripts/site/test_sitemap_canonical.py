"""Regression checks for NoCloudGPT static sitemap URLs. No network required."""
from pathlib import Path
from urllib.parse import urlsplit
from html.parser import HTMLParser
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
SITE = "https://nocloudgpt.com"
MOVED_ALIASES = (
    "/models/deploy/",
    "/models/compare/",
    "/models/chatgpt-alternatives/",
)
STALE = (
    "/models/deploy/ollama-openwebui.html",
    "/models/compare/llama-vs-mistral.html",
    "/models/compare/llama-vs-deepseek.html",
    "/models/compare/llama-vs-qwen.html",
    "/models/compare/local-vs-cloud-ai.html",
)
class Head(HTMLParser):
    def __init__(self):
        super().__init__()
        self.canonical = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "link" and "canonical" in (a.get("rel") or "").lower().split():
            self.canonical.append(a.get("href"))

class SitemapCanonicalTests(unittest.TestCase):
    def setUp(self):
        self.urls = [x.text for x in ET.parse(ROOT / "sitemap.xml").findall(".//{*}loc")]

    def test_urls_are_unique_https_apex_and_resolve_to_source_files(self):
        self.assertEqual(len(self.urls), len(set(self.urls)))
        for u in self.urls:
            with self.subTest(url=u):
                parts = urlsplit(u)
                self.assertEqual((parts.scheme,parts.netloc,parts.query,parts.fragment),
                                 ("https","nocloudgpt.com","",""))
                self.assertFalse(parts.path.endswith("/index.html"))
                p = ROOT / parts.path.lstrip("/")
                if parts.path.endswith("/"):
                    p = p / "index.html"
                self.assertTrue(p.is_file(), f"missing source file for {u}")

    def test_moved_sources_remain_on_disk_and_out_of_sitemap(self):
        for path in MOVED_ALIASES:
            with self.subTest(path=path):
                self.assertNotIn(SITE + path, self.urls)
                self.assertNotIn(SITE + path + "index.html", self.urls)
                file = ROOT / path.lstrip("/") / "index.html"
                parser = Head()
                parser.feed(file.read_text(encoding="utf-8"))
                self.assertEqual(parser.canonical, [SITE + path])

    def test_stale_and_noindex_pages_not_submitted(self):
        for path in (*STALE, "/models/model/kimi-k2.5/", "/models/model/minimax-m2.5/"):
            self.assertNotIn(SITE + path, self.urls)

    def test_only_retained_canonical_pages_are_submitted(self):
        retained = ("/", "/pricing.html", "/software.html", "/services.html", "/contact.html")
        self.assertEqual(set(self.urls), {SITE + p for p in retained})
        for path in retained:
            with self.subTest(path=path):
                page = ROOT / (path.lstrip("/") or "index.html")
                parser = Head()
                parser.feed(page.read_text(encoding="utf-8"))
                self.assertEqual(parser.canonical, [SITE + path])

if __name__ == "__main__":
    unittest.main()
