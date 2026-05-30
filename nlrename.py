#!/usr/bin/env python3
"""
Natural Language File Renamer (nlrename)
A CLI tool to rename files using natural language patterns.

Examples:
  nlrename "all PDFs to lowercase" /path/to/files
  nlrename "add today's date to all files" /path/to/files
  nlrename "replace 'draft' with 'final'" /path/to/files
"""

import os
import re
import click
from datetime import datetime


def parse_instruction(instruction: str, path: str, dry_run: bool = False) -> None:
    """Parse natural language instruction and rename files."""
    instruction = instruction.strip()
    files = [f for f in os.listdir(path) if os.path.isfile(os.path.join(path, f))]
    
    # Case transformations
    if "lowercase" in instruction.lower():
        for filename in files:
            if "pdf" in instruction and not filename.lower().endswith(".pdf"):
                continue
            new_name = filename.lower()
            if not dry_run:
                os.rename(
                    os.path.join(path, filename),
                    os.path.join(path, new_name)
                )
                click.echo(f"Renamed: {filename} -> {new_name}")
            else:
                click.echo(f"[DRY RUN] Would rename: {filename} -> {new_name}")
    
    # Date patterns
    elif "today's date" in instruction:
        today = datetime.now().strftime("%Y-%m-%d")
        for filename in files:
            name, ext = os.path.splitext(filename)
            new_name = f"{today}_{name}{ext}"
            if not dry_run:
                os.rename(
                    os.path.join(path, filename),
                    os.path.join(path, new_name)
                )
                click.echo(f"Renamed: {filename} -> {new_name}")
            else:
                click.echo(f"[DRY RUN] Would rename: {filename} -> {new_name}")
    
    # Regex replacements
    elif "replace" in instruction.lower():
        pattern = re.search(r'replace\s+(.+?)\s+with\s+(.+)', instruction, re.IGNORECASE)
        if pattern:
            old, new = pattern.groups()
            for filename in files:
                new_name = filename.replace(old.strip(), new.strip())
                if new_name != filename:
                    if not dry_run:
                        os.rename(
                            os.path.join(path, filename),
                            os.path.join(path, new_name)
                        )
                        click.echo(f"Renamed: {filename} -> {new_name}")
                    else:
                        click.echo(f"[DRY RUN] Would rename: {filename} -> {new_name}")
        else:
            click.echo("Invalid 'replace' instruction. Example: 'replace draft with final'")
            return

    # Default: no-op
    else:
        click.echo("No valid instruction detected. Examples:")
        click.echo("  nlrename 'all PDFs to lowercase' /path/to/files")
        click.echo("  nlrename 'add today\'s date to all files' /path/to/files")
        click.echo("  nlrename 'replace draft with final' /path/to/files")


@click.command()
@click.argument("instruction", type=str)
@click.argument("path", type=click.Path(exists=True))
@click.option("--dry-run", is_flag=True, help="Preview changes without renaming.")
def cli(instruction: str, path: str, dry_run: bool) -> None:
    """CLI entrypoint."""
    if dry_run:
        click.echo("[DRY RUN] Would execute:")
    parse_instruction(instruction, path, dry_run)


if __name__ == "__main__":
    cli()