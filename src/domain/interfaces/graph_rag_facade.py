from abc import ABC,abstractmethod

from src.domain.dtos.rag_facade_result import RagFacadeResult


#более внутренний фасад ориентированный на получение полезного результата именно от graph rag
class GraphRagFacade(ABC):
    @abstractmethod
    def get_relevant_chunks(self, query:str)->RagFacadeResult:
        pass