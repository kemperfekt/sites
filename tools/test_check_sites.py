"""Tests for check_sites.py: the check enforcing hard rule 2 (no external requests)."""

import tempfile
import unittest
from pathlib import Path

from check_sites import check_site

DOMAIN = "example.dev"


def site_with(files: dict[str, str]) -> list[str]:
    with tempfile.TemporaryDirectory() as tmp:
        site = Path(tmp) / DOMAIN
        for name, text in files.items():
            path = site / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        return check_site(site)


def page(head: str = "", body: str = "") -> str:
    return f"<!doctype html><html><head>{head}</head><body>{body}</body></html>"


class CheckSiteTests(unittest.TestCase):
    def test_clean_site_passes(self):
        files = {
            "index.html": page(
                '<link rel="stylesheet" href="/style.css">'
                f'<link rel="canonical" href="https://{DOMAIN}/">',
                '<a href="/about/">About</a> <a href="https://github.com/">GitHub</a>',
            ),
            "about/index.html": page(),
            "style.css": "body { font-family: Local; src: url('/fonts/a.woff2'); }",
        }
        self.assertEqual(site_with(files), [])

    def test_page_hidden_by_redirect_fails(self):
        self.assertEqual(site_with({"en/projects/index.html": page()}), [])
        problems = site_with({"en/projects/klarflux/index.html": page()})
        self.assertTrue(any("hidden by the redirect" in p for p in problems))

    def test_external_script_fails(self):
        problems = site_with({"index.html": page('<script src="https://cdn.example.com/a.js"></script>')})
        self.assertTrue(any("script tag" in p for p in problems))
        self.assertTrue(any("external resource" in p for p in problems))

    def test_only_the_page_counter_is_allowed(self):
        counter = {"js/count.js": "// counter"}
        tag = '<script defer src="/js/count.js" data-website="x"></script>'
        self.assertEqual(site_with({"index.html": page(tag), **counter}), [])
        for other in ("<script>alert(1)</script>", '<script src="/js/other.js"></script>'):
            problems = site_with({"index.html": page(other), **counter})
            self.assertTrue(any("script tag" in p for p in problems))

    def test_external_font_stylesheet_fails(self):
        problems = site_with({"index.html": page('<link rel="stylesheet" href="https://fonts.example.com/css">')})
        self.assertTrue(any("external resource" in p for p in problems))

    def test_external_image_fails(self):
        problems = site_with({"index.html": page(body='<img src="//tracker.example.com/p.gif">')})
        self.assertTrue(any("external resource" in p for p in problems))

    def test_external_css_reference_fails(self):
        problems = site_with(
            {
                "index.html": page('<link rel="stylesheet" href="/style.css">'),
                "style.css": "@font-face { src: url(https://fonts.example.com/a.woff2); }",
            }
        )
        self.assertTrue(any("external CSS reference" in p for p in problems))

    def test_inline_style_fails(self):
        problems = site_with({"index.html": page(body='<p style="color:red">x</p>')})
        self.assertTrue(any("style attribute" in p for p in problems))

    def test_broken_internal_link_fails(self):
        problems = site_with({"index.html": page(body='<a href="/missing/">x</a>')})
        self.assertTrue(any("broken link" in p for p in problems))

    def test_canonical_to_other_origin_fails(self):
        problems = site_with({"index.html": page('<link rel="canonical" href="https://other.dev/">')})
        self.assertTrue(any("canonical or hreflang" in p for p in problems))


if __name__ == "__main__":
    unittest.main()
