"""Text Loader class for RAG."""

from pathlib import Path

from src.rag.documents.document import Document
from src.rag.loaders.base import BaseLoader


class TextLoader(BaseLoader):
    """
    Text Loader class for RAG.

    Args:
        file_path: The path to the text file.
        encoding: The encoding of the text file.

    Methods:
        load: Load documents.
    """

    def __init__(self, file_path: str | Path, encoding: str = "utf-8"):
        """Initialize the Text Loader."""
        self.file_path = Path(file_path)
        self.encoding = encoding

    def load(self) -> list[Document]:
        """Load documents."""
        text = self.file_path.read_text(encoding=self.encoding)

        document = Document(
            page_content=text,
            metadata={
                "source": str(self.file_path),
                "file_name": self.file_path.name,
                "file_size": self.file_path.stat().st_size,
                "file_extension": self.file_path.suffix,
                "file_created": self.file_path.stat().st_ctime,
                "file_modified": self.file_path.stat().st_mtime,
                "file_accessed": self.file_path.stat().st_atime,
            },
        )

        return [document]
