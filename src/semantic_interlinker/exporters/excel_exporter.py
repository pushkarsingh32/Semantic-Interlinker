"""Excel export functionality."""

import logging
import pandas as pd
from pathlib import Path
from typing import List
from io import BytesIO
from ..models.link_opportunity import LinkOpportunity


logger = logging.getLogger(__name__)


class ExcelExporter:
    """Export link opportunities to Excel format."""

    @staticmethod
    def export(
        opportunities: List[LinkOpportunity],
        output_path: str,
        create_sheets: bool = True
    ) -> Path:
        """
        Export link opportunities to Excel file.

        Args:
            opportunities: List of link opportunities
            output_path: Path to output Excel file
            create_sheets: Whether to create separate sheets per cluster

        Returns:
            Path to created file
        """
        logger.info(f"Exporting {len(opportunities)} opportunities to Excel")

        # Convert to DataFrame
        df = pd.DataFrame([opp.to_dict() for opp in opportunities])

        if df.empty:
            logger.warning("No opportunities to export")
            return None

        output_path = Path(output_path)

        # Clean special characters from cluster names for sheet names
        spec_chars = ["!", '"', "#", "%", "&", "'", "(", ")", "*", "+", ",", ".",
                      "/", ":", ";", "<", "=", ">", "?", "@", "[", "\\", "]",
                      "^", "`", "{", "|", "}", "~", "–"]

        if create_sheets:
            # Group by cluster
            clusters = df['cluster_name'].unique()

            df_list = [df]  # All results first
            sheet_list = ["All Results"]

            for cluster in clusters:
                if pd.isna(cluster) or cluster == "unclustered":
                    continue

                # Clean cluster name for sheet name
                sheet_name = str(cluster).replace(" ", "_")
                for char in spec_chars:
                    sheet_name = sheet_name.replace(char, "")

                # Limit sheet name length
                sheet_name = sheet_name[:31]

                cluster_df = df[df['cluster_name'] == cluster].copy()
                df_list.append(cluster_df)
                sheet_list.append(sheet_name)

            # Write to Excel with multiple sheets
            ExcelExporter._write_multisheet(df_list, sheet_list, output_path)

        else:
            # Single sheet export
            df.to_excel(output_path, index=False, sheet_name='Results')

        logger.info(f"Excel file created: {output_path}")
        return output_path

    @staticmethod
    def _write_multisheet(
        df_list: List[pd.DataFrame],
        sheet_list: List[str],
        output_path: Path
    ):
        """
        Write multiple dataframes to Excel sheets.

        Args:
            df_list: List of dataframes
            sheet_list: List of sheet names
            output_path: Output file path
        """
        with pd.ExcelWriter(output_path, engine='xlsxwriter') as writer:
            for df, sheet_name in zip(df_list, sheet_list):
                df.to_excel(writer, sheet_name=sheet_name, index=False)

        logger.debug(f"Created {len(sheet_list)} sheets in Excel file")
