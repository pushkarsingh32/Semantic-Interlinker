"""Page data model."""

from dataclasses import dataclass, field
from typing import Set, List, Optional


@dataclass
class Page:
    """Represents a web page with its content and metadata."""

    url: str
    title: Optional[str] = None
    content: Optional[str] = None
    word_count: int = 0
    internal_links: Set[str] = field(default_factory=set)
    external_links: List[str] = field(default_factory=list)
    cluster_id: Optional[str] = None
    cluster_name: Optional[str] = None

    def __post_init__(self):
        """Validate and clean data after initialization."""
        if self.content:
            # Clean ASCII encoding issues
            self.content = self.content.encode('ascii', 'ignore').decode('ascii')

        if self.title:
            self.title = self.title.encode('ascii', 'ignore').decode('ascii')

    def to_dict(self) -> dict:
        """Convert page to dictionary."""
        return {
            "url": self.url,
            "title": self.title,
            "content": self.content,
            "word_count": self.word_count,
            "internal_links": list(self.internal_links),
            "external_links": self.external_links,
            "cluster_id": self.cluster_id,
            "cluster_name": self.cluster_name
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Page":
        """Create page from dictionary."""
        return cls(
            url=data.get("url", ""),
            title=data.get("title"),
            content=data.get("content"),
            word_count=data.get("word_count", 0),
            internal_links=set(data.get("internal_links", [])),
            external_links=data.get("external_links", []),
            cluster_id=data.get("cluster_id"),
            cluster_name=data.get("cluster_name")
        )
