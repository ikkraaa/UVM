"""Интерфейс командной строки интерпретатора."""

import argparse
import sys
from pathlib import Path

from uvm.dump import write_dump
from uvm.machine import Machine
from uvm.memory import MEMORY_SIZE, MachineError


def build_parser() -> argparse.ArgumentParser:
    """Создать разборщик аргументов командной строки."""
    parser = argparse.ArgumentParser(
        prog="uvm-run", description="Интерпретатор УВМ"
    )
    parser.add_argument("binary", type=Path, help="двоичный файл программы")
    parser.add_argument("dump", type=Path, help="XML-файл для дампа памяти")
    parser.add_argument("start", type=int, help="первый адрес дампа")
    parser.add_argument("end", type=int, help="последний адрес дампа")
    return parser


def main(argv: list[str] | None = None) -> int:
    """Выполнить программу и сохранить дамп памяти.

    Args:
        argv: Аргументы командной строки без имени программы.

    Returns:
        Код завершения: 0 при успехе, 1 при ошибке.
    """
    args = build_parser().parse_args(argv)
    memory_range = range(MEMORY_SIZE)
    valid = args.start in memory_range and args.end in memory_range
    if not valid or args.start > args.end:
        print("Ошибка: неверный диапазон адресов", file=sys.stderr)
        return 1
    try:
        machine = Machine(args.binary.read_bytes())
        machine.run()
        addresses = range(args.start, args.end + 1)
        write_dump(args.dump, machine.memory, addresses)
    except (OSError, MachineError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
