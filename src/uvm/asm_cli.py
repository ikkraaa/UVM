"""Интерфейс командной строки ассемблера."""

import argparse
import sys
from pathlib import Path

from uvm.assembler import AssemblerError, assemble
from uvm.encoder import encode, format_bytes


def build_parser() -> argparse.ArgumentParser:
    """Создать разборщик аргументов командной строки."""
    parser = argparse.ArgumentParser(
        prog="uvm-asm", description="Ассемблер УВМ"
    )
    parser.add_argument("source", type=Path, help="исходный YAML-файл")
    parser.add_argument("output", type=Path, help="двоичный файл-результат")
    parser.add_argument(
        "--test",
        action="store_true",
        help="вывести поля команд и машинный код",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """Запустить ассемблер.

    Args:
        argv: Аргументы командной строки без имени программы.

    Returns:
        Код завершения: 0 при успехе, 1 при ошибке.
    """
    args = build_parser().parse_args(argv)
    try:
        program = assemble(args.source.read_text(encoding="utf-8"))
        code = encode(program)
        args.output.write_bytes(code)
    except (OSError, UnicodeError, AssemblerError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1
    if args.test:
        for instruction in program:
            print(instruction.fields())
        print(format_bytes(code))
    print(f"Ассемблировано команд: {len(program)}")
    print(f"Размер двоичного файла: {len(code)} байт")
    return 0


if __name__ == "__main__":
    sys.exit(main())
