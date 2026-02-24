from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List  # <- добавляем правильные типы

from src.domain.graph_components.graph import Graph
from src.domain.graph_components.graph_node import BaseGraphNode


@dataclass(frozen=True)
class PersonalizedPageRankResultItem:
    node: BaseGraphNode
    weight: float


#данный сервис потенциально может использовать эмбэддинговый сервис
class PersonalizedPageRankService(ABC):

    #граф не передаётся в качестве параметра в этот метод
    # так как это не правильно весь граф из определенной графовой бд вытаскивать полностью
    @abstractmethod
    def rank(self,
            query:str,
            seed_node_ids: list[str],
            alpha: float = 0.85,
            top_k: int = 10) -> List[PersonalizedPageRankResultItem]:
        pass
