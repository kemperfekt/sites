"""Tests for translate.py: an English page keeps its address when it is translated again."""

import tempfile
import unittest
from pathlib import Path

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

    def test_existing_english_search_title_wins(self):
        self.target.write_text('---\ntitle: "Old"\nseoTitle: "Own"\n---\n', "utf-8")
        result = translate.keep_own('---\ntitle: "New"\nseoTitle: "Translated"\n---\n', self.target)
        self.assertIn('title: "New"\nseoTitle: "Own"', result)

    def test_glossary_keys(self):
        self.assertEqual(translate.glossary_keys('{{< g "b" >}}x{{< /g >}} {{< g "a" >}}y{{< /g >}}'), ["a", "b"])

    def test_new_page_stays_as_translated(self):
        text = '---\ntitle: "New"\nslug: "fragen"\n---\n'
        self.assertEqual(translate.keep_own(text, self.target), text)


if __name__ == "__main__":
    unittest.main()
