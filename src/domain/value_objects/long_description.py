from dataclasses import dataclass
from typing import ClassVar

from .string_value_object import StringValueObject

@dataclass(frozen=True)
class LongDescription(StringValueObject):
    MIN_LENGTH: ClassVar[int] = 300
    MAX_LENGTH: ClassVar[int] = 2000