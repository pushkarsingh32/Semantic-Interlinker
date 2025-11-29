# Old Code

This directory contains the original implementation files from the early version of the project.

These files have been refactored into the new professional structure in `src/semantic_interlinker/`.

## Migration Notes

The old code has been reorganized as follows:

- `bert_interlinker.py` → `src/semantic_interlinker/analyzers/`
- `new_semantic_interlinker.py` → `src/semantic_interlinker/` (multiple modules)
- `testing_file.py` → Refactored into proper modules
- `internal_link_2.py` → Concepts integrated into new analyzers

## Important

These files are kept for reference only. All new development should use the refactored codebase.

Do not use these files directly as they:
- Lack proper error handling
- Have hardcoded values
- Are not modular
- Don't follow best practices
