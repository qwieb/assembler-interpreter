
"""Декодер машинного кода учебной виртуальной машины."""

from typing import Any, Dict, List, Tuple

from src.isa import (
    OP_LOAD_CONST,
    OP_LOAD_MEM,
    OP_STORE_MEM,
    OP_MOD,
)
from src.translator import FIELD_LAYOUTS


BIT_BASE = 2
BYTE_SIZE = 8
OPCODE_WIDTH = 6
MIN_OFFSET = 0

OPCODE_MASK = BIT_BASE ** OPCODE_WIDTH - 1

OPCODE_TO_OPERATION = {
    OP_LOAD_CONST: "load_const",
    OP_LOAD_MEM: "load_mem",
    OP_STORE_MEM: "store_mem",
    OP_MOD: "mod",
}


def decode_instruction(
    program: bytes,
    offset: int = MIN_OFFSET,
) -> Tuple[Dict[str, Any], int]:
    """Декодирует одну команду и возвращает её размер."""
    if type(program) is not bytes:
        raise TypeError("Программа должна иметь тип bytes")

    if type(offset) is not int or offset < MIN_OFFSET:
        raise ValueError("Некорректное смещение")

    if offset >= len(program):
        raise ValueError("Нет данных для декодирования")

    opcode = program[offset] & OPCODE_MASK
    operation = OPCODE_TO_OPERATION.get(opcode)

    if operation is None:
        raise ValueError(f"Неизвестный код операции: {opcode}")

    layout = FIELD_LAYOUTS[operation]
    bit_count = sum(width for _, width in layout)
    byte_count = (bit_count + BYTE_SIZE - 1) // BYTE_SIZE

    if offset + byte_count > len(program):
        raise ValueError("Недостаточно байтов для команды")

    packed = int.from_bytes(
        program[offset:offset + byte_count],
        byteorder="little",
    )

    command = {"op": operation}
    shift = MIN_OFFSET

    for field, width in layout:
        mask = BIT_BASE ** width - 1
        command[field] = (packed >> shift) & mask
        shift += width

    return command, byte_count


def decode_program(program: bytes) -> List[Dict[str, Any]]:
    """Декодирует всю машинную программу."""
    commands = []
    offset = MIN_OFFSET

    while offset < len(program):
        command, byte_count = decode_instruction(program, offset)
        commands.append(command)
        offset += byte_count

    return commands
