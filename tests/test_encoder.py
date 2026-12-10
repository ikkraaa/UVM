"""Тесты формирования машинного кода: этап 2."""

import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from uvm.asm_cli import main
from uvm.encoder import encode, encode_instruction, format_bytes
from uvm.isa import Instruction

EXAMPLE = Path(__file__).parent.parent / "examples" / "spec_test.yaml"
SPEC_CODE = bytes([0xD3, 0x04, 0xE8, 0x2E, 0x05])


class EncoderTest(unittest.TestCase):
    """Проверка кодирования команд."""

    def test_spec_commands(self):
        """Каждая команда совпадает с тестом из спецификации."""
        cases = [
            (Instruction(3, 154), bytes([0xD3, 0x04])),
            (Instruction(0, 29), bytes([0xE8])),
            (Instruction(6, 5), bytes([0x2E])),
            (Instruction(5), bytes([0x05])),
        ]
        for instruction, expected in cases:
            with self.subTest(instruction=instruction):
                self.assertEqual(encode_instruction(instruction), expected)

    def test_operand_limits(self):
        """Наибольшие операнды занимают все биты поля B."""
        program = [Instruction(3, 511), Instruction(6, 31)]
        self.assertEqual(encode(program), bytes([0xFB, 0x0F, 0xFE]))

    def test_format(self):
        """Байты выводятся в шестнадцатеричном виде."""
        self.assertEqual(format_bytes(bytes([5, 211])), "0x05, 0xD3")


class OutputFileTest(unittest.TestCase):
    """Проверка записи двоичного файла."""

    def setUp(self):
        """Создать временный каталог для результатов."""
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.directory = Path(directory.name)

    def run_assembler(self, *arguments):
        """Запустить ассемблер и вернуть код и вывод."""
        output = io.StringIO()
        errors = io.StringIO()
        with contextlib.redirect_stdout(output):
            with contextlib.redirect_stderr(errors):
                code = main([str(item) for item in arguments])
        return code, output.getvalue()

    def test_binary_file(self):
        """Файл содержит байты из спецификации, выводится размер."""
        target = self.directory / "program.bin"
        code, output = self.run_assembler(EXAMPLE, target, "--test")
        self.assertEqual(code, 0)
        self.assertEqual(target.read_bytes(), SPEC_CODE)
        self.assertIn("0xD3, 0x04, 0xE8, 0x2E, 0x05", output)
        self.assertIn("Размер двоичного файла: 5 байт", output)

    def test_unwritable_output(self):
        """Ошибка записи файла даёт код ошибки 1."""
        code, _ = self.run_assembler(EXAMPLE, self.directory)
        self.assertEqual(code, 1)


if __name__ == "__main__":
    unittest.main()
