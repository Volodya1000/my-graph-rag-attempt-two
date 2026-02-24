from dataclasses import dataclass
from typing import ClassVar

from .string_value_object import StringValueObject


@dataclass(frozen=True)
class Name(StringValueObject):
    MIN_LENGTH: ClassVar[int] = 3
    MAX_LENGTH: ClassVar[int] = 30

