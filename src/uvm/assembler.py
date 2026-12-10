"""Разбор YAML-программы и трансляция в промежуточное представление."""

import yaml

from uvm.isa import COMMANDS, CommandSpec, Instruction

OPERATION_KEY = "op"


class AssemblerError(Exception):
    """Ошибка в тексте программы на языке ассемблера."""


def assemble(source: str) -> list[Instruction]:
    """Преобразовать текст программы в список команд.

    Args:
        source: Текст программы в формате YAML.

    Returns:
        Промежуточное представление программы.

    Raises:
        AssemblerError: Если программа составлена неверно.
    """
    try:
        document = yaml.safe_load(source)
    except yaml.YAMLError as error:
        raise AssemblerError(f"Некорректный YAML: {error}") from error
    if not isinstance(document, list):
        raise AssemblerError("Программа должна быть списком команд")
    return [
        _translate(item, number)
        for number, item in enumerate(document, start=1)
    ]


def _translate(item: object, number: int) -> Instruction:
    """Преобразовать один элемент списка в команду.

    Args:
        item: Элемент YAML-списка.
        number: Порядковый номер команды (для сообщений об ошибках).
    """
    if not isinstance(item, dict) or OPERATION_KEY not in item:
        raise AssemblerError(f"Команда {number}: нет поля 'op'")
    name = item[OPERATION_KEY]
    if not isinstance(name, str) or name not in COMMANDS:
        raise AssemblerError(f"Команда {number}: неизвестная операция {name}")
    spec = COMMANDS[name]
    _check_keys(item, spec, number)
    if spec.operand is None:
        return Instruction(spec.opcode)
    return Instruction(spec.opcode, _read_operand(item, spec, number))


def _check_keys(item: dict, spec: CommandSpec, number: int) -> None:
    """Проверить, что у команды указаны ровно нужные поля."""
    expected = {OPERATION_KEY}
    if spec.operand is not None:
        expected.add(spec.operand)
    if set(item) != expected:
        names = ", ".join(sorted(expected))
        raise AssemblerError(f"Команда {number}: ожидаются поля: {names}")


def _read_operand(item: dict, spec: CommandSpec, number: int) -> int:
    """Прочитать операнд и проверить, что он помещается в поле B."""
    value = item[spec.operand]
    limit = 1 << spec.operand_bits
    is_integer = isinstance(value, int) and not isinstance(value, bool)
    if not is_integer or value not in range(limit):
        raise AssemblerError(
            f"Команда {number}: '{spec.operand}' должно быть целым "
            f"числом от 0 до {limit - 1}"
        )
    return value
