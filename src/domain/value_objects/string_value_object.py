from abc import ABC
from dataclasses import dataclass
from typing import ClassVar


@dataclass(frozen=True)
class StringValueObject(ABC):
    value: str

    # ClassVar указывает, что это переменные класса, а не поля объекта.
    # Они не будут требоваться при создании объекта.
    MIN_LENGTH: ClassVar[int]
    MAX_LENGTH: ClassVar[int]

    def __post_init__(self):
        # Проверка типа (гарантируем, что передали именно строку)
        if not isinstance(self.value, str):
            raise TypeError(f"Значение {self.__class__.__name__} должно быть строкой.")

        # Валидация длины
        length = len(self.value)
        if not (self.MIN_LENGTH <= length <= self.MAX_LENGTH):
            raise ValueError(
                f"{self.__class__.__name__}: длина должна быть от "
                f"{self.MIN_LENGTH} до {self.MAX_LENGTH} символов. "
                f"Получено: {length} символов."
            )

    def __str__(self) -> str:
        return self.value

