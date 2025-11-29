"""Configuration management for Semantic Interlinker."""

import os
import yaml
from pathlib import Path
from typing import Dict, Any, Optional
from dataclasses import dataclass, field


@dataclass
class Config:
    """Configuration class for Semantic Interlinker."""

    # Paths
    project_root: Path = field(default_factory=lambda: Path.cwd())
    data_dir: Path = field(init=False)
    input_dir: Path = field(init=False)
    output_dir: Path = field(init=False)
    cache_dir: Path = field(init=False)

    # Transformer models
    transformer_models: Dict[str, str] = field(default_factory=lambda: {
        "semantic_clustering": "multi-qa-mpnet-base-dot-v1",
        "multilingual": "paraphrase-multilingual-MiniLM-L12-v2",
        "performance": "paraphrase-MiniLM-L3-v2",
        "default": "all-mpnet-base-v2"
    })

    # Analysis settings
    default_model: str = "semantic_clustering"
    min_similarity: float = 0.4
    min_cluster_size: int = 2
    batch_size: int = 256

    # Scraping settings
    concurrent_requests: int = 100
    concurrent_requests_per_domain: int = 10
    depth_limit: int = 1
    robotstxt_obey: bool = False
    request_timeout: int = 30

    # Filtering
    source_filter: str = ""
    destination_filter: str = ""

    # Export settings
    export_formats: list = field(default_factory=lambda: ["excel", "json"])
    max_results_visualization: int = 100

    # Logging
    log_level: str = "INFO"
    log_file: Optional[str] = None

    def __post_init__(self):
        """Initialize derived paths."""
        self.data_dir = self.project_root / "data"
        self.input_dir = self.data_dir / "input"
        self.output_dir = self.data_dir / "output"
        self.cache_dir = self.data_dir / "cache"

        # Create directories if they don't exist
        for directory in [self.input_dir, self.output_dir, self.cache_dir]:
            directory.mkdir(parents=True, exist_ok=True)

    @classmethod
    def from_yaml(cls, config_path: str) -> "Config":
        """Load configuration from YAML file."""
        with open(config_path, 'r') as f:
            config_dict = yaml.safe_load(f)

        return cls(**config_dict)

    @classmethod
    def from_dict(cls, config_dict: Dict[str, Any]) -> "Config":
        """Create configuration from dictionary."""
        return cls(**config_dict)

    def get_model_name(self, model_key: Optional[str] = None) -> str:
        """Get the transformer model name."""
        key = model_key or self.default_model
        return self.transformer_models.get(key, self.transformer_models["default"])

    def to_dict(self) -> Dict[str, Any]:
        """Convert configuration to dictionary."""
        return {
            "transformer_models": self.transformer_models,
            "default_model": self.default_model,
            "min_similarity": self.min_similarity,
            "min_cluster_size": self.min_cluster_size,
            "batch_size": self.batch_size,
            "concurrent_requests": self.concurrent_requests,
            "concurrent_requests_per_domain": self.concurrent_requests_per_domain,
            "depth_limit": self.depth_limit,
            "robotstxt_obey": self.robotstxt_obey,
            "source_filter": self.source_filter,
            "destination_filter": self.destination_filter,
            "export_formats": self.export_formats,
            "log_level": self.log_level
        }
