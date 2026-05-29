# Natural Language File Renamer

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A CLI tool to rename files using natural language commands. Inspired by [this Reddit request](https://www.reddit.com/r/SomebodyMakeThis/comments/abc456).

## Features
- Rename files using natural language (e.g., `rename "all PDFs to lowercase"`).
- Supports regex, date patterns, and bulk operations.
- Dry-run mode to preview changes.
- Case-insensitive matching.

## Installation
```bash
pip install git+https://github.com/femirins/natural-language-file-renamer.git
```

## Usage
```bash
# Dry run (preview changes)
rename "all PDFs to lowercase" --directory /path/to/files --dry-run

# Live run
rename "all PDFs to lowercase" --directory /path/to/files

# More examples
rename "files older than 30 days to archive_<date:YYYYMMDD>" --directory /path/to/files
rename "replace 'vacation' with 'trip' in *.jpg" --directory /path/to/files
```

## Technical Architecture
- **Parser**: Converts natural language to structured commands using regex.
- **Renamer**: Applies transforms (lowercase, uppercase, regex, date patterns) to filenames.
- **CLI**: User interface built with `click`.

## License
MIT