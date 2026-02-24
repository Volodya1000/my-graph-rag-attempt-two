from dataclasses import dataclass, field

from src.domain.entities.chunk import Chunk
from src.domain.graph_components.graph_edge import GraphEdge
from src.domain.graph_components.graph_node import EntityGraphNode, CommunityNode, SummaryGraphNode

@dataclass
class RagFacadeResult:
    relevant_chunks: list[Chunk]
    relevant_entities: list[EntityGraphNode]
    relevant_edges: list[GraphEdge]
    relevant_communities: list[CommunityNode] = field(default_factory=list)
    relevant_summaries: list[SummaryGraphNode] = field(default_factory=list)