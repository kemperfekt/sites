import unittest

from check_red_flags import find, is_checked, parse_terms


class RedFlagTests(unittest.TestCase):
    def test_parse_with_and_without_category(self):
        terms = parse_terms("# comment\n3: Budget\nGeheimwort\n\n")
        self.assertEqual(terms, [("3", "Budget"), ("?", "Geheimwort")])

    def test_find_whole_words_case_insensitive(self):
        terms = [("2", "Keller")]
        self.assertEqual(find("Im keller.\nKellerfenster\n", terms), [(1, "2")])

    def test_only_german_content_and_the_inventory_are_checked(self):
        self.assertTrue(is_checked("editorial/inventory.toml"))
        self.assertTrue(is_checked("sites/a/content/de/journal/x.md"))
        self.assertFalse(is_checked("sites/a/content/en/journal/x.md"))
        self.assertFalse(is_checked("docs/tone-of-voice.md"))
        self.assertFalse(is_checked("sites/a/data/outcome.json"))


if __name__ == "__main__":
    unittest.main()
