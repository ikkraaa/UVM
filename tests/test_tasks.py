"""Тесты тестовой задачи и примеров: этап 5."""

import contextlib
import io
import unittest

from helpers import run_example

EXPECTED = {
    "task_le224": [1, 1, 0, 1, 0, 1],
    "example1": [1, 0, 0, 1, 0, 0],
    "example2": [1, 1, 0, 1, 0, 1],
    "example3": [1, 1, 0, 1, 0, 1],
}


class TaskTest(unittest.TestCase):
    """Проверка дампов памяти программ из каталога examples."""

    def test_results(self):
        """Результирующий вектор совпадает с ожидаемым."""
        for name, expected in EXPECTED.items():
            with self.subTest(name=name):
                with contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(run_example(name, 400, 405), expected)


if __name__ == "__main__":
    unittest.main()
