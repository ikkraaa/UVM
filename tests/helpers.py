"""Общие функции тестов интерпретатора."""

import tempfile
import xml.etree.ElementTree as ElementTree
from pathlib import Path

from uvm import asm_cli, interp_cli

EXAMPLES = Path(__file__).parent.parent / "examples"


def run_example(name: str, start: int, end: int) -> list[int]:
    """Ассемблировать и выполнить пример, вернуть значения из дампа."""
    with tempfile.TemporaryDirectory() as directory:
        binary = Path(directory) / "program.bin"
        dump = Path(directory) / "dump.xml"
        source = EXAMPLES / f"{name}.yaml"
        assert not asm_cli.main([str(source), str(binary)])
        arguments = [str(binary), str(dump), str(start), str(end)]
        assert not interp_cli.main(arguments)
        root = ElementTree.parse(dump).getroot()
        return [int(cell.get("value")) for cell in root]
