"""Объединённая память команд и данных УВМ."""

MEMORY_SIZE = 1024


class MachineError(Exception):
    """Ошибка во время выполнения программы."""


class Memory:
    """Память УВМ: массив ячеек для команд и данных.

    Каждая ячейка хранит одно целое число. Программа загружается
    с адреса 0 по одному байту в ячейку.
    """

    def __init__(self) -> None:
        """Создать память, заполненную нулями."""
        self._cells = [0] * MEMORY_SIZE

    def load(self, code: bytes) -> None:
        """Загрузить машинный код в начало памяти."""
        if len(code) > MEMORY_SIZE:
            raise MachineError("Программа не помещается в память")
        self._cells[: len(code)] = code

    def read(self, address: int) -> int:
        """Прочитать значение ячейки."""
        self._check(address)
        return self._cells[address]

    def write(self, address: int, value: int) -> None:
        """Записать значение в ячейку."""
        self._check(address)
        self._cells[address] = value

    def _check(self, address: int) -> None:
        """Проверить, что адрес находится в пределах памяти."""
        if address not in range(MEMORY_SIZE):
            raise MachineError(f"Адрес вне памяти: {address}")
