"""Tests for check_addresses.py with a simulated server."""

import tempfile
import unittest
from pathlib import Path

from check_addresses import MOVED, check, pages, read_moved

HOST = "example.dev"
INDEX = f"<sitemapindex><loc>https://{HOST}/de/sitemap.xml</loc></sitemapindex>"
SITE = {
    "/sitemap.xml": (200, "", INDEX),
    "/de/sitemap.xml": (200, "", f"<urlset><loc>https://{HOST}/de/a/</loc></urlset>"),
    "/de/a/": (200, "", ""),
    "/de/old/": (301, "/de/a/", ""),
}


def run(changes=None, moved=(), before=()):
    site = {**SITE, **(changes or {})}
    return check(lambda path: site.get(path, (404, "", "")), HOST, list(moved), list(before))


class CheckAddressesTests(unittest.TestCase):
    def test_sound_site_passes(self):
        self.assertEqual(run(moved=[("/de/old/", "/de/a/")], before=["/de/a/", "/de/old/"]), [])

    def test_removed_page_without_redirect_fails(self):
        self.assertIn("/de/gone/ is gone (404)", run(before=["/de/gone/"])[0])

    def test_page_removed_on_purpose(self):
        self.assertEqual(run(moved=[("/de/gone/", "-")], before=["/de/gone/"]), [])
        self.assertIn("expected 404", run(moved=[("/de/a/", "-")])[0])

    def test_temporary_redirect_is_not_enough(self):
        temporary = {"/de/old/": (302, "/de/a/", "")}
        self.assertEqual(len(run(temporary, moved=[("/de/old/", "/de/a/")])), 1)
        self.assertEqual(len(run(temporary, before=["/de/old/"])), 1)

    def test_redirect_chain_fails(self):
        chain = {"/de/older/": (301, "/de/old/", "")}
        self.assertEqual(len(run(chain, moved=[("/de/older/", "/de/old/")])), 1)
        self.assertEqual(len(run(chain, before=["/de/older/"])), 1)

    def test_wrong_target_fails(self):
        self.assertIn("expected 301 /de/b/", run(moved=[("/de/old/", "/de/b/")])[0])

    def test_sitemap_must_list_working_addresses(self):
        self.assertEqual(run({"/de/a/": (302, "/x/", "")}), ["sitemap address /de/a/: 302, expected 200"])
        self.assertEqual(len(run({"/sitemap.xml": (404, "", "")})), 1)

    def test_pages_of_a_build(self):
        with tempfile.TemporaryDirectory() as tmp:
            for name in ("index.html", "de/a/index.html"):
                path = Path(tmp) / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.touch()
            self.assertEqual(pages(Path(tmp)), ["/", "/de/a/"])

    def test_list_of_moved_addresses_is_well_formed(self):
        moved = read_moved(MOVED.read_text("utf-8"))
        old = [path for path, _ in moved]
        self.assertEqual(len(old), len(set(old)))
        paths = [path for pair in moved for path in pair if path != "-"]
        self.assertTrue(all(path.startswith("/") and path.endswith("/") for path in paths))


if __name__ == "__main__":
    unittest.main()
