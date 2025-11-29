"""JSON export functionality."""

import json
import logging
from pathlib import Path
from typing import List
from ..models.link_opportunity import LinkOpportunity


logger = logging.getLogger(__name__)


class JSONExporter:
    """Export link opportunities to JSON format."""

    @staticmethod
    def export(
        opportunities: List[LinkOpportunity],
        output_path: str,
        indent: int = 2
    ) -> Path:
        """
        Export link opportunities to JSON file.

        Args:
            opportunities: List of link opportunities
            output_path: Path to output JSON file
            indent: JSON indentation level

        Returns:
            Path to created file
        """
        logger.info(f"Exporting {len(opportunities)} opportunities to JSON")

        output_path = Path(output_path)

        # Convert to dictionaries
        data = [opp.to_dict() for opp in opportunities]

        # Write to JSON
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=indent, ensure_ascii=False)

        logger.info(f"JSON file created: {output_path}")
        return output_path

    @staticmethod
    def export_jsonl(
        opportunities: List[LinkOpportunity],
        output_path: str
    ) -> Path:
        """
        Export link opportunities to JSON Lines format.

        Args:
            opportunities: List of link opportunities
            output_path: Path to output JSONL file

        Returns:
            Path to created file
        """
        logger.info(f"Exporting {len(opportunities)} opportunities to JSONL")

        output_path = Path(output_path)

        # Write JSON Lines
        with open(output_path, 'w', encoding='utf-8') as f:
            for opp in opportunities:
                json.dump(opp.to_dict(), f, ensure_ascii=False)
                f.write('\n')

        logger.info(f"JSONL file created: {output_path}")
        return output_path
