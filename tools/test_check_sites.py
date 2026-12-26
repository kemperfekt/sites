"""Tests for check_sites.py: hard rule 2 (no external requests) and signals for search engines."""

import tempfile
import unittest
from pathlib import Path

from check_sites import check_invitation, check_search, check_search_texts, check_site

DOMAIN = "example.dev"


def site_with(files: dict[str, str], check=check_site) -> list[str]:
    with tempfile.TemporaryDirectory() as tmp:
        site = Path(tmp) / DOMAIN
        for name, text in files.items():
            path = site / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        return check(site)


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

    def test_link_to_a_passage_needs_a_visible_one(self):
        tabs = (
            '<section class="pane" id="overview"><div id="example"><section id="inner"></section></div></section>'
            '<section class="pane" id="performance"><h2 id="goals">x</h2></section><p id="after">x</p>'
        )
        for passage in ("overview", "example", "inner", "performance", "after"):
            files = {"app/index.html": page(body=tabs), "index.html": page(body=f'<a href="/app/#{passage}">x</a>')}
            self.assertEqual(site_with(files), [], passage)
        files["index.html"] = page(body='<a href="/app/#goals">x</a>')
        self.assertTrue(any("hidden in the tab performance" in p for p in site_with(files)))
        files["index.html"] = page(body='<a href="/app/#gone">x</a>')
        self.assertTrue(any("does not exist" in p for p in site_with(files)))

    def test_broken_internal_link_fails(self):
        problems = site_with({"index.html": page(body='<a href="/missing/">x</a>')})
        self.assertTrue(any("broken link" in p for p in problems))

    def test_canonical_to_other_origin_fails(self):
        problems = site_with({"index.html": page('<link rel="canonical" href="https://other.dev/">')})
        self.assertTrue(any("canonical or hreflang" in p for p in problems))


def version(path: str, others: str = "de en", head: str = "", fallback: str = "en/") -> str:
    """A page with canonical and hreflang links as the theme writes them."""
    links = "".join(
        f'<link rel="alternate" hreflang="{lang}" href="https://{DOMAIN}/{lang}/">' for lang in others.split()
    ) + f'<link rel="alternate" hreflang="x-default" href="https://{DOMAIN}/{fallback}">'
    return page(f'<link rel="canonical" href="https://{DOMAIN}/{path}">{links}{head}')


SEARCH = {
    "de/index.html": version("de/"),
    "en/index.html": version("en/"),
    "robots.txt": f"User-agent: *\nAllow: /\n\nSitemap: https://{DOMAIN}/sitemap.xml\n",
    "sitemap.xml": f"<sitemapindex><loc>https://{DOMAIN}/all.xml</loc></sitemapindex>",
    "all.xml": f"<urlset><loc>https://{DOMAIN}/de/</loc><loc>https://{DOMAIN}/en/</loc></urlset>",
}


class CheckSearchTests(unittest.TestCase):
    def problems(self, **changes: str) -> list[str]:
        names = {"de": "de/index.html", "en": "en/index.html", "robots": "robots.txt", "urls": "all.xml"}
        return site_with({**SEARCH, **{names[k]: v for k, v in changes.items()}}, check_search)

    def test_consistent_site_passes(self):
        self.assertEqual(self.problems(), [])

    def test_canonical_must_name_the_page_itself(self):
        self.assertTrue(any("canonical is" in p for p in self.problems(en=version("de/"))))
        self.assertTrue(any("canonical is missing" in p for p in self.problems(en=page())))

    def test_hreflang_must_be_returned(self):
        self.assertTrue(any("not returned" in p for p in self.problems(en=version("en/", "en"))))

    def test_hreflang_must_name_the_page_itself(self):
        self.assertTrue(any("page itself" in p for p in self.problems(en=version("en/", "de"))))

    def test_x_default_must_name_the_english_page(self):
        self.assertTrue(any("x-default is" in p for p in self.problems(de=version("de/", fallback=""))))

    def test_sitemap_lists_exactly_the_indexable_pages(self):
        noindex = version("en/", head='<meta name="robots" content="noindex">')
        self.assertTrue(any("but noindex" in p for p in self.problems(en=noindex)))
        only = f"<urlset><loc>https://{DOMAIN}/de/</loc></urlset>"
        self.assertTrue(any("missing in the sitemap" in p for p in self.problems(urls=only)))

    def test_robots_txt_must_name_the_sitemap_and_stay_open(self):
        closed = f"User-agent: *\nDisallow: /\nSitemap: https://{DOMAIN}/sitemap.xml\n"
        self.assertTrue(any("shuts out" in p for p in self.problems(robots=closed)))
        self.assertTrue(any("name the sitemap" in p for p in self.problems(robots="User-agent: *\nAllow: /\n")))


class CheckInvitationTests(unittest.TestCase):
    path = "de/journal/2026-01-01-a/index.html"
    url = f"https://{DOMAIN}/de/journal/2026-01-01-a/"

    def problems(self, body: str, path: str = path) -> list[str]:
        return site_with({path: page(f'<link rel="canonical" href="{self.url}">', body)}, check_invitation)

    def draft(self, url: str, text: str = "Hallo%20Philipp") -> str:
        return f'<a href="mailto:a@{DOMAIN}?subject=A&amp;body={text}%0D%0A{url}%0D%0A">Nachricht</a>'

    def test_one_draft_with_the_canonical_address_passes(self):
        self.assertEqual(self.problems(self.draft(self.url)), [])

    def test_missing_or_double_invitation_fails(self):
        for body in ("", self.draft(self.url) * 2):
            self.assertIn("expected 1", self.problems(body)[0])

    def test_invitation_elsewhere_fails_but_a_plain_address_passes(self):
        self.assertIn("expected 0", self.problems(self.draft(self.url), "de/glossar/a/index.html")[0])
        self.assertEqual(self.problems(f'<a href="mailto:a@{DOMAIN}">Mail</a>', "de/glossar/a/index.html"), [])

    def test_draft_with_another_address_fails(self):
        for url in (f"https://{DOMAIN}/", self.url + "%3Futm_source%3Dx"):
            self.assertIn("does not name the page", self.problems(self.draft(url))[0])

    def test_plus_sign_as_space_fails(self):
        self.assertIn("not encoded", self.problems(self.draft(self.url, "Hallo+Philipp"))[0])


class CheckSearchTextsTests(unittest.TestCase):
    def head(self, title: str, text: str, more: str = "") -> str:
        return page(f'<title>{title}</title><meta name="description" content="{text}">{more}', "<svg><title>x</title></svg>")

    def problems(self, files: dict[str, str]) -> list[str]:
        return site_with(files, check_search_texts)

    def test_own_texts_pass_and_languages_are_separate(self):
        files = {"de/a/index.html": self.head("A", "1"), "de/b/index.html": self.head("B", "2")}
        self.assertEqual(self.problems(files | {"en/a/index.html": self.head("A", "1")}), [])

    def test_shared_title_or_description_fails(self):
        found = self.problems({"de/a/index.html": self.head("A", "1"), "de/b/index.html": self.head("A", "1")})
        self.assertEqual([p.split(": ")[1] for p in found], [f"same {k} as de/a/index.html" for k in ("title", "description")])

    def test_missing_texts_fail_but_pages_kept_out_of_search_pass(self):
        self.assertEqual(len(self.problems({"de/a/index.html": page()})), 2)
        self.assertEqual(self.problems({"de/a/index.html": page('<meta name="robots" content="noindex">')}), [])


if __name__ == "__main__":
    unittest.main()
