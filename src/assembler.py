
"""Ассемблер УВМ: перевод текста в промежуточное представление.

Модуль разбирает команды ассемблера и формирует список
словарей с полями машинных инструкций.
"""

import re
from typing import List, Dict, Any, Optional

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
    """Формирует промежуточное представление загрузки константы."""
    return {
        "op": "load_const",
        "A": OP_LOAD_CONST,
        "B": args[1],
        "C": args[0],
    }


def _make_load_mem(args: List[int]) -> Dict[str, Any]:
    """Формирует промежуточное представление чтения из памяти."""
    return {
        "op": "load_mem",
        "A": OP_LOAD_MEM,
        "B": args[1],
        "C": args[0],
        "D": args[2],
    }


def _make_store_mem(args: List[int]) -> Dict[str, Any]:
    """Формирует промежуточное представление записи в память."""
    return {
        "op": "store_mem",
        "A": OP_STORE_MEM,
        "B": args[1],
        "C": args[0],
    }


def _make_mod(args: List[int]) -> Dict[str, Any]:
    """Формирует промежуточное представление операции остатка."""
    return {
        "op": "mod",
        "A": OP_MOD,
        "B": args[1],
        "C": args[0],
        "D": args[2],
    }


def parse_asm_line(line: str) -> Optional[Dict[str, Any]]:
    """Разбирает одну строку ассемблера в промежуточное представление."""
    line = line.strip()

    if not line or line.startswith("#"):
        return None

    match = re.fullmatch(r"(\w+)\(([^()]*)\)", line)

    if not match:
        raise ValueError(
            f"Синтаксическая ошибка в строке: {line}"
        )

    cmd = match.group(1)
    args = [
        int(value.strip())
        for value in match.group(2).split(",")
    ]

    handlers = {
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

    if cmd not in handlers:
        raise ValueError(f"Неизвестная команда: {cmd}")

    handler, expected_args = handlers[cmd]

    if len(args) != expected_args:
        raise ValueError(
            f"Команда {cmd} требует {expected_args} аргументов: "
            f"{line}"
        )

    return handler(args)


def assemble(text: str) -> List[Dict[str, Any]]:
    """Преобразует текст программы в список промежуточных команд."""
    ir = []

    for line in text.splitlines():
        parsed = parse_asm_line(line)

        if parsed is not None:
            ir.append(parsed)

    return ir
