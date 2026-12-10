"""Сохранение дампа памяти в формате XML."""

import xml.etree.ElementTree as ElementTree
from pathlib import Path

from uvm.memory import Memory


def write_dump(path: Path, memory: Memory, addresses: range) -> None:
    """Записать значения ячеек из диапазона в XML-файл.

    Args:
        path: Путь к файлу дампа.
        memory: Память виртуальной машины.
        addresses: Адреса выводимых ячеек.
    """
    root = ElementTree.Element("memory")
    for address in addresses:
        ElementTree.SubElement(
            root,
            "cell",
            address=str(address),
            value=str(memory.read(address)),
        )
    ElementTree.indent(root)
    tree = ElementTree.ElementTree(root)
    tree.write(path, encoding="utf-8", xml_declaration=True)
