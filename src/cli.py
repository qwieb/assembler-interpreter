"""CLI-интерфейс ассемблера (Этап 1)."""
import argparse
import sys
from src.assembler import assemble

def print_ir(ir):
    """Выводит IR в формате полей и значений."""
    print("=== Тестовый режим: Промежуточное представление ===")
    for i, cmd in enumerate(ir):
        print(f"Команда {i+1} ({cmd['op']}):")
        for field, val in cmd.items():
            if field != 'op':
                print(f"  {field} = {val}")
        print()

def main():
    parser = argparse.ArgumentParser(description="Ассемблер УВМ (Вариант 6)")
    parser.add_argument('source', help="Путь к исходному файлу")
    parser.add_argument('binary', help="Путь к выходному бинарному файлу")
    parser.add_argument('--test', action='store_true', help="Режим тестирования")
    args = parser.parse_args()

    try:
        with open(args.source, 'r', encoding='utf-8') as f:
            text = f.read()
    except FileNotFoundError:
        print(f"Файл не найден: {args.source}", file=sys.stderr)
        sys.exit(1)

    try:
        ir = assemble(text)
    except ValueError as e:
        print(f"Ошибка ассемблирования: {e}", file=sys.stderr)
        sys.exit(1)

    if args.test:
        print_ir(ir)
    else:
        with open(args.binary, 'wb') as f:
            f.write(b'')
        print(f"Успешно! Результат сохранен в {args.binary}")

if __name__ == '__main__':
    main()