"""Перевод машинного кода в промежуточное представление."""

from uvm.isa import OPCODE_BITS, SPECS_BY_OPCODE, Instruction
from uvm.memory import MachineError, Memory

OPCODE_MASK = (1 << OPCODE_BITS) - 1
BYTE_BITS = 8


def decode(memory: Memory, address: int) -> tuple[Instruction, int]:
    """Прочитать и декодировать команду по заданному адресу.

    Args:
        memory: Память с загруженной программой.
        address: Адрес первого байта команды.

    Returns:
        Команда и её размер в байтах.

    Raises:
        MachineError: Если код операции неизвестен.
    """
    opcode = memory.read(address) & OPCODE_MASK
    if opcode not in SPECS_BY_OPCODE:
        raise MachineError(f"Неизвестный код операции: {opcode}")
    spec = SPECS_BY_OPCODE[opcode]
    word = 0
    for index in range(spec.size):
        word |= memory.read(address + index) << (index * BYTE_BITS)
    if spec.operand is None:
        return Instruction(opcode), spec.size
    return Instruction(opcode, word >> OPCODE_BITS), spec.size
