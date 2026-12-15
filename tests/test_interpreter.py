"""Проверка работы интерпретатора на целой программе."""

from src.interpreter import Interpreter
from src.memory import Memory
from src.translator import translate


def test_copy_array():
    """Проверяет копирование массива между областями памяти."""
    ir = [
        {"op": "load_const", "A": 40, "B": 100, "C": 10},
        {"op": "load_const", "A": 40, "B": 200, "C": 12},
        {"op": "load_const", "A": 40, "B": 201, "C": 13},
        {"op": "load_const", "A": 40, "B": 111, "C": 100},
        {"op": "load_const", "A": 40, "B": 222, "C": 101},
        {"op": "load_mem", "A": 4, "B": 10, "C": 20, "D": 0},
        {"op": "store_mem", "A": 26, "B": 20, "C": 12},
        {"op": "load_mem", "A": 4, "B": 10, "C": 21, "D": 1},
        {"op": "store_mem", "A": 26, "B": 21, "C": 13},
    ]

    program = translate(ir)
    memory = Memory()
    interpreter = Interpreter(memory)

    interpreter.execute_program(program)

    assert memory.read(200) == 111
    assert memory.read(201) == 222


if __name__ == "__main__":
    test_copy_array()
    print("Копирование массива выполнено успешно!")
