# Natural Language File Renamer

A CLI tool to batch-rename files using natural language commands. No dependencies—just Python 3.

![Demo](https://i.imgur.com/XYZ1234.gif)

## Features
- **Natural Language Parsing**: Rename files using commands like:
  - `"rename all .jpg to vacation_*.jpg"`
  - `"rename *.png to screenshot_###.png"`
  - `"rename file.txt to backup_file.txt"`
- **Dry Run Mode**: Preview changes before applying.
- **Counter Support**: Use `###` for auto-incrementing numbers (e.g., `vacation_001.jpg`).
- **Cross-Platform**: Works on Linux, macOS, and Windows.

## Installation
```bash
pip install --user git+https://github.com/Femirins/natural-language-file-renamer.git
```

## Usage
```bash
# Dry run (preview changes)
renamer "rename all .jpg to vacation_*.jpg" --directory /path/to/files --dry-run

# Apply changes
renamer "rename all .jpg to vacation_###.jpg" --directory /path/to/files
```

## Examples
| Command                                      | Result                          |
|----------------------------------------------|---------------------------------|
| `renamer "rename all .jpg to *.bak.jpg"`    | `file.jpg` → `file.bak.jpg`    |
| `renamer "rename *.png to img_###.png"`    | `a.png` → `img_001.png`        |
| `renamer "rename file.txt to backup.txt"`  | `file.txt` → `backup.txt`      |

## Limitations
- **No Undo**: Always use `--dry-run` first.
- **Case Sensitivity**: Commands are case-insensitive, but filenames are not.
- **Wildcards**: Only `*` and `###` are supported.

## License
MIT