#!/usr/bin/env python3

"""Check that all Python functions are under 50 lines."""

import ast
import subprocess
import sys
from pathlib import Path
from typing import List, Tuple

MAX_LINES = 50
RED = '\033[0;31m'
GREEN = '\033[0;32m'
NC = '\033[0m'


def get_staged_python_files() -> List[str]:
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


def count_function_lines(node: ast.FunctionDef, lines: List[str]) -> int:
    """Count lines in a function (excluding decorators and docstring)."""
    start_line = node.lineno
    end_line = node.end_lineno or start_line

    # Subtract decorator lines
    if node.decorator_list:
        start_line = node.decorator_list[-1].end_lineno + 1

    # Subtract docstring if present
    if (isinstance(node.body[0], ast.Expr) and
            isinstance(node.body[0].value, (ast.Str, ast.Constant))):
        if node.body[0].end_lineno:
            start_line = node.body[0].end_lineno + 1

    return end_line - start_line + 1


def check_functions_in_file(file_path: str) -> List[Tuple[str, int, int]]:
    """Check all functions in a file. Returns list of (func_name, line_num, line_count)."""
    violations = []

    try:
        with open(file_path, 'r') as f:
            content = f.read()
            lines = content.splitlines()

        tree = ast.parse(content, filename=file_path)

        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                func_lines = count_function_lines(node, lines)
                if func_lines > MAX_LINES:
                    violations.append((node.name, node.lineno, func_lines))

    except Exception as e:
        print(f"Error parsing {file_path}: {e}")

    return violations


def check_function_lines() -> bool:
    """Check function line counts."""
    files = get_staged_python_files()

    if not files:
        return True

    total_violations = 0

    for file_path in files:
        # Skip venv, migrations, etc.
        if any(x in file_path for x in ['venv', 'migrations', '__pycache__']):
            continue

        violations = check_functions_in_file(file_path)

        for func_name, line_num, line_count in violations:
            print(f"{RED}✗ {file_path}:{line_num} - Function '{func_name}': {line_count} lines{NC}")
            total_violations += 1

    if total_violations > 0:
        print(f"\n{RED}Found {total_violations} function(s) exceeding {MAX_LINES} lines{NC}")
        return False

    return True


if __name__ == "__main__":
    sys.exit(0 if check_function_lines() else 1)
