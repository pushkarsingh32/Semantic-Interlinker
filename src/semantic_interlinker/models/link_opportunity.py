"""Link opportunity data model."""

from dataclasses import dataclass
from typing import Optional


@dataclass
class LinkOpportunity:
    """Represents an internal linking opportunity between two pages."""

    source_url: str
    source_title: str
    destination_url: str
    destination_title: str
    similarity_score: float = 0.0
    cluster_name: Optional[str] = None
    anchor_text: Optional[str] = None

    def __post_init__(self):
        """Validate link opportunity."""
        if self.source_url == self.destination_url:
            raise ValueError("Source and destination URLs cannot be the same")

    def to_dict(self) -> dict:
        """Convert link opportunity to dictionary."""
        return {
            "source_url": self.source_url,
            "source_title": self.source_title,
            "destination_url": self.destination_url,
            "destination_title": self.destination_title,
            "similarity_score": self.similarity_score,
            "cluster_name": self.cluster_name,
            "anchor_text": self.anchor_text
        }

    @classmethod
    def from_dict(cls, data: dict) -> "LinkOpportunity":
        """Create link opportunity from dictionary."""
        return cls(
            source_url=data.get("source_url", ""),
            source_title=data.get("source_title", ""),
            destination_url=data.get("destination_url", ""),
            destination_title=data.get("destination_title", ""),
            similarity_score=data.get("similarity_score", 0.0),
            cluster_name=data.get("cluster_name"),
            anchor_text=data.get("anchor_text")
        )
