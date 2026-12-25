"""Link the first use of each glossary term in German journal posts and entries.

Glossary entries live in sites/<site>/content/de/glossar/<key>.md; their front
matter lists the spellings to look for under ``match``. In every German journal
post and glossary entry, the first use of a term in running text becomes
``{{< g "key" >}}text{{< /g >}}``. Headings, code, links, shortcodes and the
front matter are left alone, and an entry never links to itself. Pages maintained by
hand (``translate: false``) are never changed, in either language.

A new link does not change the text. If the English page was up to date, it stays
the reviewed text: it gets the same link (by the entry's English spellings,
``matchEn``) and the new fingerprint of its source, so it is not translated again.

Usage: ``python3 tools/link_glossary.py`` rewrites the files;
``--check`` only reports files that miss a link and fails (used by check.sh).
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import translate

ROOT = Path(__file__).resolve().parent.parent
FRONT = re.compile(r"\A---\n(.*?)\n---\n", re.S)
# Spans inside a line that must not be touched: inline code, links, shortcodes
# (a whole paired glossary shortcode), bold labels and bare URLs.
PROTECTED = re.compile(
    r"\{\{<\s*g\s[^>]*>\}\}.*?\{\{<\s*/g\s*>\}\}"
    r"|\{\{<.*?>\}\}"
    r"|`[^`]*`"
    r"|!?\[[^\]]*\]\([^)]*\)"
    r"|https?://\S+"
)


def entries(glossary: Path) -> dict[str, list[str]]:
    """Key -> spellings, from the front matter key ``match``."""
    terms: dict[str, list[str]] = {}
    for path in sorted(glossary.glob("*.md")):
        if path.name == "_index.md":
            continue
        front = FRONT.match(path.read_text("utf-8"))
        match = re.search(r"^match: (\[.*\])$", front.group(1) if front else "", re.M)
        if match:
            terms[path.stem] = json.loads(match.group(1))
    return terms


def english(path: Path) -> list[str]:
    """English spellings of an entry, from the front matter key ``matchEn``."""
    front = FRONT.match(path.read_text("utf-8"))
    match = re.search(r"^matchEn: (\[.*\])$", front.group(1) if front else "", re.M)
    return json.loads(match.group(1)) if match else []


def pattern(spellings: list[str]) -> re.Pattern[str]:
    words = "|".join(re.escape(s) for s in sorted(spellings, key=len, reverse=True))
    # Whole words; a German compound like "Kubernetes-Cluster" still links the
    # term, a number like "ADR-0020" does not.
    return re.compile(rf"(?<![\w-])({words})(?!\w|-\d)")


def link(text: str, terms: dict[str, list[str]], own: str | None = None) -> str:
    front = FRONT.match(text)
    head, body = (text[: front.end()], text[front.end() :]) if front else ("", text)
    for key, spellings in terms.items():
        if key == own or f'{{{{< g "{key}" >}}}}' in body:
            continue
        body = _first(body, key, pattern(spellings))
    return head + body


def _first(body: str, key: str, regex: re.Pattern[str]) -> str:
    lines = body.split("\n")
    fence = False
    for i, line in enumerate(lines):
        if line.lstrip().startswith("```"):
            fence = not fence
            continue
        if fence or line.lstrip().startswith("#"):
            continue
        spans = [m.span() for m in PROTECTED.finditer(line)]
        for m in regex.finditer(line):
            if any(a <= m.start() < b for a, b in spans):
                continue
            lines[i] = (
                line[: m.start()] + f'{{{{< g "{key}" >}}}}{m.group(1)}{{{{< /g >}}}}' + line[m.end() :]
            )
            return "\n".join(lines)
    return body


def follow(source: Path, target: Path, new: str, terms: dict[str, list[str]], own: str | None) -> None:
    """Write the linked German text and keep a current English page current."""
    current = not translate.by_hand(target) and translate.recorded(target) == translate.fingerprint(source)
    old = source.read_text("utf-8")
    source.write_text(new, "utf-8")
    if not current:
        return
    added = {k: v for k, v in terms.items() if f'{{{{< g "{k}" >}}}}' in new and f'{{{{< g "{k}" >}}}}' not in old}
    text = link(target.read_text("utf-8"), added, own)
    value = translate.fingerprint(source)
    target.write_text(re.sub(r'^sourceHash: .*$', f'sourceHash: "{value}"', text, count=1, flags=re.M), "utf-8")


def targets(site: Path) -> list[tuple[Path, str | None]]:
    de = site / "content" / "de"
    posts = [(p, None) for p in sorted((de / "journal").glob("*.md")) if p.name != "_index.md"]
    glossary = [(p, p.stem) for p in sorted((de / "glossar").glob("*.md")) if p.name != "_index.md"]
    return [(path, own) for path, own in posts + glossary if not by_hand(path)]


def by_hand(path: Path) -> bool:
    front = FRONT.match(path.read_text("utf-8"))
    return bool(front and re.search(r"^translate: false$", front.group(1), re.M))


def main(argv: list[str]) -> int:
    check = "--check" in argv
    missing = []
    for site in sorted((ROOT / "sites").iterdir()):
        glossary = site / "content" / "de" / "glossar"
        if not glossary.is_dir():
            continue
        terms = entries(glossary)
        terms_en = {key: english(glossary / f"{key}.md") for key in terms}
        terms_en = {key: spellings for key, spellings in terms_en.items() if spellings}
        for path, own in targets(site):
            text = path.read_text("utf-8")
            new = link(text, terms, own)
            if new != text:
                missing.append(path.relative_to(ROOT))
                if not check:
                    target = site / "content" / "en" / path.relative_to(site / "content" / "de")
                    follow(path, target, new, terms_en, own)
    if check and missing:
        for path in missing:
            print(f"{path}: glossary term used without a link (run tools/link_glossary.py)")
        return 1
    print(f"Glossary links: {len(missing)} file(s) {'need links' if check else 'updated'}.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
