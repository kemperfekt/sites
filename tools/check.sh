#!/usr/bin/env bash
# Runs the same checks locally and in CI.
#
# Usage: tools/check.sh [revision-range]
# Needs hugo on the PATH (tools/install_hugo.sh). The commit hygiene check
# covers the given range, by default origin/main..HEAD when origin/main exists.
# Secret scanning (gitleaks) and the image smoke test run in CI only.
set -euo pipefail
cd "$(dirname "$0")/.."

echo "== Build sites (Hugo)"
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
for dir in sites/*/; do
  site=$(basename "$dir")
  hugo --source "$dir" --minify --quiet --panicOnWarning --destination "$out/$site"
done

echo "== Site rules (links, no external resources, nginx hosts)"
python3 tools/check_sites.py "$out"

echo "== Glossary links (first use of each term)"
python3 tools/link_glossary.py --check

echo "== Editorial inventory (sources, fixed dates and addresses, length, review)"
python3 tools/check_editorial.py

echo "== English pages (informational; binding for ready pull requests in CI)"
python3 tools/translate.py --check || true

echo "== Tool tests"
python3 -m unittest discover -s tools -p 'test_*.py'

echo "== Red flags (changed content; terms from SITES_RED_FLAGS or .redflags)"
python3 tools/check_red_flags.py || true

echo "== Hugo pin (Dockerfile)"
python3 tools/check_dockerfile_hugo.py

echo "== Action pins (commit SHA)"
python3 tools/check_action_pins.py

range="${1:-}"
if [ -z "$range" ] && git rev-parse --verify --quiet origin/main >/dev/null; then
  range="origin/main..HEAD"
fi
if [ -n "$range" ]; then
  echo "== Commit hygiene ($range)"
  python3 tools/check_commit_hygiene.py "$range"
fi
