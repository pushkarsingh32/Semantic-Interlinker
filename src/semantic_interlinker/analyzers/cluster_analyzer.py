"""Cluster analysis utilities."""

import logging
from typing import List, Dict
from ..models.page import Page


logger = logging.getLogger(__name__)


class ClusterAnalyzer:
    """Analyzer for cluster statistics and insights."""

    @staticmethod
    def get_cluster_stats(pages: List[Page]) -> Dict[str, dict]:
        """
        Get statistics for each cluster.

        Args:
            pages: List of pages with cluster information

        Returns:
            Dictionary mapping cluster names to statistics
        """
        cluster_stats = {}

        for page in pages:
            cluster_name = page.cluster_name or "unclustered"

            if cluster_name not in cluster_stats:
                cluster_stats[cluster_name] = {
                    "count": 0,
                    "pages": [],
                    "total_words": 0,
                    "avg_words": 0
                }

            stats = cluster_stats[cluster_name]
            stats["count"] += 1
            stats["pages"].append(page.url)
            stats["total_words"] += page.word_count

        # Calculate averages
        for cluster_name, stats in cluster_stats.items():
            if stats["count"] > 0:
                stats["avg_words"] = stats["total_words"] / stats["count"]

        return cluster_stats

    @staticmethod
    def get_top_clusters(pages: List[Page], top_n: int = 10) -> List[tuple]:
        """
        Get top N clusters by size.

        Args:
            pages: List of pages with cluster information
            top_n: Number of top clusters to return

        Returns:
            List of tuples (cluster_name, count)
        """
        cluster_counts = {}

        for page in pages:
            cluster_name = page.cluster_name or "unclustered"
            cluster_counts[cluster_name] = cluster_counts.get(cluster_name, 0) + 1

        # Sort by count descending
        sorted_clusters = sorted(
            cluster_counts.items(),
            key=lambda x: x[1],
            reverse=True
        )

        return sorted_clusters[:top_n]
