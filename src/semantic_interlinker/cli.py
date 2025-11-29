"""Command-line interface for Semantic Interlinker."""

import argparse
import sys
import logging
from pathlib import Path
from typing import Optional

from .config import Config
from .utils.logger import setup_logger
from .utils.file_utils import read_csv_with_encoding
from .models.embedding_model import EmbeddingModel
from .scrapers.web_scraper import WebScraper
from .analyzers.semantic_analyzer import SemanticAnalyzer
from .analyzers.cluster_analyzer import ClusterAnalyzer
from .exporters.excel_exporter import ExcelExporter
from .exporters.json_exporter import JSONExporter


def main():
    """Main entry point for the CLI."""
    parser = argparse.ArgumentParser(
        description="Semantic Interlinker - Find internal linking opportunities using semantic analysis",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic usage with CSV input
  semantic-interlinker analyze input.csv -o results.xlsx

  # Use specific model
  semantic-interlinker analyze input.csv --model multilingual

  # Adjust similarity threshold
  semantic-interlinker analyze input.csv --min-similarity 0.6

  # Export to multiple formats
  semantic-interlinker analyze input.csv -o results.xlsx --format excel json

  # Use custom config file
  semantic-interlinker analyze input.csv --config my_config.yaml
        """
    )

    parser.add_argument('--version', action='version', version='%(prog)s 1.0.0')

    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Analyze command
    analyze_parser = subparsers.add_parser('analyze', help='Analyze URLs and find linking opportunities')
    analyze_parser.add_argument('input', type=str, help='Input CSV file with URLs')
    analyze_parser.add_argument('-o', '--output', type=str, help='Output file path (default: data/output/results)')
    analyze_parser.add_argument('--url-column', type=str, default='URL', help='Name of URL column in CSV (default: URL)')
    analyze_parser.add_argument('--title-column', type=str, default='Title', help='Name of title column (default: Title)')
    analyze_parser.add_argument('--model', type=str, choices=['semantic_clustering', 'multilingual', 'performance', 'default'],
                                help='Transformer model to use')
    analyze_parser.add_argument('--min-similarity', type=float, help='Minimum similarity threshold (0-1)')
    analyze_parser.add_argument('--min-cluster-size', type=int, help='Minimum cluster size')
    analyze_parser.add_argument('--batch-size', type=int, help='Batch size for encoding')
    analyze_parser.add_argument('--format', nargs='+', choices=['excel', 'json', 'jsonl'], default=['excel'],
                                help='Output format(s)')
    analyze_parser.add_argument('--config', type=str, help='Path to config YAML file')
    analyze_parser.add_argument('--log-level', type=str, choices=['DEBUG', 'INFO', 'WARNING', 'ERROR'],
                                help='Logging level')
    analyze_parser.add_argument('--no-scrape', action='store_true', help='Skip scraping (CSV must have content)')

    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
        sys.exit(1)

    # Load configuration
    if hasattr(args, 'config') and args.config:
        config = Config.from_yaml(args.config)
    else:
        config = Config()

    # Override config with CLI arguments
    if hasattr(args, 'model') and args.model:
        config.default_model = args.model
    if hasattr(args, 'min_similarity') and args.min_similarity:
        config.min_similarity = args.min_similarity
    if hasattr(args, 'min_cluster_size') and args.min_cluster_size:
        config.min_cluster_size = args.min_cluster_size
    if hasattr(args, 'batch_size') and args.batch_size:
        config.batch_size = args.batch_size
    if hasattr(args, 'log_level') and args.log_level:
        config.log_level = args.log_level

    # Setup logging
    logger = setup_logger(level=config.log_level, log_file=config.log_file)

    if args.command == 'analyze':
        analyze_command(args, config, logger)


def analyze_command(args, config: Config, logger: logging.Logger):
    """Execute the analyze command."""
    logger.info("Starting semantic analysis")
    logger.info(f"Input file: {args.input}")

    # Read input CSV
    try:
        df = read_csv_with_encoding(args.input)
        logger.info(f"Loaded {len(df)} rows from CSV")
    except Exception as e:
        logger.error(f"Failed to read input file: {e}")
        sys.exit(1)

    # Validate required columns
    if args.url_column not in df.columns:
        logger.error(f"Column '{args.url_column}' not found in CSV")
        logger.info(f"Available columns: {', '.join(df.columns)}")
        sys.exit(1)

    # Extract URLs
    urls = df[args.url_column].dropna().unique().tolist()
    logger.info(f"Found {len(urls)} unique URLs")

    # Initialize model
    model_name = config.get_model_name()
    logger.info(f"Loading model: {model_name}")
    model = EmbeddingModel(model_name, cache_dir=str(config.cache_dir))

    # Scrape or use existing data
    pages = []
    if not args.no_scrape:
        logger.info("Scraping URLs...")
        scraper = WebScraper(
            concurrent_requests=config.concurrent_requests,
            timeout=config.request_timeout
        )
        pages = scraper.scrape(urls)
    else:
        # Use data from CSV
        logger.info("Using data from CSV (no scraping)")
        from ..models.page import Page

        for _, row in df.iterrows():
            page = Page(
                url=row.get(args.url_column, ""),
                title=row.get(args.title_column, ""),
                content=row.get('Content', row.get(args.title_column, "")),
                word_count=row.get('Word Count', 0)
            )
            pages.append(page)

    if not pages:
        logger.error("No pages to analyze")
        sys.exit(1)

    # Analyze semantic relationships
    logger.info("Performing semantic analysis...")
    analyzer = SemanticAnalyzer(model, min_similarity=config.min_similarity)

    # Cluster pages
    pages = analyzer.cluster_pages(
        pages,
        content_field="title",
        min_cluster_size=config.min_cluster_size,
        batch_size=config.batch_size
    )

    # Get cluster statistics
    cluster_analyzer = ClusterAnalyzer()
    stats = cluster_analyzer.get_cluster_stats(pages)
    top_clusters = cluster_analyzer.get_top_clusters(pages, top_n=10)

    logger.info(f"Created {len(stats)} clusters")
    logger.info(f"Top clusters: {', '.join([f'{name} ({count})' for name, count in top_clusters[:5]])}")

    # Find link opportunities
    opportunities = analyzer.find_link_opportunities(
        pages,
        source_filter=config.source_filter,
        destination_filter=config.destination_filter
    )

    logger.info(f"Found {len(opportunities)} linking opportunities")

    if not opportunities:
        logger.warning("No linking opportunities found")
        return

    # Export results
    output_base = args.output or str(config.output_dir / "results")
    output_path = Path(output_base)

    for fmt in args.format:
        if fmt == 'excel':
            excel_path = output_path.with_suffix('.xlsx')
            ExcelExporter.export(opportunities, str(excel_path), create_sheets=True)
        elif fmt == 'json':
            json_path = output_path.with_suffix('.json')
            JSONExporter.export(opportunities, str(json_path))
        elif fmt == 'jsonl':
            jsonl_path = output_path.with_suffix('.jsonl')
            JSONExporter.export_jsonl(opportunities, str(jsonl_path))

    logger.info("Analysis complete!")


if __name__ == '__main__':
    main()
