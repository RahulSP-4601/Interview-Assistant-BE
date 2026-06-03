#!/usr/bin/env python3

"""Check that all Python files are under 500 lines."""

import subprocess
import sys
from pathlib import Path

MAX_LINES = 500
RED = '\033[0;31m'
GREEN = '\033[0;32m'
NC = '\033[0m'


def get_staged_python_files():
    """Get all staged Python files."""
    try:
        result = subprocess.run(
            ["git", "diff", "--cached", "--name-only", "--diff-filter=ACM"],
            capture_output=True,
            text=True,
            check=True
        )
        files = result.stdout.strip().split('\n')
        return [f for f in files if f.endswith('.py') and Path(f).exists()]
    except subprocess.CalledProcessError:
        return []


def check_file_lines():
    """Check file line counts."""
    files = get_staged_python_files()

    if not files:
        return True

    violations = 0

    for file_path in files:
        # Skip venv, migrations, etc.
        if any(x in file_path for x in ['venv', 'migrations', '__pycache__']):
            continue

        try:
            with open(file_path, 'r') as f:
                line_count = len(f.readlines())

            if line_count > MAX_LINES:
                print(f"{RED}✗ {file_path}: {line_count} lines (exceeds {MAX_LINES}){NC}")
                violations += 1
        except Exception as e:
            print(f"Error reading {file_path}: {e}")

    if violations > 0:
        print(f"\n{RED}Found {violations} file(s) exceeding {MAX_LINES} lines{NC}")
        return False

    return True


if __name__ == "__main__":
    sys.exit(0 if check_file_lines() else 1)
