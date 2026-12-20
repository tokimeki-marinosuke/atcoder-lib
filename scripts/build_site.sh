#!/usr/bin/env bash
# WindowsのPython版と同じ処理でコピー・検査・ビルドする。
set -euo pipefail
cd "$(dirname "$0")/.."
exec python -X utf8 scripts/build_site.py "$@"
