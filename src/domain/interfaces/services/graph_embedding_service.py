from abc import ABC, abstractmethod

from src.domain.graph_components.graph import Graph


class GraphEmbeddingService(ABC):
    @abstractmethod
    async def get_relevant_subgraph(self,query:str, nodes_top_k:int,max_edges_per_node:int)-> Graph:
        pass
