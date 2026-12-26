"""Fail if a built site breaks the rules of the landing pages (ADR-0020 in fruehlux).

Checks every site in the given output directory (one folder per domain):

- every internal link and asset points to a file that exists, including the
  absolute canonical and hreflang links, which must stay on the site's origin;
- a link to a passage (``#id``) finds it on the target page, and the passage is
  visible there: on a project page only the tab itself or a passage in the first
  tab opens by its address;
- no page loads anything from another origin (no external scripts, styles,
  fonts or images), and no page uses inline scripts or style attributes,
  which the Content-Security-Policy would block;
- the only script is our own page counter, ``/js/count.js`` (hard rule 2);
- no page is built below /<lang>/projects/, where nginx redirects to the
  journal filter and would hide it;
- no URL was rejected by Hugo's escaping (``#ZgotmplZ``);
- every domain under sites/ is listed in deploy/nginx.conf;
- search engines get consistent signals: every page names itself as canonical,
  language versions name themselves and each other (hreflang) and the English
  page as x-default, the sitemaps list
  exactly the pages without ``noindex``, and robots.txt names the sitemap and
  does not shut out everyone;
- every page without ``noindex`` has a title and a description for search
  results that no other page of its language shares;
- the invitation to get in touch stands exactly once after every journal post,
  on the applications and on the questions page and nowhere else, and its mail
  draft names the page by its canonical address, without query or fragment.

Usage: ``python3 tools/check_sites.py <output-dir>``
"""

from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
INVITED = re.compile(r"(de|en)/(journal/\d{4}-\d\d-\d\d-[^/]+|projekte|projects|fragen|questions)/index\.html")
COUNTER = "/js/count.js"


class Collector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.refs: list[tuple[str, str]] = []
        self.problems: list[str] = []
        self.canonical = ""
        self.alternates: dict[str, str] = {}
        self.noindex = False
        self.title = ""
        self.description = ""
        self.in_title = False
        self.ids: dict[str, str] = {}  # id -> tab around it, "" outside of tabs
        self.sections: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        self.in_title = tag == "title" and not self.title
        if tag == "meta" and values.get("name") == "description":
            self.description = values.get("content") or ""
        name = values.get("id") or ""
        if name:
            self.ids[name] = next((pane for pane in reversed(self.sections) if pane), "")
        if tag == "section":
            self.sections.append(name if "pane" in (values.get("class") or "").split() else "")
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
            if values["rel"] == "canonical":
                self.canonical = values.get("href") or ""
            elif values.get("hreflang"):
                self.alternates[values["hreflang"] or ""] = values.get("href") or ""
        if tag == "meta" and values.get("name") == "robots":
            self.noindex = "noindex" in (values.get("content") or "")
        for name in ("href", "src"):
            if values.get(name):
                self.refs.append((tag, values[name] or ""))

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title += data

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self.in_title = False
        if tag == "section" and self.sections:
            self.sections.pop()


def resolve(site: Path, page: Path, ref: str) -> Path | None:
    path = ref.split("#", 1)[0].split("?", 1)[0]
    if not path:
        return None
    target = site / path.lstrip("/") if path.startswith("/") else page.parent / path
    if target.is_dir() or path.endswith("/"):
        target = target / "index.html"
    return target


def check_passage(target: Collector, name: str) -> str | None:
    if name not in target.ids:
        return "does not exist"
    if target.ids[name] not in ("", "overview"):
        return f"is hidden in the tab {target.ids[name]}"
    return None


def check_site(site: Path) -> list[str]:
    problems: list[str] = []
    parsed: dict[Path, Collector] = {}

    def parse(page: Path) -> Collector:
        if page not in parsed:
            parsed[page] = Collector()
            parsed[page].feed(page.read_text(encoding="utf-8"))
        return parsed[page]

    for page in sorted(site.rglob("*.html")):
        rel = page.relative_to(site)
        collector = parse(page)
        html = page.read_text(encoding="utf-8")
        if re.fullmatch(r"(de|en)/projects/[^/]+/index\.html", rel.as_posix()):
            problems.append(f"{site.name}/{rel}: hidden by the redirect in deploy/nginx.conf")
        if "ZgotmplZ" in html:
            problems.append(f"{site.name}/{rel}: URL rejected by Hugo's escaping (ZgotmplZ)")
        problems += [f"{site.name}/{rel}: {p}" for p in collector.problems]
        for tag, ref in collector.refs:
            if re.match(r"^(mailto:|tel:)", ref):
                continue
            if tag == "link-self":
                own = f"https://{site.name}/"
                if not ref.startswith(own):
                    problems.append(f"{site.name}/{rel}: canonical or hreflang link to {ref}")
                    continue
                ref = "/" + ref[len(own) :]
            if re.match(r"^(https?:)?//", ref):
                if tag != "a":
                    problems.append(f"{site.name}/{rel}: external resource {ref}")
                continue
            target = resolve(site, page, ref)
            if target is not None and not target.exists():
                problems.append(f"{site.name}/{rel}: broken link {ref}")
                continue
            passage = unquote(ref.partition("#")[2])
            if passage and (target or page).suffix == ".html":
                if problem := check_passage(parse(target or page), passage):
                    problems.append(f"{site.name}/{rel}: passage {ref} {problem}")
    for css in sorted(site.rglob("*.css")):
        if re.search(r"@import|url\(\s*['\"]?(https?:)?//", css.read_text(encoding="utf-8")):
            problems.append(f"{site.name}/{css.relative_to(site)}: external CSS reference")
    return problems


def check_invitation(site: Path) -> list[str]:
    """One invitation with a complete mail draft per page that has to carry one."""
    problems: list[str] = []
    for page in sorted(site.rglob("index.html")):
        rel = page.relative_to(site).as_posix()
        collector = Collector()
        collector.feed(page.read_text(encoding="utf-8"))
        drafts = [ref for _, ref in collector.refs if ref.startswith("mailto:") and "?" in ref]
        expected = 1 if INVITED.fullmatch(rel) else 0
        if len(drafts) != expected:
            problems.append(f"{site.name}/{rel}: {len(drafts)} invitations with a mail draft, expected {expected}")
        for draft in drafts:
            query = urlsplit(draft).query
            fields = parse_qs(query)
            # Mail programs show a plus sign as it is, only %20 is a space (RFC 6068).
            if "+" in query or set(fields) != {"subject", "body"}:
                problems.append(f"{site.name}/{rel}: mail draft is not encoded correctly")
            elif collector.canonical not in fields["body"][0].split("\r\n"):
                problems.append(f"{site.name}/{rel}: mail draft does not name the page")
    return problems


def sitemap_urls(site: Path, name: str = "sitemap.xml") -> set[str]:
    text = (site / name).read_text(encoding="utf-8") if (site / name).is_file() else ""
    urls = set(re.findall(r"<loc>(.*?)</loc>", text))
    if "<sitemapindex" in text:
        own = f"https://{site.name}/"
        return {url for child in urls for url in sitemap_urls(site, child.removeprefix(own))}
    return urls


def check_search(site: Path) -> list[str]:
    """Canonical, hreflang, sitemap and robots.txt must not contradict each other."""
    problems: list[str] = []
    pages: dict[str, Collector] = {}
    for page in sorted(site.rglob("index.html")):
        path = page.parent.relative_to(site).as_posix()
        url = f"https://{site.name}/" + ("" if path == "." else f"{path}/")
        pages[url] = Collector()
        pages[url].feed(page.read_text(encoding="utf-8"))
    for url, page in pages.items():
        if page.canonical != url:
            problems.append(f"{url}: canonical is {page.canonical or 'missing'}")
        versions = {lang: href for lang, href in page.alternates.items() if lang != "x-default"}
        if versions and url not in versions.values():
            problems.append(f"{url}: hreflang does not name the page itself")
        fallback = page.alternates.get("x-default")
        if len(versions) > 1 and fallback != versions.get("en"):
            problems.append(f"{url}: x-default is {fallback or 'missing'}, expected the English page")
        for lang, href in versions.items():
            if href not in pages or url not in pages[href].alternates.values():
                problems.append(f"{url}: hreflang {lang} is not returned by {href}")
    listed = sitemap_urls(site)
    indexable = {url for url, page in pages.items() if not page.noindex}
    problems += [f"{url}: missing in the sitemap" for url in sorted(indexable - listed)]
    problems += [f"{url}: in the sitemap, but noindex or not built" for url in sorted(listed - indexable)]
    robots = site / "robots.txt"
    lines = robots.read_text(encoding="utf-8").splitlines() if robots.is_file() else []
    if f"Sitemap: https://{site.name}/sitemap.xml" not in lines:
        problems.append(f"{site.name}/robots.txt: does not name the sitemap")
    rules = [line.strip().lower() for line in lines if line.strip() and not line.startswith("#")]
    if any(pair == ("user-agent: *", "disallow: /") for pair in zip(rules, rules[1:])):
        problems.append(f"{site.name}/robots.txt: shuts out all search engines")
    return problems


def check_search_texts(site: Path) -> list[str]:
    """Pages of one language that share a title or description look the same in search results."""
    problems: list[str] = []
    seen: dict[tuple[str, str, str], str] = {}
    for page in sorted(site.rglob("index.html")):
        rel = page.relative_to(site).as_posix()
        text = page.read_text(encoding="utf-8")
        collector = Collector()
        collector.feed(text)
        if collector.noindex or 'http-equiv="refresh"' in text or "http-equiv=refresh" in text:
            continue
        for kind, value in (("title", collector.title), ("description", collector.description)):
            if not value:
                problems.append(f"{site.name}/{rel}: no {kind} for search results")
                continue
            first = seen.setdefault((rel.split("/")[0], kind, value), rel)
            if first != rel:
                problems.append(f"{site.name}/{rel}: same {kind} as {first}")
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
        for check in (check_site, check_search, check_search_texts, check_invitation):
            problems += check(out / domain)
    for problem in problems:
        print(problem)
    print(f"{len(domains)} sites checked, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
