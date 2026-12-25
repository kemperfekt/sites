import tempfile
import unittest
from pathlib import Path

from link_glossary import link, targets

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


if __name__ == "__main__":
    unittest.main()
