"""Fail if the Hugo version or checksum in the Dockerfile differs from tools/tool-versions.env."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    env = dict(
        line.split("=", 1)
        for line in (ROOT / "tools/tool-versions.env").read_text().splitlines()
        if line and not line.startswith("#")
    )
    docker = (ROOT / "Dockerfile").read_text()
    found = dict(re.findall(r"^ARG (HUGO_\w+)=(\S+)$", docker, re.MULTILINE))
    expected = {"HUGO_VERSION": env["HUGO_VERSION"], "HUGO_SHA256": env["HUGO_SHA256_AMD64"]}
    wrong = [key for key, value in expected.items() if found.get(key) != value]
    if wrong:
        print(f"Dockerfile out of step with tools/tool-versions.env: {', '.join(wrong)}")
        return 1
    print("Dockerfile Hugo pin matches tools/tool-versions.env")
    return 0


if __name__ == "__main__":
    sys.exit(main())
