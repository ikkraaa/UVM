#!/usr/bin/env sh
# Использование: ./run.sh test | asm <source.yaml> <out.bin> [--test] |
#                run <program.bin> <dump.xml> <start> <end>
set -e
cd_root=$(dirname "$0")
export PYTHONPATH="$cd_root/src"
export PYTHONDONTWRITEBYTECODE=1
PYTHON=${PYTHON:-python3}

command=$1
[ "$#" -gt 0 ] && shift
case "$command" in
    test) exec "$PYTHON" -m unittest discover -s "$cd_root/tests" -v ;;
    asm) exec "$PYTHON" -m uvm.asm_cli "$@" ;;
    run) exec "$PYTHON" -m uvm.interp_cli "$@" ;;
    *) echo "Использование: $0 test|asm|run [аргументы]" >&2; exit 2 ;;
esac
