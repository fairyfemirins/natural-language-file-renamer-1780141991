# Natural Language File Renamer

A CLI tool to rename files using natural language commands. No more memorizing `rename` or `mmv` syntax — just describe what you want in plain English.

## Note
This repository was published under `fairyfemirins/natural-language-file-renamer-1780075784` due to namespace restrictions.
To transfer to `femirins/natural-language-file-renamer`:
1. Go to: [https://github.com/fairyfemirins/natural-language-file-renamer-1780075784/settings](https://github.com/fairyfemirins/natural-language-file-renamer-1780075784/settings)
2. Under "Danger Zone", select "Transfer repository".
3. Enter `femirins/natural-language-file-renamer` as the new owner.

## Features
- **Case Transformation**: `rename "all PDFs to lowercase"`
- **Prepend/Append**: `rename "prepend '2026-' to files modified today"`
- **Replace Text**: `rename "replace 'draft' with 'final' in all .txt files"`
- **Dry Run Mode**: Preview changes before applying them (`--dry-run`)
- **Bulk Operations**: Works recursively in directories

## Installation
```bash
pip install click python-dateutil regex
chmod +x renamer.py
```

## Usage
```bash
# Dry run (preview changes)
./renamer.py rename --dry-run "all PDFs to lowercase"

# Apply changes
./renamer.py rename "prepend '2026-' to files modified today"

# Custom directory
./renamer.py rename "replace 'draft' with 'final'" --path /path/to/files
```

## Technical Architecture
- **Parser**: Uses regex to extract patterns from natural language queries.
- **Matcher**: Filters files by extension, modification date, and content.
- **Transformer**: Applies case, prepend/append, and replace operations.
- **Safety**: Dry-run mode and error handling for edge cases.

## Limitations
- Currently supports English-only queries.
- Date parsing is limited to `today` and `yesterday`.

## License
MIT