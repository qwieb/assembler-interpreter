"""Модель памяти учебной виртуальной машины."""

import csv

MIN_ADDRESS = 0
DEFAULT_VALUE = 0


class Memory:
    """Представляет память команд и память данных УВМ."""

    def __init__(self):
        """Создаёт пустые области памяти."""
        self.command_memory = b""
        self.data_memory = {}

    def load_program(self, program):
        """Загружает машинную программу в память команд."""
        if not isinstance(program, bytes):
            raise TypeError("Программа должна иметь тип bytes")

        self.command_memory = program

    def read(self, address):
        """Возвращает значение из ячейки памяти данных."""
        if type(address) is not int or address < MIN_ADDRESS:
            raise ValueError("Адрес должен быть неотрицательным числом")

        return self.data_memory.get(address, DEFAULT_VALUE)

    def write(self, address, value):
        """Записывает значение в ячейку памяти данных."""
        if type(address) is not int or address < MIN_ADDRESS:
            raise ValueError("Адрес должен быть неотрицательным числом")

        if type(value) is not int:
            raise TypeError("Значение должно быть целым числом")

        self.data_memory[address] = value

    def dump_csv(self, file_path, start, end):
        """Сохраняет указанный диапазон памяти в CSV."""
        if type(start) is not int or type(end) is not int:
            raise ValueError("Границы диапазона должны быть числами")

        if start < MIN_ADDRESS or end < start:
            raise ValueError("Некорректный диапазон адресов")

        with open(
            file_path,
            "w",
            newline="",
            encoding="utf-8",
        ) as file:
            writer = csv.writer(file)
            writer.writerow(["address", "value"])

            for address in range(start, end + 1):
                writer.writerow([address, self.read(address)])
