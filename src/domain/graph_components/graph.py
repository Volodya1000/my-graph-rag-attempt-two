from dataclasses import dataclass
from typing import List

from src.domain.graph_components.graph_edge import GraphEdge
from src.domain.graph_components.graph_node import BaseGraphNode


@dataclass
class Graph:
    nodes: List[BaseGraphNode]
    edges: List[GraphEdge]