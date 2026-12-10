"""Тесты интерпретатора и памяти: этап 3."""

import contextlib
import io
import unittest

from helpers import run_example
from uvm.decoder import decode
from uvm.encoder import encode
from uvm.interp_cli import main
from uvm.isa import Instruction
from uvm.machine import Machine
from uvm.memory import MachineError, Memory


class DecoderTest(unittest.TestCase):
    """Проверка декодирования машинного кода."""

    def test_round_trip(self):
        """Декодирование восстанавливает исходные команды."""
        program = [
            Instruction(3, 511),
            Instruction(0, 31),
            Instruction(6, 5),
            Instruction(5),
        ]
        for instruction in program:
            memory = Memory()
            memory.load(encode([instruction]))
            self.assertEqual(decode(memory, 0)[0], instruction)


class MachineTest(unittest.TestCase):
    """Проверка выполнения команд."""

    def test_copy_array(self):
        """Тестовая программа копирует массив."""
        expected = [11, 22, 33, 44, 55, 66]
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(run_example("copy_array", 300, 305), expected)
            self.assertEqual(run_example("copy_array", 400, 405), expected)

    def test_runtime_errors(self):
        """Ошибки выполнения вызывают MachineError."""
        programs = [
            bytes([0xE8]),
            bytes([0x2E]),
            bytes([0x07]),
            bytes([0x03]),
        ]
        for code in programs:
            with self.subTest(code=code):
                with self.assertRaises(MachineError):
                    Machine(code).run()

    def test_invalid_range(self):
        """Неверный диапазон дампа даёт код ошибки 1."""
        for start, end in (("5", "1"), ("-1", "5"), ("0", "100000")):
            with contextlib.redirect_stderr(io.StringIO()):
                code = main(["no.bin", "no.xml", start, end])
            self.assertEqual(code, 1)


if __name__ == "__main__":
    unittest.main()
