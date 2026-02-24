from abc import ABC, abstractmethod

from src.domain.dtos.llm_graph_generation_result import LLMGraphGenerationResult
from src.domain.entities.document import Document


class GraphGenerationService(ABC):
    @abstractmethod
    async def generate_graph(self, document: Document) -> LLMGraphGenerationResult:
        pass