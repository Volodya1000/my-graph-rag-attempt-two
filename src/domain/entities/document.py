from dataclasses import dataclass

from src.domain.entities.chunk import Chunk
from src.domain.value_objects.name import Name

@dataclass
class Document:
    doc_id: str
    name:Name
    chunks: list[Chunk]
    full_text: str