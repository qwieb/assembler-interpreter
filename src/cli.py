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


def main():
    """Обрабатывает аргументы и запускает ассемблер."""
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

    args = parser.parse_args()

    try:
        with open(args.source, "r", encoding="utf-8") as file:
            text = file.read()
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
        with open(args.binary, "wb") as file:
            file.write(b"")

        print(f"Успешно! Файл: {args.binary}")


if __name__ == "__main__":
    main()
