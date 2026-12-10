"""Тесты ассемблера: этап 1."""

import contextlib
import io
import os
import unittest
from pathlib import Path

from uvm.assembler import AssemblerError, assemble
from uvm.asm_cli import main
from uvm.isa import SPECS_BY_OPCODE, Instruction

EXAMPLE = Path(__file__).parent.parent / "examples" / "spec_test.yaml"
SPEC_PROGRAM = [
    Instruction(3, 154),
    Instruction(0, 29),
    Instruction(6, 5),
    Instruction(5),
]


class SpecificationTest(unittest.TestCase):
    """Проверка соответствия тестам из спецификации УВМ."""

    def test_spec_program(self):
        """Поля совпадают с приведёнными в спецификации."""
        source = EXAMPLE.read_text(encoding="utf-8")
        self.assertEqual(assemble(source), SPEC_PROGRAM)

    def test_opcodes_are_unique(self):
        """Каждая команда находится по своему коду операции."""
        self.assertEqual(sorted(SPECS_BY_OPCODE), [0, 3, 5, 6])

    def test_cli_output(self):
        """В режиме тестирования выводятся поля и значения."""
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = main([str(EXAMPLE), os.devnull, "--test"])
        self.assertEqual(code, 0)
        self.assertEqual(
            output.getvalue().splitlines()[:4],
            ["A=3, B=154", "A=0, B=29", "A=6, B=5", "A=5"],
        )


class ValidationTest(unittest.TestCase):
    """Проверка обработки неверных программ."""

    def test_invalid_programs(self):
        """Неверная программа вызывает AssemblerError."""
        sources = [
            "op: le",
            "- le",
            "- op: jump",
            "- op: [le]",
            "- op: read",
            "- {op: le, value: 1}",
            "- {op: load_const, value: 512}",
            "- {op: load_const, value: -1}",
            "- {op: read, offset: 32}",
            "- {op: write, offset: true}",
            "- {op: write, offset: '5'}",
            "- [unclosed",
        ]
        for source in sources:
            with self.subTest(source=source):
                with self.assertRaises(AssemblerError):
                    assemble(source)

    def test_operand_limits(self):
        """Граничные значения операндов принимаются."""
        source = (
            "- {op: load_const, value: 511}\n"
            "- {op: read, offset: 31}\n"
        )
        self.assertEqual(
            assemble(source),
            [Instruction(3, 511), Instruction(0, 31)],
        )

    def test_missing_file(self):
        """Отсутствующий исходный файл даёт код ошибки 1."""
        errors = io.StringIO()
        with contextlib.redirect_stderr(errors):
            code = main(["no_such_file.yaml", "unused.bin"])
        self.assertEqual(code, 1)


if __name__ == "__main__":
    unittest.main()
