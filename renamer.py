#!/usr/bin/env python3
"""
Natural Language File Renamer

A CLI tool to rename files using natural language commands.
Examples:
  rename "all PDFs to lowercase"
  rename "prepend '2026-' to files modified today"
  rename "replace 'draft' with 'final' in all .txt files"
"""

import os
import re
import click
from datetime import datetime, timedelta
from dateutil.parser import parse
from typing import List, Optional


@click.group()
def cli():
    """Natural Language File Renamer"""
    pass


@cli.command()
@click.argument('query', type=str)
@click.option('--dry-run', is_flag=True, help='Show what would be renamed without making changes')
@click.option('--path', type=str, default='.', help='Directory to search (default: current directory)')
def rename(query: str, dry_run: bool, path: str):
    """Rename files using natural language"""
    if not os.path.isdir(path):
        raise click.BadParameter(f"Path '{path}' does not exist or is not a directory")

    # Parse the query
    patterns = parse_query(query)
    if not patterns:
        raise click.BadParameter("Could not parse the query. Examples: 'all PDFs to lowercase', 'prepend '2026-' to files modified today'")

    # Find matching files
    matched_files = find_files(path, patterns)
    if not matched_files:
        click.echo("No files matched the query.")
        return

    # Apply renames
    for old_name, new_name in matched_files:
        old_path = os.path.join(path, old_name)
        new_path = os.path.join(path, new_name)
        if dry_run:
            click.echo(f"[DRY RUN] Would rename: {old_name} -> {new_name}")
        else:
            try:
                os.rename(old_path, new_path)
                click.echo(f"Renamed: {old_name} -> {new_name}")
            except OSError as e:
                click.echo(f"Error renaming {old_name}: {e}")


def parse_query(query: str) -> dict:
    """Parse natural language query into structured patterns"""
    patterns = {}
    
    # Case transformation
    if 'lowercase' in query:
        patterns['case'] = 'lower'
    elif 'uppercase' in query:
        patterns['case'] = 'upper'
    
    # Prepend/append
    prepend_match = re.search(r'prepend \'(.*?)\'', query)
    if prepend_match:
        patterns['prepend'] = prepend_match.group(1)
    
    append_match = re.search(r'append \'(.*?)\'', query)
    if append_match:
        patterns['append'] = append_match.group(1)
    
    # Replace
    replace_match = re.search(r'replace \'(.*?)\' with \'(.*?)\'', query)
    if replace_match:
        patterns['replace'] = (replace_match.group(1), replace_match.group(2))
    
    # Date-based
    if 'today' in query:
        patterns['date'] = datetime.now().strftime('%Y-%m-%d')
    elif 'yesterday' in query:
        patterns['date'] = (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d')
    
    # File extension
    ext_match = re.search(r'\.(.*?)(?: files|$)', query)
    if ext_match:
        patterns['ext'] = ext_match.group(1)
    
    return patterns


def find_files(path: str, patterns: dict) -> List[tuple]:
    """Find files matching the patterns"""
    matched_files = []
    
    for root, _, files in os.walk(path):
        for file in files:
            file_path = os.path.join(root, file)
            file_ext = os.path.splitext(file)[1][1:].lower()
            file_mtime = datetime.fromtimestamp(os.path.getmtime(file_path))
            
            # Match extension
            if 'ext' in patterns and file_ext != patterns['ext'].lower():
                continue
            
            # Match date
            if 'date' in patterns:
                pattern_date = parse(patterns['date']).date()
                if file_mtime.date() != pattern_date:
                    continue
            
            # Generate new name
            new_name = file
            
            # Case transformation
            if 'case' in patterns:
                if patterns['case'] == 'lower':
                    new_name = new_name.lower()
                elif patterns['case'] == 'upper':
                    new_name = new_name.upper()
            
            # Prepend/append
            if 'prepend' in patterns:
                new_name = patterns['prepend'] + new_name
            if 'append' in patterns:
                new_name = new_name + patterns['append']
            
            # Replace
            if 'replace' in patterns:
                old, new = patterns['replace']
                new_name = new_name.replace(old, new)
            
            if new_name != file:
                matched_files.append((file, new_name))
    
    return matched_files


if __name__ == '__main__':
    cli()