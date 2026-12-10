"""Цикл интерпретации и выполнение команд УВМ."""

from uvm.decoder import decode
from uvm.isa import COMMANDS, Instruction
from uvm.memory import MachineError, Memory


class Machine:
    """Стековая виртуальная машина.

    Attributes:
        memory: Объединённая память команд и данных.
        stack: Стек операндов.
    """

    def __init__(self, code: bytes) -> None:
        """Загрузить программу в память."""
        self.memory = Memory()
        self.memory.load(code)
        self.stack: list[int] = []
        self._program_size = len(code)
        self._handlers = {
            COMMANDS["load_const"].opcode: self._load_const,
            COMMANDS["read"].opcode: self._read,
            COMMANDS["write"].opcode: self._write,
            COMMANDS["le"].opcode: self._less_or_equal,
        }

    def run(self) -> None:
        """Выполнить программу от первой команды до последней."""
        counter = 0
        while counter < self._program_size:
            instruction, size = decode(self.memory, counter)
            if counter + size > self._program_size:
                raise MachineError("Программа обрывается внутри команды")
            self._execute(instruction)
            counter += size

    def _execute(self, instruction: Instruction) -> None:
        """Выполнить одну команду."""
        handler = self._handlers.get(instruction.a)
        if handler is None:
            raise MachineError(f"Команда не поддерживается: {instruction.a}")
        handler(instruction)

    def _pop(self) -> int:
        """Снять значение с вершины стека."""
        if not self.stack:
            raise MachineError("Стек пуст")
        return self.stack.pop()

    def _load_const(self, instruction: Instruction) -> None:
        """Положить константу на стек."""
        self.stack.append(instruction.b)

    def _read(self, instruction: Instruction) -> None:
        """Прочитать значение из памяти на стек."""
        address = self._pop() + instruction.b
        self.stack.append(self.memory.read(address))

    def _write(self, instruction: Instruction) -> None:
        """Записать значение из стека в память."""
        value = self._pop()
        address = self._pop() + instruction.b
        self.memory.write(address, value)

    def _less_or_equal(self, _: Instruction) -> None:
        """Записать в память результат сравнения первый <= второй."""
        first = self._pop()
        second = self._pop()
        address = self._pop()
        self.memory.write(address, int(first <= second))
