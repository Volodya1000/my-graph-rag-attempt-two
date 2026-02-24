from abc import abstractmethod, ABC

from src.domain.entities.document import Document


class DocumentRepository(ABC):
    @abstractmethod
    def get_by_id(self, doc_id: str) -> Document|None:
        pass

    @abstractmethod
    def get_by_name(self, doc_id: str) -> Document|None:
        pass

    @abstractmethod
    def insert(self,document:Document) -> None:
        pass

