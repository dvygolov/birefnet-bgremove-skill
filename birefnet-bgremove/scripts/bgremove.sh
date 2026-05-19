#!/usr/bin/env sh
set -eu

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)

if [ -n "${BGREMOVE_PYTHON:-}" ]; then
  PYTHON_EXE=$BGREMOVE_PYTHON
elif command -v python3 >/dev/null 2>&1; then
  PYTHON_EXE=python3
elif command -v python >/dev/null 2>&1; then
  PYTHON_EXE=python
else
  echo "Could not find Python. Set BGREMOVE_PYTHON or install Python 3." >&2
  exit 1
fi

exec "$PYTHON_EXE" "$SCRIPT_DIR/bgremove.py" "$@"
