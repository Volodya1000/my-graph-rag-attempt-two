from abc import ABC, abstractmethod
from dataclasses import dataclass

from src.domain.entities.chunk import Chunk


@dataclass
class ContextResult:
    formatted_text: str       # Склеенный контекст для LLM
    source_chunks: list[Chunk] # Метаданные для цитирования

#самый внешний фасад. он не знае о том какой именно вид rag реализован
#он просто отдаёт llm уже полностью готовый контекст
# Предполагается что SimpleRagFacade будет внутри использовать и вызывать
class SimpleRagFacade(ABC):
    @abstractmethod
    def get_relevant_context(self,query:str)->ContextResult:
        pass

