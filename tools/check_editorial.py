"""Compare editorial/inventory.toml with the journal posts and glossary entries.

The inventory records for every German text where its facts come from and
whether it was reviewed. This check needs no network and no language model. It
fails when

- a text has no entry, or an entry has no text (a renamed file is a changed address),
- a post's date, publishDate or projects differ from the inventory, or a front
  matter key would move its address (url, slug),
- a source is not a pull request or file in one of the public repositories, or
  all sources are from this repository: a text starts from an engineering project,
  this repository only supports it, and its published texts are no source at all,
- a text has no source and is not blocked,
- a text has more than 500 words,
- a reviewed text lacks its record or was changed after the review.

Pages with ``translate: false`` are maintained by hand, like the legal texts. They
have no entry and are left alone here, by link_glossary.py and by translate.py.

Texts still open are counted, not failed.

Usage: python3 tools/check_editorial.py                     check everything
       python3 tools/check_editorial.py --open              list texts still to do
       python3 tools/check_editorial.py --fingerprint KEY   print the value for `text`
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INVENTORY = ROOT / "editorial" / "inventory.toml"
CONTENT = ROOT / "sites" / "attentionmatters.dev" / "content" / "de"
FOLDERS = {"journal": "journal", "glossary": "glossar"}
ENGINEERING = ("fruehlux", "klarflux", "dogbot", "halokline")
SOURCE = re.compile(r"(?:fruehlux|klarflux|dogbot|halokline|sites)(?:#[1-9]\d*|:[\w./-]+)")
FRONT = re.compile(r"\A---\n(.*?)\n---\n", re.S)
PUBLISHED = re.compile(r"sites:sites/[^/]+/content/.*")
MANUAL = re.compile(r"^translate: false$", re.M)
SHORTCODE = re.compile(r"\{\{<.*?>\}\}")
STATES = ("open", "blocked", "reviewed")
RECORD = ("question", "recipe", "reviewed", "result", "text")
MAX_WORDS = 500


def split(text: str) -> tuple[str, str]:
    match = FRONT.match(text)
    return (match.group(1), text[match.end() :]) if match else ("", text)


def value(front: str, key: str) -> str | None:
    match = re.search(rf"^{key}:[ \t]*(.*?)[ \t]*$", front, re.M)
    return match.group(1).strip("\"'") if match else None


def by_hand(text: str) -> bool:
    """Released by the owner in exactly these words; no tool changes it."""
    return bool(MANUAL.search(split(text)[0]))


def words(text: str) -> int:
    return len(SHORTCODE.sub("", split(text)[1]).split())


def fingerprint(text: str) -> str:
    """Hash of title, description and body; glossary links do not count."""
    front, body = split(text)
    parts = [value(front, "title") or "", value(front, "description") or "", SHORTCODE.sub("", body)]
    return hashlib.sha256("\n".join(parts).strip().encode()).hexdigest()[:12]


def check_text(name: str, kind: str, entry: dict, text: str) -> list[str]:
    front, _ = split(text)
    errors = []
    for key in ("url", "slug"):
        if value(front, key) is not None:
            errors.append(f"front matter key {key} would change the address")
    if kind == "journal":
        for field, key in (("date", "date"), ("publish_date", "publishDate")):
            if entry.get(field) != value(front, key):
                errors.append(f"{key} differs from the inventory")
        projects = value(front, "projects")
        try:
            same = json.loads(projects or "[]") == entry.get("projects")
        except json.JSONDecodeError:
            same = False
        if not same:
            errors.append("projects differ from the inventory")
    for source in entry.get("sources", []):
        if not SOURCE.fullmatch(source) or ".." in source:
            errors.append(f"source {source!r} is not in a public repository")
        elif PUBLISHED.fullmatch(source):
            errors.append(f"source {source!r} is a published text, not evidence")
    sources = entry.get("sources", [])
    if not sources and entry.get("state") != "blocked":
        errors.append("no source, and not blocked")
    if sources and not any(re.split("[#:]", source)[0] in ENGINEERING for source in sources):
        errors.append("no source from an engineering project, so nothing starts this text")
    if (count := words(text)) > MAX_WORDS:
        errors.append(f"{count} words, at most {MAX_WORDS}")

    state = entry.get("state")
    if state not in STATES:
        errors.append(f"state must be one of {', '.join(STATES)}")
    if state == "blocked" and not entry.get("note"):
        errors.append("blocked without a note")
    if state == "reviewed":
        missing = [key for key in ("sources", *RECORD) if not entry.get(key)]
        if missing:
            errors.append(f"reviewed without {', '.join(missing)}")
        if entry.get("result") not in (None, "rewritten", "kept"):
            errors.append('result must be "rewritten" or "kept"')
        if entry.get("text") and entry["text"] != fingerprint(text):
            errors.append("changed after the review: check the text again, then record its fingerprint")
    return [f"{name}: {error}" for error in errors]


def check(inventory: dict, content: Path) -> list[str]:
    errors = []
    for kind, folder in FOLDERS.items():
        entries = inventory.get(kind, {})
        files = {p.stem: p for p in (content / folder).glob("*.md") if p.name != "_index.md"}
        manual = {key for key, path in files.items() if by_hand(path.read_text("utf-8"))}
        for key in sorted(manual & entries.keys()):
            errors.append(f"{folder}/{key}: maintained by hand (translate: false), remove its entry")
        files = {key: path for key, path in files.items() if key not in manual}
        entries = {key: entry for key, entry in entries.items() if key not in manual}
        for key in sorted(files.keys() - entries.keys()):
            errors.append(f"{folder}/{key}: no entry in editorial/inventory.toml")
        for key in sorted(entries.keys() - files.keys()):
            errors.append(f"{folder}/{key}: in the inventory, but the file is gone (address changed?)")
        for key in sorted(entries.keys() & files.keys()):
            text = files[key].read_text("utf-8")
            errors += check_text(f"{folder}/{key}", kind, entries[key], text)
    return errors


def main(argv: list[str]) -> int:
    if argv[:1] == ["--fingerprint"] and len(argv) == 2:
        for folder in FOLDERS.values():
            path = CONTENT / folder / f"{argv[1]}.md"
            if path.is_file():
                print(fingerprint(path.read_text("utf-8")))
                return 0
        print(f"No text named {argv[1]}.")
        return 1

    inventory = tomllib.loads(INVENTORY.read_text("utf-8"))
    entries = [
        (f"{folder}/{key}", entry)
        for kind, folder in FOLDERS.items()
        for key, entry in inventory.get(kind, {}).items()
    ]
    if argv == ["--open"]:
        for name, entry in entries:
            if entry.get("state") != "reviewed":
                print(f"{entry.get('state')}  {name}" + ("" if entry.get("sources") else "  (no source yet)"))
        return 0

    errors = check(inventory, CONTENT)
    print("\n".join(errors), end="\n" if errors else "")
    done = sum(entry.get("state") == "reviewed" for _, entry in entries)
    blocked = sum(entry.get("state") == "blocked" for _, entry in entries)
    bare = sum(not entry.get("sources") for _, entry in entries)
    print(f"Editorial inventory: {done} of {len(entries)} reviewed, {blocked} blocked, {bare} without a source.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
