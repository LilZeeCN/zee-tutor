#!/usr/bin/env bash
# Portable regression entrypoint; Python owns and cleans up temporary fixtures.
set -euo pipefail
script_dir="$(cd "$(dirname "$0")" && pwd)"
PYTHONDONTWRITEBYTECODE=1 python3 "$script_dir/test_lint.py"
