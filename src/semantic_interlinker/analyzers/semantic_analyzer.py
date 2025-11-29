"""Semantic analysis using sentence transformers."""

import logging
import pandas as pd
from typing import List, Optional
from sentence_transformers import util
from ..models.page import Page
from ..models.embedding_model import EmbeddingModel
from ..models.link_opportunity import LinkOpportunity


logger = logging.getLogger(__name__)


class SemanticAnalyzer:
    """Analyzes semantic relationships between pages."""

    def __init__(self, model: EmbeddingModel, min_similarity: float = 0.4):
        """
        Initialize semantic analyzer.

        Args:
            model: Embedding model to use
            min_similarity: Minimum similarity threshold
        """
        self.model = model
        self.min_similarity = min_similarity

    def cluster_pages(
        self,
        pages: List[Page],
        content_field: str = "title",
        min_cluster_size: int = 2,
        batch_size: int = 256
    ) -> List[Page]:
        """
        Cluster pages by semantic similarity.

        Args:
            pages: List of pages to cluster
            content_field: Field to use for clustering ('title' or 'content')
            min_cluster_size: Minimum cluster size
            batch_size: Batch size for encoding

        Returns:
            List of pages with cluster information added
        """
        logger.info(f"Clustering {len(pages)} pages by {content_field}")

        # Extract content for clustering
        contents = []
        for page in pages:
            if content_field == "title":
                contents.append(page.title or "")
            else:
                contents.append(page.content or "")

        # Remove duplicates while preserving order
        unique_contents = list(dict.fromkeys(contents))
        logger.debug(f"Unique contents: {len(unique_contents)}")

        # Iterative clustering to handle all pages
        all_clusters = {}
        remaining = set(unique_contents)
        iteration = 0

        while remaining:
            iteration += 1
            logger.debug(f"Clustering iteration {iteration}, remaining: {len(remaining)}")

            corpus = list(remaining)
            check_len = len(corpus)

            # Encode and cluster
            embeddings = self.model.encode(
                corpus,
                batch_size=batch_size,
                show_progress=True,
                convert_to_tensor=True
            )

            clusters = util.community_detection(
                embeddings,
                min_community_size=min_cluster_size,
                threshold=0.0,
                init_max_size=len(embeddings)
            )

            # Process clusters
            clustered_contents = set()
            for cluster_idx, cluster in enumerate(clusters):
                cluster_id = f"cluster_{len(all_clusters) + cluster_idx + 1}"

                for content_idx in cluster:
                    content = corpus[content_idx]
                    all_clusters[content] = cluster_id
                    clustered_contents.add(content)

            # Update remaining
            remaining = remaining - clustered_contents

            # Break if no progress
            if check_len == len(remaining):
                logger.warning(f"Cannot cluster {len(remaining)} remaining items")
                for content in remaining:
                    all_clusters[content] = "unclustered"
                break

        # Assign clusters to pages
        for page in pages:
            content = page.title if content_field == "title" else page.content
            page.cluster_id = all_clusters.get(content, "unclustered")

        # Name clusters by shortest content
        self._name_clusters(pages, content_field)

        logger.info(f"Created {len(set(all_clusters.values()))} clusters")
        return pages

    def _name_clusters(self, pages: List[Page], content_field: str):
        """
        Name clusters using the shortest content in each cluster.

        Args:
            pages: List of pages with cluster IDs
            content_field: Field used for clustering
        """
        # Group by cluster
        cluster_groups = {}
        for page in pages:
            cluster_id = page.cluster_id
            if cluster_id not in cluster_groups:
                cluster_groups[cluster_id] = []
            cluster_groups[cluster_id].append(page)

        # Find shortest content for each cluster
        for cluster_id, cluster_pages in cluster_groups.items():
            if cluster_id == "unclustered":
                for page in cluster_pages:
                    page.cluster_name = "unclustered"
                continue

            # Find page with shortest content
            shortest_page = min(
                cluster_pages,
                key=lambda p: len(p.title or "") if content_field == "title" else len(p.content or "")
            )

            cluster_name = shortest_page.title if content_field == "title" else shortest_page.content
            cluster_name = (cluster_name or "").lower()

            # Assign cluster name to all pages in cluster
            for page in cluster_pages:
                page.cluster_name = cluster_name

    def find_link_opportunities(
        self,
        pages: List[Page],
        source_filter: str = "",
        destination_filter: str = ""
    ) -> List[LinkOpportunity]:
        """
        Find internal linking opportunities from clustered pages.

        Args:
            pages: List of clustered pages
            source_filter: Filter for source URLs
            destination_filter: Filter for destination URLs

        Returns:
            List of link opportunities
        """
        logger.info("Finding link opportunities")

        opportunities = []

        # Group pages by cluster
        cluster_groups = {}
        for page in pages:
            if page.cluster_id == "unclustered":
                continue

            if page.cluster_id not in cluster_groups:
                cluster_groups[page.cluster_id] = []
            cluster_groups[page.cluster_id].append(page)

        # Generate opportunities within each cluster
        for cluster_id, cluster_pages in cluster_groups.items():
            if len(cluster_pages) < 2:
                continue

            for source_page in cluster_pages:
                for dest_page in cluster_pages:
                    # Skip self-links
                    if source_page.url == dest_page.url:
                        continue

                    # Apply filters
                    if source_filter and source_filter not in source_page.url:
                        continue
                    if destination_filter and destination_filter not in dest_page.url:
                        continue

                    try:
                        opportunity = LinkOpportunity(
                            source_url=source_page.url,
                            source_title=source_page.title or "",
                            destination_url=dest_page.url,
                            destination_title=dest_page.title or "",
                            cluster_name=source_page.cluster_name
                        )
                        opportunities.append(opportunity)
                    except ValueError:
                        # Skip invalid opportunities
                        continue

        logger.info(f"Found {len(opportunities)} link opportunities")
        return opportunities
