"""Преобразование промежуточного представления в машинный код."""

from uvm.isa import OPCODE_BITS, SPECS_BY_OPCODE, Instruction

BYTE_ORDER = "little"


def encode_instruction(instruction: Instruction) -> bytes:
    """Закодировать одну команду.

    Поле A занимает младшие биты, поле B располагается сразу за ним.
    Байты команды записываются начиная с младшего.

    Args:
        instruction: Команда в промежуточном представлении.

    Returns:
        Машинный код команды.
    """
    size = SPECS_BY_OPCODE[instruction.a].size
    operand = instruction.b or 0
    word = instruction.a | (operand << OPCODE_BITS)
    return word.to_bytes(size, BYTE_ORDER)


def encode(program: list[Instruction]) -> bytes:
    """Закодировать программу целиком."""
    return b"".join(encode_instruction(item) for item in program)


def format_bytes(code: bytes) -> str:
    """Представить байты в формате тестов спецификации УВМ."""
    return ", ".join(f"0x{byte:02X}" for byte in code)
