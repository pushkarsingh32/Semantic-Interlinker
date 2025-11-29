# Sample Data

This directory contains sample input files for testing the Semantic Interlinker.

## sample_input.csv

A sample CSV file with URLs and titles that can be used to test the tool.

### Usage

```bash
# Run analysis on sample data
semantic-interlinker analyze data/sample_data/sample_input.csv -o data/output/sample_results.xlsx

# Or with specific settings
semantic-interlinker analyze data/sample_data/sample_input.csv \
  --model performance \
  --min-similarity 0.5 \
  -o data/output/sample_results
```

## Creating Your Own Input

Your CSV should have at least these columns:

- `URL`: The full URL of the page
- `Title`: (Optional) The page title

Additional columns are ignored.

Example:

```csv
URL,Title
https://example.com/page1,First Page Title
https://example.com/page2,Second Page Title
https://example.com/page3,Third Page Title
```
