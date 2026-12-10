#!/usr/bin/env sh
# Использование: ./run.sh [test | <source.yaml> <output.bin> [--test]]
set -e
cd_root=$(dirname "$0")
export PYTHONPATH="$cd_root/src"
export PYTHONDONTWRITEBYTECODE=1
PYTHON=${PYTHON:-python3}

if [ "$1" = "test" ]; then
    exec "$PYTHON" -m unittest discover -s "$cd_root/tests" -v
fi
exec "$PYTHON" -m uvm.cli "$@"
