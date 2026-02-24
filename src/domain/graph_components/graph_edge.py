from dataclasses import dataclass
from src.domain.value_objects.description import Description
from src.domain.value_objects.name import Name


@dataclass
class GraphEdge:
    name: Name

    source_id: str
    target_id: str

    description:Description