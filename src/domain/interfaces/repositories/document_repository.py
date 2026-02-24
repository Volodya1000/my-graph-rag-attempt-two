from abc import abstractmethod, ABC

from src.domain.entities.document import Document


class DocumentRepository(ABC):
    @abstractmethod
    async def get_by_id(self, doc_id: str) -> Document|None:
        pass

    @abstractmethod
    async def get_by_name(self, name: str) -> Document|None:
        pass

    @abstractmethod
    async def insert(self,document:Document) -> None:
        pass

