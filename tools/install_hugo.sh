#!/usr/bin/env bash
# Installs the pinned Hugo release into the given directory and refuses a file
# whose SHA-256 differs from tools/tool-versions.env.
# Usage: tools/install_hugo.sh <bin-dir>
set -euo pipefail
cd "$(dirname "$0")/.."
# shellcheck source=tool-versions.env
source tools/tool-versions.env
dest="${1:?usage: tools/install_hugo.sh <bin-dir>}"
case "$(uname -m)" in
  x86_64) arch=amd64 sum="$HUGO_SHA256_AMD64" ;;
  aarch64|arm64) arch=arm64 sum="$HUGO_SHA256_ARM64" ;;
  *) echo "unsupported architecture" >&2; exit 1 ;;
esac
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
curl -fsSL -o "$tmp/hugo.tar.gz" \
  "https://github.com/gohugoio/hugo/releases/download/v${HUGO_VERSION}/hugo_${HUGO_VERSION}_linux-${arch}.tar.gz"
echo "$sum  $tmp/hugo.tar.gz" | sha256sum -c -
mkdir -p "$dest"
tar -xzf "$tmp/hugo.tar.gz" -C "$dest" hugo
