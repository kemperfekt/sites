"""Tests for translate.py: an English page keeps its address when it is translated again."""

import tempfile
import unittest
from pathlib import Path
from unittest import mock

import translate


class KeepSlug(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.target = Path(self.dir.name) / "fragen.md"

    def tearDown(self):
        self.dir.cleanup()

    def test_existing_english_slug_wins(self):
        self.target.write_text('---\ntitle: "Old"\nslug: "questions"\n---\nOld\n', "utf-8")
        result = translate.keep_own('---\ntitle: "New"\nslug: "fragen"\n---\nslug: x\n', self.target)
        self.assertEqual(result, '---\ntitle: "New"\nslug: "questions"\n---\nslug: x\n')

    def test_existing_english_search_texts_win(self):
        self.target.write_text('---\ntitle: "Old"\nseoTitle: "Own"\nseoDescription: "Mine"\n---\n', "utf-8")
        result = translate.keep_own('---\ntitle: "New"\nseoTitle: "Translated"\nseoDescription: "Other"\n---\n', self.target)
        self.assertIn('title: "New"\nseoTitle: "Own"\nseoDescription: "Mine"', result)

    def test_glossary_keys(self):
        self.assertEqual(translate.glossary_keys('{{< g "b" >}}x{{< /g >}} {{< g "a" >}}y{{< /g >}}'), ["a", "b"])

    def test_new_page_stays_as_translated(self):
        text = '---\ntitle: "New"\nslug: "fragen"\n---\n'
        self.assertEqual(translate.keep_own(text, self.target), text)


class Pending(unittest.TestCase):
    def test_pages_maintained_by_hand_are_skipped_in_either_language(self):
        plain, fixed = "---\ntitle: T\n---\nx\n", "---\ntitle: T\ntranslate: false\n---\nx\n"
        with tempfile.TemporaryDirectory() as tmp:
            for name, text in (("de/a", plain), ("de/b", fixed), ("de/c", plain), ("en/c", fixed)):
                page = Path(tmp) / "content" / f"{name}.md"
                page.parent.mkdir(parents=True, exist_ok=True)
                page.write_text(text, "utf-8")
            with mock.patch.object(translate, "sites", lambda: [Path(tmp)]):
                self.assertEqual([source.name for source, _ in translate.pending()], ["a.md"])


if __name__ == "__main__":
    unittest.main()
