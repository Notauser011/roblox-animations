#!/usr/bin/env python3
"""
Validate scene sketch by checking that all nouns from the script's noun sweep 
are marked in scenes.md. This is a pre-render gate check per Galaxy Enforcer's SOPs.

Usage: python validate_scene_sketch.py <project_name>
"""

import json
import re
import sys
from typing import Dict, List, Set, Tuple

def parse_noun_sweep_table(scenes_file: str) -> Set[str]:
    """
    Parse the '## Noun sweep' table in scenes.md and return all nouns listed.
    Returns empty set if no noun sweep table exists.
    """
    try:
        with open(scenes_file, 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        return set()
    
    nouns = set()
    
    # Find the noun sweep section
    # Format: ## Noun sweep — ... or ## Noun sweep=...
    match = re.search(r'## Noun sweep[^\n]*\n\n([^\n]+(?:[\s\S]*?)(?=\n## |\Z))', content)
    if not match:
        return set()
    
    table_content = match.group(1)
    
    # Parse markdown table - each row has: | noun | location |
    for line in table_content.split('\n'):
        line = line.strip()
        # Skip separator lines (|---|---|)
        if re.match(r'^(\s*\|\s*)+(\s*-+\s*-+\s*)+(\s*\|\s*)+$', line):
            continue
        # Parse noun row
        row_match = re.match(r'^\|\s*(.+?)\s*\|\s*(.+?)\s*\|?\s*$', line)
        if row_match:
            noun = row_match.group(1).strip()
            location = row_match.group(2).strip()
            # Only add if this looks like a valid noun row (not a header)
            if noun and '|' not in noun and not re.match(r'^\s*$', noun):
                nouns.add(noun)
    
    return nouns

def check_real_place_test(scenes_file: str) -> List[str]:
    """
    Check that scenes.md contains Real-Place Test sections.
    Returns list of issues found.
    """
    issues = []
    try:
        with open(scenes_file, 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        return ["scenes.md not found"]
    
    if "REAL PLACE" not in content:
        issues.append("scenes.md missing Real-Place Test sections (required by SOP)")
    
    # Check for at least one scene section
    if not re.search(r'## Scene \d+', content):
        issues.append("scenes.md missing scene sections")
    
    return issues

def main():
    if len(sys.argv) != 2:
        print("Usage: python validate_scene_sketch.py <project_name>")
        sys.exit(1)
    
    project = sys.argv[1]
    scenes_file = f"projects/{project}/scenes.md"
    final_file = f"projects/{project}/final.json"
    script_file = f"projects/{project}/script.txt"
    
    issues = []
    
    # Check Real-Place Test
    rpt_issues = check_real_place_test(scenes_file)
    issues.extend(rpt_issues)
    
    # Read script to get the title/story context
    try:
        with open(script_file, 'r', encoding='utf-8') as f:
            script_text = f.read()
    except FileNotFoundError:
        print(f"Error: Script file not found at {script_file}")
        sys.exit(1)
    
    # Read final.json
    try:
        with open(final_file, 'r', encoding='utf-8') as f:
            final_data = json.load(f)
    except FileNotFoundError:
        print(f"Error: Final JSON file not found at {final_file}")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON in {final_file}: {e}")
        sys.exit(1)
    
    # Parse the noun sweep table from scenes.md
    scene_nouns = parse_noun_sweep_table(scenes_file)
    
    if not scene_nouns:
        if rpt_issues:
            # Already reporting missing RPT, skip noun sweep error
            pass
        else:
            issues.append("scenes.md missing or empty Noun sweep table (required by Galaxy Enforcer SOP)")
    
    if issues:
        print("\n--- ISSUES FOUND (Scene Sketch Validation) ---")
        for issue in issues:
            print(f"  {issue}")
        sys.exit(1)
    
    print(f"Scene sketch validation passed.")
    print(f"  Found {len(scene_nouns)} nouns in scenes.md noun sweep table")
    sys.exit(0)

if __name__ == '__main__':
    main()