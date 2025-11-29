"""
Semantic Interlinker - A tool for discovering internal linking opportunities using semantic analysis.

This package uses NLP and BERT embeddings to analyze web content and suggest
semantically relevant internal linking opportunities.
"""

__version__ = "1.0.0"
__author__ = "Pushkar Singh"

from .config import Config

__all__ = ["Config", "__version__"]
