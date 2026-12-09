
"""CLI-интерфейс ассемблера учебной виртуальной машины."""

import argparse
import sys

from src.assembler import assemble
from src.translator import translate, encode_instruction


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


def _write_binary(path, data):
    """Записывает машинный код в бинарный файл."""
    with open(path, "wb") as file:
        file.write(data)


def _print_machine_code(ir):
    """Выводит машинные команды в шестнадцатеричном формате."""
    print("=== Машинное представление ===")

    for index, command in enumerate(ir, start=1):
        encoded = encode_instruction(command)
        values = ", ".join(
            f"0x{byte:02X}" for byte in encoded
        )
        print(f"Команда {index} ({command['op']}): {values}")


def main():
    """Запускает ассемблер и выполняет трансляцию."""
    parser = _create_parser()
    args = parser.parse_args()

    try:
        text = _read_source(args.source)
        ir = assemble(text)
        binary = translate(ir)
        _write_binary(args.binary, binary)
    except (OSError, ValueError, KeyError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        sys.exit(1)

    print(f"Количество команд: {len(ir)}")

    if args.test:
        _print_machine_code(ir)

    print(f"Бинарный файл сохранён: {args.binary}")


if __name__ == "__main__":
    main()
