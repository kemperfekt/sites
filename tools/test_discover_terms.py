"""Fixtures for the discovery of glossary terms: public sources, no journal post."""

import subprocess
import tempfile
import tomllib
import unittest
from pathlib import Path

import discover_terms as d

ADR = "# ADR-1\n\nThe filter runs in shadow mode first. Results have\nno effect until the owner approves.\n"
README = "We considered a vector database and rejected it: the knowledge fits into the context.\n"


class DiscoverTest(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.repo = self.root / "klarflux"
        self.glossary = self.root / "glossar"
        self.glossary.mkdir()
        self.entry("evaluation", '["Evaluation"]')
        self.write("docs/adr/0001.md", ADR)
        self.write("README.md", README)
        self.write("CHANGELOG.md", "x\n")
        self.write("src/app.py", "x = 1\n")
        self.git("init", "-q", "-b", "main")
        self.commit()

    def entry(self, key: str, match: str) -> None:
        (self.glossary / f"{key}.md").write_text(f'---\ntitle: "{key}"\nmatch: {match}\n---\nText.\n', "utf-8")

    def write(self, name: str, text: str) -> None:
        path = self.repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, "utf-8")

    def git(self, *args: str) -> None:
        subprocess.run(["git", "-C", str(self.repo), *args], check=True, capture_output=True)

    def commit(self) -> None:
        self.git("add", "-A")
        self.git("-c", "user.name=t", "-c", "user.email=t@example.org", "commit", "-q", "-m", "x")
        self.rev = d.head(self.repo)

    def candidate(self, **change) -> dict:
        evidence = {
            "source": "klarflux:docs/adr/0001.md",
            "revision": self.rev,
            "excerpt": "Results have no effect until the owner approves.",
        }
        return {
            "key": "shadow-mode",
            "de": "Schattenmodus",
            "en": "Shadow mode",
            "synonyms": ["Shadow Mode"],
            "decision": "new",
            "maturity": "used",
            "question": "Wann?",
            "reason": "ADR",
            "evidence": [evidence],
        } | change

    def errors(self, *items: dict) -> str:
        return "\n".join(d.check({"candidate": list(items)}, self.root, self.glossary))

    def test_term_found_only_in_a_decision_record(self) -> None:
        self.assertEqual(d.changed(self.repo, None), ["README.md", "docs/adr/0001.md"])
        self.assertEqual(self.errors(self.candidate()), "")

    def test_synonym_belongs_to_one_candidate(self) -> None:
        double = self.candidate(key="shadow-test", de="Schattentest", en="Shadow test", synonyms=["shadow-mode"])
        self.assertIn("also a spelling of the candidate shadow-mode", self.errors(self.candidate(), double))

    def test_rejected_alternative_keeps_its_evidence(self) -> None:
        quote = {"source": "klarflux:README.md", "revision": self.rev, "excerpt": "vector database and rejected it"}
        item = self.candidate(
            key="vector-database", de="Vektordatenbank", en="Vector database", synonyms=[],
            decision="defer", maturity="rejected", evidence=[quote],
        )
        self.assertEqual(self.errors(item), "")
        self.assertIn("maturity must be", self.errors(item | {"maturity": "built"}))

    def test_existing_entry_is_not_created_twice(self) -> None:
        item = self.candidate(key="ki-evaluation", de="Evaluation", en="AI evaluation", synonyms=[])
        self.assertIn("already belongs to the entry evaluation", self.errors(item))
        self.assertEqual(self.errors(item | {"decision": "extend", "target": "evaluation"}), "")
        self.assertIn("target is not", self.errors(item | {"decision": "alias", "target": "nothing"}))

    def test_second_run_on_unchanged_sources_finds_nothing(self) -> None:
        self.entry("shadow-mode", '["Schattenmodus"]')
        self.assertEqual(self.errors(self.candidate()), "")
        self.assertEqual(d.changed(self.repo, self.rev), [])
        old = self.rev
        self.write("docs/adr/0002.md", "New.\n")
        self.commit()
        self.assertEqual(d.changed(self.repo, old), ["docs/adr/0002.md"])

    def test_evidence_must_be_quoted_from_a_public_repository(self) -> None:
        good = self.candidate()["evidence"][0]
        for bad in ({"excerpt": "invented"}, {"excerpt": ""}, {"revision": "0" * 40}, {"source": "Attention-Matters:x.md"}):
            self.assertIn("excerpt not found", self.errors(self.candidate(evidence=[good | bad])), bad)
        self.assertIn("no evidence", self.errors(self.candidate(evidence=[])))

    def test_revisions_are_replaced_and_the_rest_stays(self) -> None:
        first = d.with_revisions('# Private.\n\n[[candidate]]\nkey = "a"\n', {"klarflux": "1", "dogbot": "2"})
        second = d.with_revisions(first, {"klarflux": "3"})
        self.assertTrue(second.startswith("# Private.\n"))
        self.assertEqual(tomllib.loads(second), {"revisions": {"klarflux": "3"}, "candidate": [{"key": "a"}]})
        self.assertEqual(d.with_revisions(second, {"klarflux": "3"}), second)


if __name__ == "__main__":
    unittest.main()
