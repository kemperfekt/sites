import tempfile
import unittest
from pathlib import Path

from check_editorial import INVENTORY, check, check_text, fingerprint, tomllib

POST = '---\ntitle: "T"\ndescription: "D"\ndate: 2026-12-01\nprojects: ["WuffChat"]\n---\n\nEin Text.\n'
OPEN = {"date": "2026-12-01", "projects": ["WuffChat"], "sources": ["dogbot#1"], "state": "open"}
DONE = OPEN | {
    "state": "reviewed",
    "question": "Warum?",
    "recipe": 1,
    "reviewed": "2026-12-22",
    "result": "kept",
    "text": fingerprint(POST),
}


def errors(entry: dict, text: str = POST) -> str:
    return "\n".join(check_text("x", "journal", entry, text))


class CheckTextTest(unittest.TestCase):
    def test_valid_entries_pass(self) -> None:
        self.assertEqual(errors(OPEN), "")
        self.assertEqual(errors(DONE), "")

    def test_date_publish_date_projects_and_address_are_fixed(self) -> None:
        self.assertIn("date differs", errors(OPEN | {"date": "2026-12-02"}))
        self.assertIn("publishDate differs", errors(OPEN | {"publish_date": "2026-12-24"}))
        scheduled = POST.replace("projects:", "publishDate: 2026-12-24\nprojects:")
        self.assertIn("publishDate differs", errors(OPEN, scheduled))
        self.assertIn("projects differ", errors(OPEN | {"projects": ["klarflux"]}))
        self.assertIn("slug would change", errors(OPEN, POST.replace("title:", 'slug: "neu"\ntitle:')))

    def test_only_public_repositories(self) -> None:
        self.assertEqual(errors(OPEN | {"sources": ["fruehlux:docs/quality.md"]}), "")
        for bad in ("Attention-Matters#79", "https://example.org", "dogbot#0", "dogbot", "sites:../x"):
            self.assertIn("not in a public repository", errors(OPEN | {"sources": [bad]}), bad)

    def test_a_text_starts_from_an_engineering_project(self) -> None:
        for only in (["sites#1"], ["sites#1", "sites:deploy/nginx.conf"]):
            self.assertIn("nothing starts this text", errors(OPEN | {"sources": only}))
            self.assertIn("nothing starts this text", errors(DONE | {"sources": only}))
        self.assertEqual(errors(DONE | {"sources": ["sites#1", "klarflux#2"]}), "")

    def test_published_texts_are_no_source(self) -> None:
        copy = "sites:sites/attentionmatters.dev/content/de/journal/x.md"
        self.assertIn("published text", errors(OPEN | {"sources": ["klarflux#2", copy]}))

    def test_only_a_blocked_text_may_lack_a_source(self) -> None:
        self.assertIn("no source", errors(OPEN | {"sources": []}))
        self.assertEqual(errors(OPEN | {"sources": [], "state": "blocked", "note": "none found"}), "")

    def test_word_limit_counts_the_body_only(self) -> None:
        self.assertEqual(errors(OPEN, POST.replace("Ein Text.", "Wort " * 500)), "")
        self.assertIn("501 words", errors(OPEN, POST.replace("Ein Text.", "Wort " * 501)))

    def test_review_record(self) -> None:
        self.assertIn("reviewed without question", errors(DONE | {"question": ""}))
        self.assertIn("reviewed without sources", errors(DONE | {"sources": []}))
        self.assertIn("result must be", errors(DONE | {"result": "maybe"}))
        self.assertIn("blocked without a note", errors(OPEN | {"state": "blocked"}))
        self.assertIn("state must be", errors(OPEN | {"state": "done"}))

    def test_changed_after_review_but_glossary_links_are_free(self) -> None:
        linked = POST.replace("Text", '{{< g "text" >}}Text{{< /g >}}')
        self.assertEqual(errors(DONE, linked), "")
        self.assertIn("changed after the review", errors(DONE, POST.replace("Ein", "Kein")))
        self.assertIn("changed after the review", errors(DONE, POST.replace('"T"', '"Neu"')))


class RecipeTwoTest(unittest.TestCase):
    TEXT = POST.replace('description: "D"', f'description: "{"d" * 80}"\nseoTitle: "Suche"').replace(
        "Ein Text.", "Ein [Beleg](https://github.com/attentionmatters-dev/dogbot/pull/1)."
    )

    def found(self, text: str, kind: str = "journal", **more: str) -> str:
        entry = DONE | {"recipe": 2, "text": fingerprint(text)} | more
        return "\n".join(check_text("x", kind, entry, text))

    def test_complete_text_passes(self) -> None:
        self.assertEqual(self.found(self.TEXT), "")

    def test_older_texts_are_not_held_to_it(self) -> None:
        self.assertEqual(errors(DONE), "")

    def test_search_title_description_and_way_on(self) -> None:
        self.assertIn("seoTitle has 0", self.found(self.TEXT.replace('seoTitle: "Suche"\n', "")))
        self.assertIn("seoTitle has 61", self.found(self.TEXT.replace("Suche", "s" * 61)))
        self.assertIn("description has 1 ", self.found(self.TEXT.replace("d" * 80, "D")))
        self.assertIn("no link to public evidence", self.found(self.TEXT.replace("attentionmatters-dev", "other")))
        plain = self.TEXT.replace("[Beleg](https://github.com/attentionmatters-dev/dogbot/pull/1)", "Beleg")
        self.assertIn("no link that leads on", self.found(plain, "glossary"))

    def test_this_repository_is_no_public_evidence_for_a_post(self) -> None:
        self.assertIn("no link to public evidence", self.found(self.TEXT.replace("dogbot", "sites")))

    def test_glossary_leads_to_the_passage_of_an_application(self) -> None:
        link = "https://github.com/attentionmatters-dev/dogbot/pull/1"
        for target in ('{{< relref "/klarflux#shadow-mode" >}}', '{{< relref "/wuffchat#a1" >}}'):
            self.assertEqual(self.found(self.TEXT.replace(link, target), "glossary"), "")
        for target in (link, '{{< relref "/klarflux" >}}', '{{< relref "/journal/x" >}}'):
            text = self.TEXT.replace(link, target)
            self.assertIn("no link to the passage", self.found(text, "glossary"), target)
            self.assertEqual(self.found(text, "glossary", note="no passage yet"), "")

    def test_search_title_belongs_to_the_reviewed_text(self) -> None:
        self.assertNotEqual(fingerprint(self.TEXT), fingerprint(self.TEXT.replace("Suche", "Neu")))


class CheckInventoryTest(unittest.TestCase):
    def test_missing_entry_and_missing_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            for folder in ("journal", "glossar"):
                (Path(tmp) / folder).mkdir()
            (Path(tmp) / "journal" / "neu.md").write_text(POST, "utf-8")
            (Path(tmp) / "journal" / "_index.md").write_text(POST, "utf-8")
            found = "\n".join(check({"journal": {"alt": OPEN}}, Path(tmp)))
        self.assertIn("journal/neu: no entry", found)
        self.assertIn("journal/alt: in the inventory, but the file is gone", found)
        self.assertNotIn("_index", found)

    def test_pages_maintained_by_hand_have_no_entry(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "journal").mkdir()
            page = POST.replace("title:", "translate: false\ntitle:")
            (Path(tmp) / "journal" / "fest.md").write_text(page, "utf-8")
            self.assertEqual(check({}, Path(tmp)), [])
            found = check({"journal": {"fest": OPEN}}, Path(tmp))
        self.assertEqual(len(found), 1)
        self.assertIn("maintained by hand", found[0])

    def test_repository_inventory_parses(self) -> None:
        self.assertIn("journal", tomllib.loads(INVENTORY.read_text("utf-8")))


if __name__ == "__main__":
    unittest.main()
