"""Base Loader class for RAG."""

from abc import ABC, abstractmethod

from src.rag.documents.document import Document


class BaseLoader(ABC):
    """Base Loader class for RAG."""

    @abstractmethod
    def load(self) -> list[Document]:
        """Load documents."""
        pass
