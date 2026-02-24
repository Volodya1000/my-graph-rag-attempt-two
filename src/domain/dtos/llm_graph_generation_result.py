from dataclasses import dataclass

from src.domain.graph_components.graph_edge import GraphEdge
from src.domain.graph_components.graph_node import EntityGraphNode


@dataclass
class LLMGraphGenerationResult:
    generated_nodes:list[EntityGraphNode]
    generated_edges:list[GraphEdge]
