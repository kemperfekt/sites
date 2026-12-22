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
        self.assertEqual(errors(OPEN | {"sources": []}), "")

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

    def test_repository_inventory_parses(self) -> None:
        self.assertIn("journal", tomllib.loads(INVENTORY.read_text("utf-8")))


if __name__ == "__main__":
    unittest.main()
