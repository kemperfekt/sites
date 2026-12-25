import tempfile
import unittest
from pathlib import Path

import translate
from link_glossary import english, follow, link, targets

TERMS = {"adr": ["ADR", "ADRs"], "gitops": ["GitOps"], "mock": ["Mock", "Mocks"]}
HEAD = '---\ntitle: "GitOps im Titel"\n---\n'


class LinkTest(unittest.TestCase):
    def test_links_first_use_only(self) -> None:
        out = link(HEAD + "GitOps ist gut. GitOps bleibt.\n", TERMS)
        self.assertEqual(out.count('{{< g "gitops" >}}'), 1)
        self.assertIn('{{< g "gitops" >}}GitOps{{< /g >}} ist gut. GitOps bleibt.', out)

    def test_skips_front_matter_headings_code_and_links(self) -> None:
        body = "## GitOps\n`GitOps` und [GitOps](https://x).\n```\nGitOps\n```\nDann GitOps.\n"
        out = link(HEAD + body, TERMS)
        self.assertIn('Dann {{< g "gitops" >}}GitOps{{< /g >}}.', out)
        self.assertIn('title: "GitOps im Titel"', out)
        self.assertIn("## GitOps\n", out)

    def test_numbers_and_compounds(self) -> None:
        out = link(HEAD + "Siehe ADR-0020. Ein ADR-Entwurf.\n", TERMS)
        self.assertIn('Siehe ADR-0020. Ein {{< g "adr" >}}ADR{{< /g >}}-Entwurf.', out)

    def test_longest_spelling_and_whole_words(self) -> None:
        out = link(HEAD + "Mockup, dann Mocks.\n", TERMS)
        self.assertIn('Mockup, dann {{< g "mock" >}}Mocks{{< /g >}}.', out)

    def test_ambiguous_words_do_not_match(self) -> None:
        terms = {"shadow-mode": ["Schattenmodus", "Shadow Mode"], "rag": ["RAG"]}
        text = HEAD + "Schatten-KI im Schatten, Shadow IT und die Fragen am Rag.\n"
        self.assertEqual(link(text, terms), text)

    def test_existing_link_and_own_entry(self) -> None:
        text = HEAD + '{{< g "gitops" >}}GitOps{{< /g >}} und GitOps.\n'
        self.assertEqual(link(text, TERMS), text)
        self.assertEqual(link(HEAD + "GitOps.\n", TERMS, own="gitops"), HEAD + "GitOps.\n")

    def test_pages_maintained_by_hand_are_no_target(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            journal = Path(tmp) / "content" / "de" / "journal"
            journal.mkdir(parents=True)
            (journal / "a.md").write_text(HEAD + "GitOps.\n", "utf-8")
            (journal / "fest.md").write_text("---\ntranslate: false\n---\nGitOps.\n", "utf-8")
            self.assertEqual([path.name for path, _ in targets(Path(tmp))], ["a.md"])


class FollowTest(unittest.TestCase):
    """A new entry links old texts without having them translated again."""

    def setUp(self) -> None:
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        self.de, self.en = Path(self.dir.name, "de.md"), Path(self.dir.name, "en.md")
        self.de.write_text(HEAD + "Im Schattenmodus.\n", "utf-8")
        self.new = link(HEAD + "Im Schattenmodus.\n", {"shadow-mode": ["Schattenmodus"]})

    def write_english(self, value: str) -> None:
        self.en.write_text(f'---\ntitle: "T"\nsourceHash: "{value}"\n---\nIn shadow mode, by hand.\n', "utf-8")

    def test_current_english_page_keeps_its_text_and_gets_the_link(self) -> None:
        self.write_english(translate.fingerprint(self.de))
        follow(self.de, self.en, self.new, {"shadow-mode": ["shadow mode"]}, None)
        self.assertEqual(self.de.read_text("utf-8"), self.new)
        self.assertEqual(translate.recorded(self.en), translate.fingerprint(self.de))
        self.assertIn('In {{< g "shadow-mode" >}}shadow mode{{< /g >}}, by hand.', self.en.read_text("utf-8"))

    def test_outdated_english_page_stays_outdated(self) -> None:
        self.write_english("0123456789abcdef")
        before = self.en.read_text("utf-8")
        follow(self.de, self.en, self.new, {"shadow-mode": ["shadow mode"]}, None)
        self.assertEqual(self.en.read_text("utf-8"), before)

    def test_english_page_maintained_by_hand_stays_byte_identical(self) -> None:
        # Even with a matching fingerprint and unusual line ends, nothing is written.
        value = translate.fingerprint(self.de)
        before = f'---\ntranslate: false\nsourceHash: "{value}"\n---\nIn shadow mode.  \r\n'.encode()
        self.en.write_bytes(before)
        follow(self.de, self.en, self.new, {"shadow-mode": ["shadow mode"]}, None)
        self.assertEqual(self.en.read_bytes(), before)
        self.assertEqual(self.de.read_text("utf-8"), self.new)

    def test_english_spellings(self) -> None:
        self.de.write_text('---\nmatch: ["Schattenmodus"]\nmatchEn: ["shadow mode"]\n---\n', "utf-8")
        self.assertEqual(english(self.de), ["shadow mode"])


if __name__ == "__main__":
    unittest.main()
