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
        result = translate.keep_slug('---\ntitle: "New"\nslug: "fragen"\n---\nslug: x\n', self.target)
        self.assertEqual(result, '---\ntitle: "New"\nslug: "questions"\n---\nslug: x\n')

    def test_new_page_stays_as_translated(self):
        text = '---\ntitle: "New"\nslug: "fragen"\n---\n'
        self.assertEqual(translate.keep_slug(text, self.target), text)


if __name__ == "__main__":
    unittest.main()
