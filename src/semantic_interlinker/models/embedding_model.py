"""Embedding model wrapper."""

import logging
from typing import List, Optional
from sentence_transformers import SentenceTransformer
import torch


logger = logging.getLogger(__name__)


class EmbeddingModel:
    """Wrapper for sentence transformer models."""

    def __init__(self, model_name: str, cache_dir: Optional[str] = None):
        """
        Initialize the embedding model.

        Args:
            model_name: Name of the sentence transformer model
            cache_dir: Directory to cache the model
        """
        self.model_name = model_name
        self.cache_dir = cache_dir

        logger.info(f"Loading model: {model_name}")
        self.model = SentenceTransformer(model_name, cache_folder=cache_dir)
        logger.info("Model loaded successfully")

    def encode(
        self,
        sentences: List[str],
        batch_size: int = 256,
        show_progress: bool = True,
        convert_to_tensor: bool = True
    ) -> torch.Tensor:
        """
        Encode sentences into embeddings.

        Args:
            sentences: List of sentences to encode
            batch_size: Batch size for encoding
            show_progress: Whether to show progress bar
            convert_to_tensor: Whether to return tensors

        Returns:
            Tensor of embeddings
        """
        logger.debug(f"Encoding {len(sentences)} sentences")

        embeddings = self.model.encode(
            sentences,
            batch_size=batch_size,
            show_progress_bar=show_progress,
            convert_to_tensor=convert_to_tensor
        )

        return embeddings

    def __repr__(self) -> str:
        """String representation of the model."""
        return f"EmbeddingModel(model_name='{self.model_name}')"
