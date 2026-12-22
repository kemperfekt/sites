"""Fail if a built site breaks the rules of the landing pages (ADR-0020 in fruehlux).

Checks every site in the given output directory (one folder per domain):

- every internal link and asset points to a file that exists, including the
  absolute canonical and hreflang links, which must stay on the site's origin;
- no page loads anything from another origin (no external scripts, styles,
  fonts or images), and no page uses inline scripts or style attributes,
  which the Content-Security-Policy would block;
- the only script is our own page counter, ``/js/count.js`` (hard rule 2);
- no page is built below /<lang>/projects/, where nginx redirects to the
  journal filter and would hide it;
- no URL was rejected by Hugo's escaping (``#ZgotmplZ``);
- every domain under sites/ is listed in deploy/nginx.conf.

Usage: ``python3 tools/check_sites.py <output-dir>``
"""

from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COUNTER = "/js/count.js"


class Collector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.refs: list[tuple[str, str]] = []
        self.problems: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if tag == "script" and values.get("src") != COUNTER:
            self.problems.append("script tag")
        if tag == "style":
            self.problems.append("inline style element")
        if "style" in values:
            self.problems.append(f"style attribute on <{tag}>")
        # Canonical and hreflang links must be absolute; they are checked
        # like internal links when they point to the site's own origin.
        if tag == "link" and values.get("rel") in ("canonical", "alternate"):
            tag = "link-self"
        for name in ("href", "src"):
            if values.get(name):
                self.refs.append((tag, values[name] or ""))


def resolve(site: Path, page: Path, ref: str) -> Path | None:
    path = ref.split("#", 1)[0].split("?", 1)[0]
    if not path:
        return None
    target = site / path.lstrip("/") if path.startswith("/") else page.parent / path
    if target.is_dir() or path.endswith("/"):
        target = target / "index.html"
    return target


def check_site(site: Path) -> list[str]:
    problems: list[str] = []
    for page in sorted(site.rglob("*.html")):
        rel = page.relative_to(site)
        collector = Collector()
        html = page.read_text(encoding="utf-8")
        if re.fullmatch(r"(de|en)/projects/[^/]+/index\.html", rel.as_posix()):
            problems.append(f"{site.name}/{rel}: hidden by the redirect in deploy/nginx.conf")
        if "ZgotmplZ" in html:
            problems.append(f"{site.name}/{rel}: URL rejected by Hugo's escaping (ZgotmplZ)")
        collector.feed(html)
        problems += [f"{site.name}/{rel}: {p}" for p in collector.problems]
        for tag, ref in collector.refs:
            if re.match(r"^(mailto:|tel:)", ref):
                continue
            if tag == "link-self":
                own = f"https://{site.name}/"
                if not ref.startswith(own):
                    problems.append(f"{site.name}/{rel}: canonical or hreflang link to {ref}")
                    continue
                if ref == own:
                    continue  # hreflang x-default: nginx answers / by language
                ref = "/" + ref[len(own) :]
            if re.match(r"^(https?:)?//", ref):
                if tag != "a":
                    problems.append(f"{site.name}/{rel}: external resource {ref}")
                continue
            target = resolve(site, page, ref)
            if target is not None and not target.exists():
                problems.append(f"{site.name}/{rel}: broken link {ref}")
    for css in sorted(site.rglob("*.css")):
        if re.search(r"@import|url\(\s*['\"]?(https?:)?//", css.read_text(encoding="utf-8")):
            problems.append(f"{site.name}/{css.relative_to(site)}: external CSS reference")
    return problems


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    out = Path(sys.argv[1])
    nginx = (ROOT / "deploy/nginx.conf").read_text()
    problems: list[str] = []
    domains = sorted(p.name for p in (ROOT / "sites").iterdir() if p.is_dir())
    for domain in domains:
        if not re.search(rf"^\s*{re.escape(domain)}\s+{re.escape(domain)};", nginx, re.MULTILINE):
            problems.append(f"{domain}: missing in deploy/nginx.conf")
        # A site with languages has its home pages under /<lang>/ (ADR-0026).
        if not any((out / domain).glob("index.html")) and not any((out / domain).glob("*/index.html")):
            problems.append(f"{domain}: not built")
            continue
        problems += check_site(out / domain)
    for problem in problems:
        print(problem)
    print(f"{len(domains)} sites checked, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
