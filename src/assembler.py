"""Ассемблер для УВМ: перевод текста в промежуточное представление."""
import re
from typing import List, Dict, Any, Optional
from src.isa import (
    OP_LOAD_CONST, OP_LOAD_MEM, OP_STORE_MEM, OP_MOD
)

# Константы для количества аргументов (устраняем магические числа)
ARGS_COUNT_LOAD_CONST = 2
ARGS_COUNT_LOAD_MEM = 3
ARGS_COUNT_STORE_MEM = 2
ARGS_COUNT_MOD = 3

def _make_load_const(args: List[int]) -> Dict[str, Any]:
    """Формирует IR для load_const."""
    return {
        'op': 'load_const',
        'A': OP_LOAD_CONST,
        'B': args[1],
        'C': args[0]
    }

def _make_load_mem(args: List[int]) -> Dict[str, Any]:
    """Формирует IR для load_mem."""
    return {
        'op': 'load_mem',
        'A': OP_LOAD_MEM,
        'B': args[1],
        'C': args[0],
        'D': args[2]
    }

def _make_store_mem(args: List[int]) -> Dict[str, Any]:
    """Формирует IR для store_mem."""
    return {
        'op': 'store_mem',
        'A': OP_STORE_MEM,
        'B': args[0],
        'C': args[1]
    }

def _make_mod(args: List[int]) -> Dict[str, Any]:
    """Формирует IR для операции взятия остатка."""
    return {
        'op': 'mod',
        'A': OP_MOD,
        'B': args[1],
        'C': args[0],
        'D': args[2]
    }

def parse_asm_line(line: str) -> Optional[Dict[str, Any]]:
    """Парсит одну строку ассемблера в словарь IR."""
    line = line.strip()
    if not line or line.startswith('#'):
        return None
        
    match = re.match(r"(\w+)\(([^)]+)\)", line)
    if not match:
        raise ValueError(f"Синтаксическая ошибка в строке: {line}")
        
    cmd = match.group(1)
    args = [int(x.strip()) for x in match.group(2).split(',')]
    
    handlers = {
        'load_const': (_make_load_const, ARGS_COUNT_LOAD_CONST),
        'load_mem': (_make_load_mem, ARGS_COUNT_LOAD_MEM),
        'store_mem': (_make_store_mem, ARGS_COUNT_STORE_MEM),
        'mod': (_make_mod, ARGS_COUNT_MOD),
    }
    
    if cmd not in handlers:
        raise ValueError(f"Неизвестная команда: {cmd}")
        
    handler, expected_args = handlers[cmd]
    if len(args) != expected_args:
        raise ValueError(f"Команда {cmd} требует {expected_args} аргументов: {line}")
        
    return handler(args)

def assemble(text: str) -> List[Dict[str, Any]]:
    """Превращает весь текст программы в список IR-команд."""
    ir = []
    for line in text.splitlines():
        parsed = parse_asm_line(line)
        if parsed:
            ir.append(parsed)
    return ir