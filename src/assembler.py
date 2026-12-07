
"""Ассемблер УВМ: перевод текста в промежуточное представление."""

import re
from typing import List, Dict, Any, Optional, Tuple, Callable

from src.isa import (
    OP_LOAD_CONST,
    OP_LOAD_MEM,
    OP_STORE_MEM,
    OP_MOD,
)


ARGS_COUNT_LOAD_CONST = 2
ARGS_COUNT_LOAD_MEM = 3
ARGS_COUNT_STORE_MEM = 2
ARGS_COUNT_MOD = 3


def _make_load_const(args: List[int]) -> Dict[str, Any]:
    """Формирует представление загрузки константы."""
    return {
        "op": "load_const",
        "A": OP_LOAD_CONST,
        "B": args[1],
        "C": args[0],
    }


def _make_load_mem(args: List[int]) -> Dict[str, Any]:
    """Формирует представление чтения из памяти."""
    return {
        "op": "load_mem",
        "A": OP_LOAD_MEM,
        "B": args[1],
        "C": args[0],
        "D": args[2],
    }


def _make_store_mem(args: List[int]) -> Dict[str, Any]:
    """Формирует представление записи в память."""
    return {
        "op": "store_mem",
        "A": OP_STORE_MEM,
        "B": args[1],
        "C": args[0],
    }


def _make_mod(args: List[int]) -> Dict[str, Any]:
    """Формирует представление операции взятия остатка."""
    return {
        "op": "mod",
        "A": OP_MOD,
        "B": args[1],
        "C": args[0],
        "D": args[2],
    }


HANDLERS = {
    "load_const": (
        _make_load_const,
        ARGS_COUNT_LOAD_CONST,
    ),
    "load_mem": (
        _make_load_mem,
        ARGS_COUNT_LOAD_MEM,
    ),
    "store_mem": (
        _make_store_mem,
        ARGS_COUNT_STORE_MEM,
    ),
    "mod": (
        _make_mod,
        ARGS_COUNT_MOD,
    ),
}


def _parse_arguments(raw_args: str) -> List[int]:
    """Преобразует текст аргументов в список чисел."""
    return [
        int(value.strip())
        for value in raw_args.split(",")
    ]


def _get_handler(
    cmd: str,
) -> Tuple[Callable, int]:
    """Возвращает обработчик команды и число аргументов."""
    if cmd not in HANDLERS:
        raise ValueError(f"Неизвестная команда: {cmd}")

    return HANDLERS[cmd]


def _validate_arguments(
    cmd: str,
    args: List[int],
    expected: int,
    line: str,
) -> None:
    """Проверяет количество аргументов команды."""
    if len(args) != expected:
        raise ValueError(
            f"Команда {cmd} требует {expected} аргументов: "
            f"{line}"
        )


def parse_asm_line(line: str) -> Optional[Dict[str, Any]]:
    """Разбирает одну строку ассемблера."""
    line = line.strip()

    if not line or line.startswith("#"):
        return None

    match = re.fullmatch(r"(\w+)\(([^()]*)\)", line)

    if not match:
        raise ValueError(
            f"Синтаксическая ошибка в строке: {line}"
        )

    cmd = match.group(1)
    args = _parse_arguments(match.group(2))
    handler, expected = _get_handler(cmd)

    _validate_arguments(cmd, args, expected, line)

    return handler(args)


def assemble(text: str) -> List[Dict[str, Any]]:
    """Преобразует текст программы в список команд."""
    ir = []

    for line in text.splitlines():
        parsed = parse_asm_line(line)

        if parsed is not None:
            ir.append(parsed)

    return ir
