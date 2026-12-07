
"""CLI-интерфейс ассемблера для первого этапа."""

import argparse
import sys

from src.assembler import assemble


def print_ir(ir):
    """Выводит промежуточное представление программы."""
    print("=== Тестовый режим: Промежуточное представление ===")

    for index, cmd in enumerate(ir, start=1):
        print(f"Команда {index} ({cmd['op']}):")

        for field, value in cmd.items():
            if field != "op":
                print(f"  {field} = {value}")

        print()


def _create_parser():
    """Создаёт парсер аргументов командной строки."""
    parser = argparse.ArgumentParser(
        description="Ассемблер УВМ"
    )
    parser.add_argument(
        "source",
        help="Путь к исходному файлу",
    )
    parser.add_argument(
        "binary",
        help="Путь к бинарному файлу",
    )
    parser.add_argument(
        "--test",
        action="store_true",
        help="Тестовый режим",
    )
    return parser


def _read_source(path):
    """Читает исходный файл программы."""
    with open(path, "r", encoding="utf-8") as file:
        return file.read()


def _write_binary(path):
    """Создаёт выходной файл для машинного кода."""
    with open(path, "wb") as file:
        file.write(b"")


def main():
    """Запускает CLI и выполняет ассемблирование."""
    parser = _create_parser()
    args = parser.parse_args()

    try:
        text = _read_source(args.source)
    except FileNotFoundError:
        print(
            f"Файл не найден: {args.source}",
            file=sys.stderr,
        )
        sys.exit(1)

    try:
        ir = assemble(text)
    except ValueError as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        sys.exit(1)

    if args.test:
        print_ir(ir)
    else:
        _write_binary(args.binary)
        print(f"Успешно! Файл: {args.binary}")


if __name__ == "__main__":
    main()
