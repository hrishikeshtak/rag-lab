"""Base Document class for RAG."""

from dataclasses import dataclass, field
from typing import Any


@dataclass
class Document:
    """Base Document class for RAG."""

    page_content: str
    metadata: dict[str, Any] = field(default_factory=dict)
