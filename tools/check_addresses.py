"""Check published addresses against a running image: nothing that worked may break.

Requests from the server, with the site's host name:

- every address in the sitemaps: 200 without a redirect;
- every old address in ``deploy/moved.txt``: one permanent redirect (301) to
  the address named there, which answers 200; ``-`` instead of a new address
  marks a page removed on purpose without a successor (404);
- with ``--before <dir>``, a Hugo build of the state before the change: every
  page of that build still answers 200, directly or after one 301.

Usage: python3 tools/check_addresses.py <base-url> <host> [--before <dir>]
"""

from __future__ import annotations

import http.client
import re
import sys
from pathlib import Path
from typing import Callable
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
MOVED = ROOT / "deploy" / "moved.txt"

# Answers a path with (status, location, body).
Fetch = Callable[[str], tuple[int, str, str]]


def server(base: str, host: str) -> Fetch:
    address = urlsplit(base).netloc

    def fetch(path: str) -> tuple[int, str, str]:
        connection = http.client.HTTPConnection(address, timeout=10)
        try:
            connection.request("GET", path, headers={"Host": host})
            response = connection.getresponse()
            body = response.read().decode("utf-8", "replace")
            return response.status, response.getheader("Location") or "", body
        finally:
            connection.close()

    return fetch


def read_moved(text: str) -> list[tuple[str, str]]:
    lines = [line.split() for line in text.splitlines() if line.strip() and not line.startswith("#")]
    return [(old, new) for old, new in lines]


def pages(build: Path) -> list[str]:
    """Addresses of all pages in a Hugo build."""
    found = (p.parent.relative_to(build).as_posix() for p in build.rglob("index.html"))
    return sorted("/" if path == "." else f"/{path}/" for path in found)


def sitemap_paths(fetch: Fetch, host: str, path: str = "/sitemap.xml") -> list[str]:
    status, _, body = fetch(path)
    if status != 200:
        return [path]  # reported as a broken address by the caller
    paths = [loc.removeprefix(f"https://{host}") for loc in re.findall(r"<loc>(.*?)</loc>", body)]
    if "<sitemapindex" in body:
        return [entry for child in paths for entry in sitemap_paths(fetch, host, child)]
    return paths


def check(fetch: Fetch, host: str, moved: list[tuple[str, str]], before: list[str]) -> list[str]:
    problems = []
    listed = sitemap_paths(fetch, host)
    if not listed:
        problems.append("the sitemap is empty")
    for path in listed:
        status, _, _ = fetch(path)
        if status != 200:
            problems.append(f"sitemap address {path}: {status}, expected 200")
    for old, new in moved:
        status, location, _ = fetch(old)
        if new == "-":
            if status != 404:
                problems.append(f"removed address {old}: {status}, expected 404")
        elif (status, location) != (301, new):
            problems.append(f"moved address {old}: {status} {location}, expected 301 {new}".replace("  ", " "))
        elif (status := fetch(new)[0]) != 200:
            problems.append(f"moved address {old}: target {new} answers {status}")
    removed = {old for old, new in moved if new == "-"}
    for path in before:
        if path in removed:
            continue
        status, location, _ = fetch(path)
        if status == 301:
            status = fetch(location)[0]
        if status != 200:
            problems.append(
                f"published address {path} is gone ({status}): keep it, or add a redirect to an "
                "equivalent page in deploy/nginx.conf and deploy/moved.txt"
            )
    return problems


def main(argv: list[str]) -> int:
    if len(argv) not in (2, 4) or (len(argv) == 4 and argv[2] != "--before"):
        print(__doc__)
        return 2
    base, host = argv[:2]
    before = pages(Path(argv[3])) if len(argv) == 4 else []
    if len(argv) == 4 and not before:
        print(f"No pages in {argv[3]}.")
        return 1
    moved = read_moved(MOVED.read_text("utf-8"))
    problems = check(server(base, host), host, moved, before)
    print("\n".join(problems), end="\n" if problems else "")
    print(f"{host}: {len(moved)} moved and {len(before)} earlier addresses checked, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
