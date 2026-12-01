"""Ассемблер для УВМ: перевод текста в промежуточное представление."""
import re
from typing import List, Dict, Any
from src.isa import OP_LOAD_CONST, OP_LOAD_MEM, OP_STORE_MEM

def parse_asm_line(line: str):
    """Парсит одну строку ассемблера в словарь IR."""
    line = line.strip()
    if not line or line.startswith('#'):
        return None
        
    match = re.match(r"(\w+)\(([^)]+)\)", line)
    if not match:
        raise ValueError(f"Синтаксическая ошибка в строке: {line}")
        
    cmd = match.group(1)
    args = [int(x.strip()) for x in match.group(2).split(',')]
    
    if cmd == 'load_const':
        if len(args) != 2:
            raise ValueError(f"load_const требует 2 аргумента: {line}")
        return {'op': cmd, 'A': OP_LOAD_CONST, 
                'B': args[1], 'C': args[0]}
        
    elif cmd == 'load_mem':
        if len(args) != 3:
            raise ValueError(f"load_mem требует 3 аргумента: {line}")
        return {'op': cmd, 'A': OP_LOAD_MEM, 
                'B': args[1], 'C': args[0], 
                'D': args[2]}
        
    elif cmd == 'store_mem':
        if len(args) != 2:
            raise ValueError(f"store_mem требует 2 аргумента: {line}")
        return {'op': cmd, 'A': OP_STORE_MEM, 
                'B': args[0], 'C': args[1]}
        
    else:
        raise ValueError(f"Неизвестная команда: {cmd}")

def assemble(text: str):
    """Превращает весь текст программы в список IR-команд."""
    ir = []
    for line in text.splitlines():
        parsed = parse_asm_line(line)
        if parsed:
            ir.append(parsed)
    return ir