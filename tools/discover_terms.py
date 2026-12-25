"""Find sources for new glossary terms and check the list of candidates.

A term may come from any public repository, not only from journal posts. Reading
and judging is the session's work (.claude/skills/write-journal/SKILL.md, part
*Discover glossary terms*); this script does the parts that need no judgement:
which sources changed since the last run, whether the quoted evidence is really
there, and whether a candidate already has an entry.

The list of candidates is private and lives outside this repository. Its path is
an argument. Format:

    [revisions]                 # last revision read per repository
    klarflux = "<commit>"

    [[candidate]]
    key = "shadow-mode"         # file name of the entry
    de = "Schattenmodus"
    en = "Shadow mode"
    synonyms = ["Shadow Mode"]
    decision = "new"            # new | extend | alias | defer | reject
    target = ""                 # existing entry, for extend and alias
    maturity = "used"           # used | tested | rejected | planned
    question = "…"              # what the reader can decide afterwards
    reason = "…"
    [[candidate.evidence]]
    source = "klarflux:docs/architecture/adr/0032-….md"
    revision = "<commit>"
    excerpt = "…"               # word for word from the source

Usage (REPOS holds clones of the five repositories, side by side):
  python3 tools/discover_terms.py changed FILE REPOS   list sources to read
  python3 tools/discover_terms.py check FILE REPOS     check the candidates
  python3 tools/discover_terms.py record FILE REPOS    store the revisions read
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tomllib
import urllib.request
from pathlib import Path

import link_glossary

ROOT = Path(__file__).resolve().parent.parent
GLOSSARY = ROOT / "sites" / "attentionmatters.dev" / "content" / "de" / "glossar"
OWNER = "kemperfekt"
REPOS = ("fruehlux", "klarflux", "dogbot", "halokline", "sites")
READ = re.compile(r".*\.md|tests/.*\.py|evaluation/.*\.toml|deploy/nginx\.conf")
SKIP = re.compile(
    r"(?:.*/)?(?:CHANGELOG|CLAUDE|AGENTS|CONTRIBUTING|template)\.md"
    r"|(?:.*/)?(?:content|knowledge|node_modules|\.github|\.claude|\.CLAUDE_CONTENT)/.*"
)
DECISIONS = ("new", "extend", "alias", "defer", "reject")
MATURITY = ("used", "tested", "rejected", "planned")


def git(repo: Path, *args: str) -> str:
    done = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    if done.returncode:
        raise LookupError(done.stderr.strip())
    return done.stdout


def head(repo: Path) -> str:
    """The published state: origin/main if the clone has it, else its HEAD."""
    for name in ("origin/main", "HEAD"):
        try:
            return git(repo, "rev-parse", "--verify", "--quiet", name).strip()
        except LookupError:
            continue
    raise LookupError("no commit")


def is_public(name: str) -> bool:
    with urllib.request.urlopen(f"https://api.github.com/repos/{OWNER}/{name}", timeout=20) as answer:
        return json.load(answer).get("private") is False


def wanted(path: str) -> bool:
    return bool(READ.fullmatch(path)) and not SKIP.fullmatch(path)


def changed(repo: Path, since: str | None) -> list[str]:
    """Sources to read: all of them the first time, later only what changed."""
    if since:
        names = git(repo, "diff", "--name-only", "--diff-filter=d", since, head(repo))
    else:
        names = git(repo, "ls-tree", "-r", "--name-only", head(repo))
    return [name for name in names.splitlines() if wanted(name)]


def norm(text: str) -> str:
    return re.sub(r"[\s_-]+", " ", text).strip().casefold()


def known(glossary: Path) -> dict[str, str]:
    """Every spelling that already leads to an entry -> key of the entry."""
    found = {}
    for key, spellings in link_glossary.entries(glossary).items():
        for spelling in (key, *spellings, *link_glossary.english(glossary / f"{key}.md")):
            found[norm(spelling)] = key
    return found


def quoted(repos: Path, evidence: dict) -> bool:
    name, _, path = evidence.get("source", "").partition(":")
    if name not in REPOS or not path or ".." in path:
        return False
    try:
        text = git(repos / name, "show", f"{evidence.get('revision', '')}:{path}")
    except LookupError:
        return False
    excerpt = " ".join(evidence.get("excerpt", "").split())
    return bool(excerpt) and excerpt in " ".join(text.split())


def check(data: dict, repos: Path, glossary: Path) -> list[str]:
    errors, names = [], known(glossary)
    keys = set(names.values())
    seen: dict[str, str] = {}
    for item in data.get("candidate", []):
        key, decision = item.get("key", "?"), item.get("decision")

        def fail(message: str, key: str = key) -> None:
            errors.append(f"{key}: {message}")

        missing = [field for field in ("de", "en", "question", "reason") if not item.get(field)]
        if missing:
            fail(f"without {', '.join(missing)}")
        if decision not in DECISIONS:
            fail(f"decision must be one of {', '.join(DECISIONS)}")
        if item.get("maturity") not in MATURITY:
            fail(f"maturity must be one of {', '.join(MATURITY)}")
        if decision in ("extend", "alias") and item.get("target") not in keys:
            fail("target is not an existing entry")
        if decision == "new" and not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", key):
            fail("key must be lower case words joined by hyphens")
        if not item.get("evidence"):
            fail("no evidence")
        for evidence in item.get("evidence", []):
            if not quoted(repos, evidence):
                fail(f"excerpt not found in {evidence.get('source')} at {evidence.get('revision')}")
        spellings = (key, item.get("de", ""), item.get("en", ""), *item.get("synonyms", []))
        for spelling in sorted({norm(s) for s in spellings if s}):
            if decision == "new" and names.get(spelling, key) != key:
                fail(f"{spelling!r} already belongs to the entry {names[spelling]}")
            if seen.setdefault(spelling, key) != key:
                fail(f"{spelling!r} is also a spelling of the candidate {seen[spelling]}")
    return errors


def with_revisions(text: str, revisions: dict[str, str]) -> str:
    """Replace the block [revisions], or put it in front of the candidates."""
    block = "[revisions]\n" + "".join(f'{n} = "{r}"\n' for n, r in sorted(revisions.items()))
    old = re.compile(r'^\[revisions\]\n(?:\w+ = ".*"\n)*', re.M)
    if old.search(text):
        return old.sub(lambda _: block, text, count=1)
    comment = re.match(r"(?:#.*\n)*\n?", text).group(0)
    return comment + block + ("\n" if text[len(comment) :] else "") + text[len(comment) :]


def main(argv: list[str]) -> int:
    if len(argv) != 3 or argv[0] not in ("changed", "check", "record"):
        print(__doc__)
        return 2
    command, path, repos = argv[0], Path(argv[1]), Path(argv[2])
    data = tomllib.loads(path.read_text("utf-8")) if path.exists() else {}
    if command == "check":
        errors = check(data, repos, GLOSSARY)
        print("\n".join(errors), end="\n" if errors else "")
        published = {p.stem for p in GLOSSARY.glob("*.md")}
        items = data.get("candidate", [])
        waiting = [i["key"] for i in items if i.get("decision") == "new" and i["key"] not in published]
        print(f"{len(items)} candidate(s), new without an entry: {', '.join(waiting) or 'none'}")
        return 1 if errors else 0

    failed, revisions = False, dict(data.get("revisions", {}))
    for name in REPOS:
        try:
            if not is_public(name):
                raise LookupError("not public, not read")
            if command == "changed":
                files = changed(repos / name, revisions.get(name))
                print(f"{name}: {len(files)} source(s) to read")
                print("".join(f"  {name}:{file}\n" for file in files), end="")
            revisions[name] = head(repos / name)
        except (LookupError, OSError) as error:
            failed = True
            print(f"{name}: UNAVAILABLE ({error})")
    if command == "record" and not failed:
        path.write_text(with_revisions(path.read_text("utf-8") if path.exists() else "", revisions), "utf-8")
        print("Revisions recorded.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
