# Usage Guide

## Table of Contents

1. [Installation](#installation)
2. [Basic Usage](#basic-usage)
3. [Advanced Features](#advanced-features)
4. [Configuration](#configuration)
5. [Examples](#examples)

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager
- 4GB+ RAM recommended

### Install Steps

```bash
# Navigate to project directory
cd semantic-interlinker

# Install dependencies
pip install -r requirements.txt

# Install package in development mode
pip install -e .
```

## Basic Usage

### Prepare Your Input

Create a CSV file with your URLs:

```csv
URL,Title
https://example.com/python-tutorial,Python Tutorial for Beginners
https://example.com/python-advanced,Advanced Python Programming
https://example.com/java-basics,Java Basics Guide
```

### Run Analysis

```bash
semantic-interlinker analyze input.csv -o results.xlsx
```

This will:
1. Scrape content from all URLs
2. Analyze semantic relationships
3. Cluster similar pages
4. Generate linking opportunities
5. Export to Excel

## Advanced Features

### Model Selection

Choose different models based on your needs:

```bash
# Best accuracy (slower)
semantic-interlinker analyze input.csv --model semantic_clustering

# Multi-language support
semantic-interlinker analyze input.csv --model multilingual

# Fastest processing
semantic-interlinker analyze input.csv --model performance
```

### Adjusting Sensitivity

Control clustering behavior:

```bash
# Higher threshold = stricter matching
semantic-interlinker analyze input.csv --min-similarity 0.7

# Minimum pages per cluster
semantic-interlinker analyze input.csv --min-cluster-size 3
```

### Multiple Export Formats

```bash
# Export to all formats
semantic-interlinker analyze input.csv --format excel json jsonl
```

### Using Existing Data

If your CSV already has content, skip scraping:

```bash
semantic-interlinker analyze input.csv --no-scrape
```

Your CSV should then include a `Content` column:

```csv
URL,Title,Content
https://example.com/page1,Title 1,Full page content here...
```

## Configuration

### Using Config Files

Create `config.yaml`:

```yaml
default_model: "semantic_clustering"
min_similarity: 0.5
min_cluster_size: 2
batch_size: 256

concurrent_requests: 50
request_timeout: 30

export_formats:
  - excel
  - json

log_level: "INFO"
```

Use it:

```bash
semantic-interlinker analyze input.csv --config config.yaml
```

### Environment-Specific Configs

```bash
# Development
semantic-interlinker analyze input.csv --config config.dev.yaml

# Production
semantic-interlinker analyze input.csv --config config.prod.yaml
```

## Examples

### Example 1: SEO Audit

```bash
# Analyze blog posts for internal linking
semantic-interlinker analyze blog_posts.csv \
  --model semantic_clustering \
  --min-similarity 0.6 \
  --format excel json \
  -o seo_audit
```

### Example 2: Multi-Language Site

```bash
# Analyze multi-language content
semantic-interlinker analyze multilang_urls.csv \
  --model multilingual \
  --min-cluster-size 3 \
  -o multilang_results.xlsx
```

### Example 3: Large Dataset

```bash
# Process many URLs efficiently
semantic-interlinker analyze large_dataset.csv \
  --model performance \
  --batch-size 512 \
  --concurrent-requests 200 \
  -o large_results
```

### Example 4: Debug Mode

```bash
# Detailed logging for troubleshooting
semantic-interlinker analyze input.csv \
  --log-level DEBUG \
  -o debug_results.xlsx
```

## Output Interpretation

### Excel Output

The Excel file contains multiple sheets:

1. **All Results**: Complete list of linking opportunities
2. **Cluster Sheets**: Separate sheets per topic cluster

Columns:
- `source_url`: Page where link should be added
- `source_title`: Title of source page
- `destination_url`: Page to link to
- `destination_title`: Title of destination page
- `cluster_name`: Topic cluster name
- `similarity_score`: Semantic similarity (0-1)
- `anchor_text`: Suggested anchor text (if available)

### JSON Output

Structured data for programmatic processing:

```json
[
  {
    "source_url": "https://example.com/page1",
    "source_title": "Page 1",
    "destination_url": "https://example.com/page2",
    "destination_title": "Page 2",
    "cluster_name": "python programming",
    "similarity_score": 0.85,
    "anchor_text": null
  }
]
```

## Best Practices

1. **Start Small**: Test with 10-20 URLs first
2. **Choose Right Model**: Balance speed vs accuracy
3. **Adjust Thresholds**: Tune based on your content
4. **Review Clusters**: Check if groupings make sense
5. **Iterate**: Refine settings based on results

## Performance Optimization

### Memory Usage

```bash
# Reduce memory consumption
semantic-interlinker analyze input.csv --batch-size 64
```

### Speed

```bash
# Increase speed
semantic-interlinker analyze input.csv \
  --model performance \
  --concurrent-requests 200
```

### Caching

Models are cached in `data/cache/` by default. Keep this directory to avoid re-downloading.

## Troubleshooting

### Common Issues

**Problem**: Out of memory
```bash
# Solution: Reduce batch size
--batch-size 32
```

**Problem**: Scraping timeout
```bash
# Solution: Increase timeout
--config config.yaml  # Set request_timeout: 60
```

**Problem**: No clusters found
```bash
# Solution: Lower similarity threshold
--min-similarity 0.3
```

## Next Steps

- Read [API documentation](API.md) for programmatic usage
- Check [examples/](../examples/) for sample code
- Join discussions for tips and tricks
