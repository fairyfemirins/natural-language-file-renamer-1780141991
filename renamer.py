#!/usr/bin/env python3
"""
Natural Language File Renamer

A CLI tool to batch-rename files using natural language commands.
Example: "rename all .jpg to vacation_2026_*.jpg"
"""

import argparse
import os
import re
import sys
from typing import List, Optional


def parse_natural_language(command: str) -> dict:
    """
    Parse natural language commands into structured rename rules.
    Supported patterns:
    - "rename all .jpg to vacation_*.jpg"
    - "rename *.png to screenshot_###.png"
    - "rename file.txt to backup_file.txt"
    """
    # Extract "all" or "*.ext" patterns
    if "all" in command.lower():
        match = re.search(r'all\s+(\.\w+|\*\.\w+)', command, re.IGNORECASE)
        if not match:
            match = re.search(r'all\s+files', command, re.IGNORECASE)
            if match:
                source_pattern = "*"
            else:
                raise ValueError("Could not parse source pattern from command.")
        else:
            source_pattern = f"*{match.group(1)}"
    else:
        match = re.search(r'(\*\.\w+|\w+\.\w+)', command)
        if not match:
            raise ValueError("Could not parse source pattern from command.")
        source_pattern = match.group(1)

    # Extract destination pattern
    match = re.search(r'to\s+([\w*#]+\.\w+)', command, re.IGNORECASE)
    if not match:
        raise ValueError("Could not parse destination pattern from command.")
    dest_pattern = match.group(1)

    # Handle counters (e.g., "###" -> "{:03d}")
    if "#" in dest_pattern:
        num_hashes = dest_pattern.count("#")
        dest_pattern = dest_pattern.replace("#" * num_hashes, f"{{:0{num_hashes}d}}")

    return {
        "source_pattern": source_pattern,
        "dest_pattern": dest_pattern,
        "counter": "#" in match.group(1)
    }


def generate_new_name(source_name: str, dest_pattern: str, counter: Optional[int] = None) -> str:
    """Generate new filename from destination pattern."""
    if "{:0" in dest_pattern and counter is not None:
        return dest_pattern.format(counter)
    elif "*" in dest_pattern:
        # Replace wildcard with source stem
        stem = os.path.splitext(source_name)[0]
        return dest_pattern.replace("*", stem)
    else:
        return dest_pattern


def batch_rename(directory: str, source_pattern: str, dest_pattern: str, dry_run: bool = False) -> List[str]:
    """Batch rename files in directory matching source_pattern."""
    renamed_files = []
    counter = 1
    
    # Convert source_pattern to regex
    if source_pattern == "*":
        pattern_re = re.compile(r'.*')
    else:
        pattern_re = re.compile(
            source_pattern.replace(".", "\.").replace("*", ".*"),
            re.IGNORECASE
        )
    
    for filename in os.listdir(directory):
        if pattern_re.fullmatch(filename):
            new_name = generate_new_name(filename, dest_pattern, counter if "{:0" in dest_pattern else None)
            if not dry_run:
                os.rename(
                    os.path.join(directory, filename),
                    os.path.join(directory, new_name)
                )
            renamed_files.append(f"{filename} -> {new_name}")
            if "{:0" in dest_pattern:
                counter += 1
    
    return renamed_files


def main():
    parser = argparse.ArgumentParser(description="Natural Language File Renamer")
    parser.add_argument(
        "command",
        type=str,
        help="Natural language command (e.g., 'rename all .jpg to vacation_*.jpg')"
    )
    parser.add_argument(
        "-d", "--directory",
        type=str,
        default=".",
        help="Directory containing files to rename (default: current directory)"
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show what would be renamed without making changes"
    )
    
    args = parser.parse_args()
    
    try:
        parsed = parse_natural_language(args.command)
        renamed = batch_rename(
            args.directory,
            parsed["source_pattern"],
            parsed["dest_pattern"],
            args.dry_run
        )
        
        for rename in renamed:
            print(rename)
        
        if args.dry_run:
            print("\nDry run complete. No changes were made.")
        else:
            print(f"\nRenamed {len(renamed)} files.")
            
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()