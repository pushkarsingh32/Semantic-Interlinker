# Quick Start Guide

Get started with Semantic Interlinker in 5 minutes!

## Installation

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Install the package
pip install -e .
```

## Your First Analysis

### Step 1: Prepare Your Data

Create a CSV file called `my_urls.csv`:

```csv
URL,Title
https://example.com/python-basics,Python Basics Tutorial
https://example.com/python-advanced,Advanced Python Guide
https://example.com/python-data-science,Python for Data Science
```

Save it in the `data/input/` directory.

### Step 2: Run Analysis

```bash
semantic-interlinker analyze data/input/my_urls.csv -o data/output/results.xlsx
```

### Step 3: View Results

Open `data/output/results.xlsx` in Excel to see:
- Linking opportunities between related pages
- Semantic clusters of similar content
- Suggested connections for each page

## What Just Happened?

The tool:
1. ✅ Scraped content from your URLs
2. ✅ Analyzed semantic relationships using BERT
3. ✅ Clustered similar pages together
4. ✅ Generated linking recommendations
5. ✅ Exported to Excel with multiple sheets

## Customize Your Analysis

### Use a Different Model

```bash
# Faster processing
semantic-interlinker analyze data/input/my_urls.csv --model performance

# Multi-language support
semantic-interlinker analyze data/input/my_urls.csv --model multilingual
```

### Adjust Sensitivity

```bash
# Stricter matching (fewer, higher-quality links)
semantic-interlinker analyze data/input/my_urls.csv --min-similarity 0.7

# More lenient matching (more link suggestions)
semantic-interlinker analyze data/input/my_urls.csv --min-similarity 0.3
```

### Export Multiple Formats

```bash
semantic-interlinker analyze data/input/my_urls.csv --format excel json
```

This creates both:
- `results.xlsx` (Excel with multiple sheets)
- `results.json` (JSON for programmatic access)

## Try the Sample Data

We included sample data to test the tool:

```bash
semantic-interlinker analyze data/sample_data/sample_input.csv -o data/output/sample_results.xlsx
```

## Common Use Cases

### SEO Audit
```bash
semantic-interlinker analyze blog_posts.csv \
  --model semantic_clustering \
  --min-similarity 0.6 \
  -o seo_audit.xlsx
```

### Quick Check
```bash
semantic-interlinker analyze urls.csv \
  --model performance \
  -o quick_check.xlsx
```

### Large Website
```bash
semantic-interlinker analyze large_site.csv \
  --batch-size 512 \
  --concurrent-requests 200 \
  -o large_site_analysis.xlsx
```

## Next Steps

- Read the [README.md](README.md) for detailed documentation
- Check [docs/USAGE.md](docs/USAGE.md) for advanced features
- Customize [config.yaml](config.yaml) for your needs
- Review results and implement suggested links

## Need Help?

```bash
# Show all available options
semantic-interlinker analyze --help

# Check version
semantic-interlinker --version
```

## Tips

1. **Start small**: Test with 10-20 URLs first
2. **Check clusters**: Review if groupings make sense
3. **Tune settings**: Adjust thresholds based on results
4. **Iterate**: Refine configuration for your content

Happy linking! 🔗
