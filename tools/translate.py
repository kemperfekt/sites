"""Translate German pages into English (ADR-0026 in attentionmatters-dev/fruehlux).

German is the source (``sites/<domain>/content/de/``); this script writes the
English page with the same path under ``content/en/``. The English page records
a fingerprint of its German source in the front matter (``sourceHash``), so only
pages whose German text changed are translated again. A hand correction of an
English page stays until its German source changes; a page translated here
carries ``machineTranslated: true``, which the footer shows as a note. Pages with
``translate: false`` in their front matter (the legal texts, texts released by the
owner in exact words) are skipped in either language; both are kept by hand.

Usage:
  python3 tools/translate.py           translate missing and outdated pages
  python3 tools/translate.py --check   list them and exit 1 if there are any

Translating needs ``OPENAI_API_KEY``; ``TRANSLATE_MODEL`` overrides the model.
Uses the standard library only. Logs file names and counts, never page text.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = os.environ.get("TRANSLATE_MODEL", "gpt-5.4-mini")
API = "https://api.openai.com/v1/responses"
FRONT = re.compile(r"\A---\n(.*?)\n---\n", re.S)
MARK_LINES = re.compile(r"^(?:sourceHash|machineTranslated): .*\n?", re.M)

PROMPT = """You translate pages of a personal website from German into English.
The author is Philipp, who writes in the first person, calmly and personally.
Translate into natural, plain English (British spelling) in the same voice.

The input is a Markdown file with YAML front matter. Return the complete file
and nothing else, no code fence:
- Keep the front matter keys, their order, quoting and indentation exactly.
  Translate only the values of these keys: title, seoTitle, seoDescription, description, question,
  lead, lab, why, storyLabel, story, about, experienceLabel, experience, outcome, label, text, summary, alt, note, source,
  and under architecture.facts: type, runtime, tech, model, gdpr, cost.
  Keep every other value as it is (dates, projects, tags, layout, mark,
  project, url, name, icon, favicon, repo, stack, cta url, adr, norm).
- Keep Markdown structure, links and their targets, image paths, code blocks,
  inline code, commands, file names and Hugo shortcodes ({{< ... >}}) as they
  are; translate the visible text and the title attribute of shortcodes.
- Never translate these names and keep their spelling: fruehlux, klarflux,
  halokline, WuffChat, Attention Matters, DogBot, Philipp.
- Do not add or drop content, notes or explanations."""


def sites() -> list[Path]:
    return sorted(p for p in (ROOT / "sites").iterdir() if (p / "content" / "de").is_dir())


def front(text: str) -> str:
    match = FRONT.match(text)
    return match.group(1) if match else ""


def fingerprint(source: Path) -> str:
    return hashlib.sha256(source.read_bytes()).hexdigest()[:16]


def recorded(target: Path) -> str | None:
    if not target.exists():
        return None
    match = re.search(r'^sourceHash: "?([0-9a-f]+)"?$', front(target.read_text("utf-8")), re.M)
    return match.group(1) if match else None


def by_hand(page: Path) -> bool:
    return page.exists() and bool(re.search(r"^translate: false$", front(page.read_text("utf-8")), re.M))


def pending() -> list[tuple[Path, Path]]:
    """German pages whose English page is missing or older than the source."""
    todo = []
    for site in sites():
        de, en = site / "content" / "de", site / "content" / "en"
        for source in sorted(de.rglob("*.md")):
            target = en / source.relative_to(de)
            if by_hand(source) or by_hand(target):
                continue
            if recorded(target) != fingerprint(source):
                todo.append((source, target))
    return todo


def with_hash(text: str, value: str, machine: bool = True) -> str:
    """Record the source fingerprint; mark machine translations for the footer note."""
    match = FRONT.match(text)
    if not match:
        raise ValueError("no front matter")
    body = MARK_LINES.sub("", match.group(1)).rstrip("\n")
    marks = f'sourceHash: "{value}"' + ("\nmachineTranslated: true" if machine else "")
    return f"---\n{body}\n{marks}\n---\n" + text[match.end() :]


def keys(text: str) -> list[str]:
    return re.findall(r"^([A-Za-z]\w*):", front(text), re.M)


def keep_own(text: str, target: Path) -> str:
    """Keep what an existing English page has of its own: address and search texts."""
    match = FRONT.match(text)
    if not target.exists() or not match:
        return text
    head, old = match.group(1), front(target.read_text("utf-8"))
    for key in ("slug", "seoTitle", "seoDescription"):
        own = re.search(rf"^{key}: .*$", old, re.M)
        if own:
            head = re.sub(rf"^{key}: .*$", lambda _: own.group(0), head, flags=re.M)
    return f"---\n{head}\n---\n" + text[match.end() :]


def glossary_keys(text: str) -> list[str]:
    return sorted(re.findall(r'\{\{<\s*g\s+"([^"]+)"', text))


def translate(text: str, key: str) -> str:
    payload = {"model": MODEL, "instructions": PROMPT, "input": text, "store": False}
    request = urllib.request.Request(
        API,
        data=json.dumps(payload).encode(),
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=300) as response:
        data = json.load(response)
    parts = [
        c["text"]
        for item in data.get("output", [])
        if item.get("type") == "message"
        for c in item.get("content", [])
        if c.get("type") == "output_text"
    ]
    result = "".join(parts).strip()
    result = re.sub(r"\A```\w*\n(.*)\n```\Z", r"\1", result, flags=re.S)
    return result + "\n"


def main() -> int:
    todo = pending()
    names = [str(t.relative_to(ROOT)) for _, t in todo]
    if "--check" in sys.argv[1:]:
        if todo:
            print(f"{len(todo)} English page(s) missing or outdated (run tools/translate.py):")
            print("\n".join(f"  {n}" for n in names))
            return 1
        print("English pages are up to date.")
        return 0
    if not todo:
        print("Nothing to translate.")
        return 0
    key = os.environ.get("OPENAI_API_KEY")
    if not key:
        print("OPENAI_API_KEY is not set.", file=sys.stderr)
        return 1
    for (source, target), name in zip(todo, names):
        text = source.read_text("utf-8")
        result = translate(text, key)
        if keys(result) != keys(text):
            print(f"{name}: front matter keys changed, not written", file=sys.stderr)
            return 1
        if glossary_keys(result) != glossary_keys(text):
            print(f"{name}: glossary links changed, not written", file=sys.stderr)
            return 1
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(with_hash(keep_own(result, target), fingerprint(source)), "utf-8")
        print(f"translated {name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
