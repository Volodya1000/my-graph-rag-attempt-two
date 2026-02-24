from abc import ABC, abstractmethod

from src.domain.graph_components.graph import Graph
from src.domain.graph_components.graph_edge import GraphEdge
from src.domain.graph_components.graph_node import BaseGraphNode


class GraphRepository(ABC):
    @abstractmethod
    async def insert_node(self,base_graph_node:BaseGraphNode)->None:
        pass

    @abstractmethod
    async def insert_edge(self,graph_edge:GraphEdge)->None:
        pass

    @abstractmethod
    async def delete_subgraph_by_doc_id(self, doc_id: str) -> None:
        pass

    @abstractmethod
    async def get_subgraph_by_doc_id(self, filename: str) -> Graph:
        pass

    @abstractmethod
    async def get_node_by_id(self, node_id: str) -> BaseGraphNode:
        pass

    @abstractmethod
    async def get_edge_by_id(self, edge_id: str) -> GraphEdge:
        pass


