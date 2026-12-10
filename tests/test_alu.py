"""Тесты АЛУ: этап 4."""

import contextlib
import io
import unittest

from helpers import run_example
from uvm.encoder import encode
from uvm.isa import Instruction
from uvm.machine import Machine

RESULT = 500


class LessOrEqualTest(unittest.TestCase):
    """Проверка команды <=."""

    def test_operand_order(self):
        """Первым операндом является значение с вершины стека."""
        for first, second, expected in ((3, 7, 1), (7, 7, 1), (9, 7, 0)):
            program = [
                Instruction(3, RESULT),
                Instruction(3, second),
                Instruction(3, first),
                Instruction(5),
            ]
            machine = Machine(encode(program))
            machine.run()
            with self.subTest(first=first, second=second):
                self.assertEqual(machine.memory.read(RESULT), expected)
                self.assertEqual(machine.stack, [])

    def test_demo_program(self):
        """Тестовая программа сохраняет результаты в память."""
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(run_example("le_demo", 400, 402), [1, 1, 0])


if __name__ == "__main__":
    unittest.main()
