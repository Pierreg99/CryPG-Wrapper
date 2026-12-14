#!/usr/bin/env bash
# Verify wheel hashes in a fresh venv; no dependency resolution drift.
set -euo pipefail
lock="$(realpath "$1")"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
python3 -m venv "$tmp/venv"
"$tmp/venv/bin/python" -m pip download --disable-pip-version-check --require-hashes --only-binary=:all: -r "$lock" -d "$tmp/wheels"
"$tmp/venv/bin/python" -m pip install --disable-pip-version-check --no-index --find-links "$tmp/wheels" --require-hashes -r "$lock"
"$tmp/venv/bin/python" -m pip check
echo "Hash lock replay passed: $(basename "$lock")"
