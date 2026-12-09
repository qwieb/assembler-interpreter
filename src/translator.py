
"""Транслятор промежуточного представления УВМ в машинный код."""

from typing import Any, Dict, List, Tuple


BIT_BASE = 2
BYTE_SIZE = 8
MIN_FIELD_VALUE = 0

FIELD_LAYOUTS = {
    "load_const": (
        ("A", 6),
        ("B", 17),
        ("C", 29),
    ),
    "load_mem": (
        ("A", 6),
        ("B", 29),
        ("C", 29),
        ("D", 16),
    ),
    "store_mem": (
        ("A", 6),
        ("B", 29),
        ("C", 29),
    ),
    "mod": (
        ("A", 6),
        ("B", 29),
        ("C", 29),
        ("D", 29),
    ),
}


def _get_layout(
    command: Dict[str, Any],
) -> Tuple[Tuple[str, int], ...]:
    """Возвращает описание полей машинной команды."""
    operation = command.get("op")

    if operation not in FIELD_LAYOUTS:
        raise ValueError(
            f"Неизвестная операция: {operation}"
        )

    return FIELD_LAYOUTS[operation]


def _validate_field(
    field: str,
    value: Any,
    width: int,
) -> None:
    """Проверяет тип и диапазон значения поля."""
    if type(value) is not int:
        raise ValueError(
            f"Поле {field} должно быть целым числом"
        )

    if value < MIN_FIELD_VALUE:
        raise ValueError(f"Поле {field} не может быть отрицательным")

    if value >= BIT_BASE ** width:
        raise ValueError(
            f"Поле {field} не помещается в {width} бит"
        )


def _pack_fields(
    command: Dict[str, Any],
    layout: Tuple[Tuple[str, int], ...],
) -> bytes:
    """Упаковывает поля команды в байты."""
    result = 0
    shift = 0

    for field, width in layout:
        value = command[field]
        _validate_field(field, value, width)
        result |= value << shift
        shift += width

    byte_count = (shift + BYTE_SIZE - 1) // BYTE_SIZE

    return result.to_bytes(
        byte_count,
        byteorder="little",
    )


def encode_instruction(command: Dict[str, Any]) -> bytes:
    """Преобразует одну IR-команду в машинный код."""
    layout = _get_layout(command)
    return _pack_fields(command, layout)


def translate(ir: List[Dict[str, Any]]) -> bytes:
    """Преобразует список IR-команд в машинный код."""
    result = bytearray()

    for command in ir:
        result.extend(encode_instruction(command))

    return bytes(result)
