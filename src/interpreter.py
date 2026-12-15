"""Исполнитель команд учебной виртуальной машины."""

from typing import Any, Dict

from src.decoder import decode_instruction
from src.memory import Memory


class Interpreter:
    """Выполняет команды виртуальной машины."""

    def __init__(self, memory: Memory):
        """Создаёт исполнителя с заданной памятью."""
        self.memory = memory
        self.handlers = {
            "load_const": self._load_const,
            "load_mem": self._load_mem,
            "store_mem": self._store_mem,
        }

    def execute_instruction(self, command: Dict[str, Any]) -> None:
        """Выполняет одну машинную команду."""
        operation = command.get("op")
        handler = self.handlers.get(operation)

        if handler is None:
            raise NotImplementedError(
                f"Команда {operation} пока не реализована"
            )

        handler(command)

    def execute_program(self, program: bytes) -> None:
        """Последовательно декодирует и выполняет программу."""
        if type(program) is not bytes:
            raise TypeError("Программа должна иметь тип bytes")

        self.memory.load_program(program)
        offset = 0

        while offset < len(program):
            command, byte_count = decode_instruction(
                program,
                offset,
            )
            self.execute_instruction(command)
            offset += byte_count

    def _load_const(self, command: Dict[str, Any]) -> None:
        """Записывает константу в указанную ячейку памяти."""
        address = command["C"]
        value = command["B"]
        self.memory.write(address, value)

    def _load_mem(self, command: Dict[str, Any]) -> None:
        """Загружает значение из памяти по вычисленному адресу."""
        base_address = command["B"]
        destination = command["C"]
        offset = command["D"]

        address = self.memory.read(base_address) + offset
        value = self.memory.read(address)
        self.memory.write(destination, value)

    def _store_mem(self, command: Dict[str, Any]) -> None:
        """Записывает значение по адресу из указанной ячейки."""
        source = command["B"]
        address_pointer = command["C"]

        destination = self.memory.read(address_pointer)
        value = self.memory.read(source)
        self.memory.write(destination, value)
