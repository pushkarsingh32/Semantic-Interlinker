# Migration Guide

This document explains the transformation from the old codebase to the new professional structure.

## Overview

The Semantic Interlinker has been completely refactored from a prototype script into a professional, production-ready package.

## What Changed

### Project Structure

**Before:**
```
Semantic Interlinker/
├── bert_interlinker.py (338 lines, monolithic)
├── new_semantic_interlinker.py (539 lines, monolithic)
├── testing_file.py (duplicate code)
├── internal_link_2.py (old approach)
├── *.csv (scattered data files)
├── *.json (scattered output files)
└── requirements.txt (outdated dependencies)
```

**After:**
```
semantic-interlinker/
├── src/semantic_interlinker/     # Main package
│   ├── models/                   # Data models
│   ├── analyzers/                # Analysis logic
│   ├── scrapers/                 # Web scraping
│   ├── exporters/                # Output formatting
│   ├── utils/                    # Utilities
│   ├── cli.py                    # CLI interface
│   └── config.py                 # Configuration
├── data/                         # Organized data
│   ├── input/                    # Input files
│   ├── output/                   # Results
│   ├── cache/                    # Model cache
│   ├── sample_data/              # Examples
│   └── legacy_files/             # Old data
├── docs/                         # Documentation
├── old_code/                     # Original files (reference)
├── tests/                        # Unit tests
├── config.yaml                   # User configuration
├── setup.py                      # Package installer
└── README.md                     # Documentation
```

## Key Improvements

### 1. Modular Architecture

**Old:** Everything in one file
```python
# bert_interlinker.py - 338 lines doing everything
model = get_model()
df = pd.read_csv(file_address)
# ... clustering code ...
# ... export code ...
# ... all mixed together ...
```

**New:** Separated concerns
```python
# Clear separation of responsibilities
from semantic_interlinker.models import EmbeddingModel
from semantic_interlinker.analyzers import SemanticAnalyzer
from semantic_interlinker.exporters import ExcelExporter

model = EmbeddingModel(model_name)
analyzer = SemanticAnalyzer(model)
ExcelExporter.export(opportunities, output_path)
```

### 2. Configuration Management

**Old:** Hardcoded values
```python
accuracy_slide = 40  # Magic number
min_cluster_size = 1  # Hardcoded
file_address = 'internal_all_.csv'  # Fixed path
```

**New:** Flexible configuration
```yaml
# config.yaml
min_similarity: 0.4
min_cluster_size: 2
default_model: "semantic_clustering"
```

### 3. Professional CLI

**Old:** Manual file editing
```python
# Change code to use different file
file_address = 'my_file.csv'  # Edit source code
```

**New:** Command-line interface
```bash
semantic-interlinker analyze my_file.csv -o results.xlsx --model multilingual
```

### 4. Error Handling

**Old:** Basic or missing
```python
df = pd.read_csv(file_address)  # Crashes on error
```

**New:** Comprehensive
```python
try:
    df = read_csv_with_encoding(file_path)
except FileNotFoundError:
    logger.error(f"File not found: {file_path}")
    sys.exit(1)
except ValueError as e:
    logger.error(f"Failed to read CSV: {e}")
    sys.exit(1)
```

### 5. Logging

**Old:** Print statements
```python
print("Finding Interlinking Opportunities, This May Take a While! Please Wait!")
print(f"*"*100)
```

**New:** Professional logging
```python
logger.info("Finding linking opportunities")
logger.debug(f"Processing {len(pages)} pages")
logger.warning("No opportunities found")
```

### 6. Type Hints & Documentation

**Old:** No type information
```python
def get_model():
    model_name = SentenceTransformer(transformer_models[0])
    return model_name
```

**New:** Fully typed with docstrings
```python
def __init__(
    self,
    model_name: str,
    cache_dir: Optional[str] = None
) -> None:
    """
    Initialize the embedding model.

    Args:
        model_name: Name of the sentence transformer model
        cache_dir: Directory to cache the model
    """
```

## Code Mapping

### Where Did Things Go?

| Old File | New Location |
|----------|--------------|
| `bert_interlinker.py` | Split across `analyzers/`, `exporters/` |
| `new_semantic_interlinker.py` | `scrapers/web_scraper.py`, `analyzers/semantic_analyzer.py` |
| `internal_link_2.py` | Concepts in `analyzers/cluster_analyzer.py` |
| Global variables | `config.py`, `config.yaml` |
| Print statements | `utils/logger.py` |
| Data processing | `utils/file_utils.py` |

### Function Mapping

| Old Function | New Location |
|--------------|--------------|
| `get_model()` | `models.EmbeddingModel.__init__()` |
| `find_semantic_relevance()` | `SemanticAnalyzer.cluster_pages()` |
| `get_anchor_text()` | (Preserved structure, to be enhanced) |
| `scrapy_process_create()` | `WebScraper.scrape()` |
| `dfs_tabs()` | `ExcelExporter.export()` |

## Migration for Developers

### If You Were Using the Old Code

**Old way:**
```python
# Edit bert_interlinker.py
file_address = 'my_file.csv'
accuracy_slide = 50
# Run: python bert_interlinker.py
```

**New way:**
```bash
semantic-interlinker analyze my_file.csv --min-similarity 0.5 -o results.xlsx
```

### If You Need Programmatic Access

```python
# Import the package
from semantic_interlinker.config import Config
from semantic_interlinker.models import EmbeddingModel
from semantic_interlinker.analyzers import SemanticAnalyzer
from semantic_interlinker.scrapers import scrape_urls

# Configure
config = Config()
config.min_similarity = 0.6

# Load model
model = EmbeddingModel(config.get_model_name())

# Scrape URLs
urls = ["https://example.com/page1", "https://example.com/page2"]
pages = scrape_urls(urls)

# Analyze
analyzer = SemanticAnalyzer(model, min_similarity=config.min_similarity)
pages = analyzer.cluster_pages(pages)
opportunities = analyzer.find_link_opportunities(pages)

# Export
from semantic_interlinker.exporters import ExcelExporter
ExcelExporter.export(opportunities, "results.xlsx")
```

## Benefits of the Refactoring

1. **Maintainability**: Clear structure, easy to find code
2. **Testability**: Modular design enables unit testing
3. **Extensibility**: Easy to add new features
4. **Usability**: CLI makes it accessible to non-coders
5. **Documentation**: Comprehensive guides and docstrings
6. **Collaboration**: Professional structure welcomes contributors
7. **Reliability**: Proper error handling and logging
8. **Performance**: Configurable settings for optimization

## Backward Compatibility

The old files are preserved in `old_code/` for reference, but are not maintained.

For legacy workflows, you can still access the old code, but we strongly recommend migrating to the new structure.

## Questions?

- Check `README.md` for overview
- Read `docs/USAGE.md` for detailed usage
- See `QUICKSTART.md` for getting started
- Review code in `src/semantic_interlinker/` for implementation details

## Contributing

The new structure makes it easy to contribute:

1. Fork the repository
2. Create a feature branch
3. Add your changes in the appropriate module
4. Add tests
5. Submit a pull request

See the clear module organization and comprehensive docstrings for guidance.
