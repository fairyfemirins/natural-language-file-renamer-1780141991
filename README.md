# Natural Language File Renamer (nlrename)

A CLI tool to rename files using natural language patterns.

## Features
- Rename files using natural language (e.g., `"all PDFs to lowercase"`).
- Add today's date to filenames (e.g., `"add today's date to all files"`).
- Replace substrings in filenames (e.g., `"replace 'draft' with 'final'"`).
- Dry-run mode for previewing changes.

## Installation
```bash
pip install click python-dateutil
```

## Usage
```bash
# Rename all PDFs to lowercase
nlrename "all PDFs to lowercase" /path/to/files

# Add today's date to all files
nlrename "add today's date to all files" /path/to/files

# Replace 'draft' with 'final' in all filenames
nlrename "replace draft with final" /path/to/files

# Dry-run (preview changes)
nlrename "replace draft with final" /path/to/files --dry-run
```

## Examples
```bash
$ touch {DRAFT_report.pdf,FINAL_notes.txt}
$ nlrename "replace DRAFT with final" ./
Renamed: DRAFT_report.pdf -> final_report.pdf
```

## Technical Architecture
- **Language**: Python 3.11+
- **Dependencies**: `click`, `python-dateutil`
- **Pattern Matching**: Regex for natural language parsing.
- **File Operations**: `os.rename` for atomic file renaming.

## Limitations
- Case-sensitive filename matching (use `--dry-run` to preview).
- No support for recursive directory traversal (flat directory only).

## License
MIT# Note

This repository is published under `fairyfemirins` due to GitHub namespace restrictions. A transfer to `Femirins` is pending.

## Transfer Instructions

To request a transfer:
1. Open an issue in this repository.
2. Contact `@Femirins` on GitHub.

### Manual Transfer Process
1. Navigate to: [https://github.com/fairyfemirins/natural-language-file-renamer-1780141991/settings](https://github.com/fairyfemirins/natural-language-file-renamer-1780141991/settings)
2. Under "Danger Zone", select "Transfer ownership".
3. Enter the target namespace (`Femirins`) and confirm.
