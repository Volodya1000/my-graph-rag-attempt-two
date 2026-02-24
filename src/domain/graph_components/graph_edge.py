from dataclasses import dataclass
from src.domain.graph_components.graph_node import BaseGraphNode
from src.domain.value_objects.description import Description
from src.domain.value_objects.name import Name


@dataclass
class GraphEdge:
    name: Name

    source: BaseGraphNode
    target: BaseGraphNode

    description:Description