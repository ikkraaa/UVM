"""Описание системы команд УВМ и промежуточного представления."""

from dataclasses import dataclass

OPCODE_BITS = 3


@dataclass(frozen=True)
class CommandSpec:
    """Описание одной команды УВМ.

    Attributes:
        opcode: Значение поля A (код операции).
        size: Размер команды в байтах.
        operand: Имя операнда в языке ассемблера или None.
        operand_bits: Разрядность поля B (0, если поля нет).
    """

    opcode: int
    size: int
    operand: str | None = None
    operand_bits: int = 0


@dataclass(frozen=True)
class Instruction:
    """Команда в промежуточном представлении.

    Attributes:
        a: Поле A (код операции).
        b: Поле B или None, если у команды нет операнда.
    """

    a: int
    b: int | None = None

    def fields(self) -> str:
        """Вернуть поля в формате тестов спецификации УВМ."""
        if self.b is None:
            return f"A={self.a}"
        return f"A={self.a}, B={self.b}"


COMMANDS: dict[str, CommandSpec] = {
    "load_const": CommandSpec(3, 2, "value", 9),
    "read": CommandSpec(0, 1, "offset", 5),
    "write": CommandSpec(6, 1, "offset", 5),
    "le": CommandSpec(5, 1),
}

SPECS_BY_OPCODE: dict[int, CommandSpec] = {
    spec.opcode: spec for spec in COMMANDS.values()
}
