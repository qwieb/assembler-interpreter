"""Командная строка для запуска интерпретатора УВМ."""

import argparse
from pathlib import Path

from src.interpreter import Interpreter
from src.memory import Memory


def create_parser():
    """Создаёт парсер аргументов командной строки."""
    parser = argparse.ArgumentParser(
        description="Интерпретатор учебной виртуальной машины"
    )
    parser.add_argument("binary", help="Путь к бинарной программе")
    parser.add_argument("dump", help="Путь для сохранения дампа CSV")
    parser.add_argument("start", type=int, help="Начальный адрес памяти")
    parser.add_argument("end", type=int, help="Конечный адрес памяти")
    return parser


def run_interpreter(binary_path, dump_path, start, end):
    """Загружает программу, выполняет её и сохраняет дамп."""
    program = Path(binary_path).read_bytes()

    memory = Memory()
    interpreter = Interpreter(memory)
    interpreter.execute_program(program)

    memory.dump_csv(dump_path, start, end)
    print("Программа успешно выполнена")
    print(f"Дамп памяти сохранён: {dump_path}")


def main():
    """Запускает CLI интерпретатора."""
    parser = create_parser()
    args = parser.parse_args()

    run_interpreter(
        args.binary,
        args.dump,
        args.start,
        args.end,
    )


if __name__ == "__main__":
    main()
