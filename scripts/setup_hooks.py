#!/usr/bin/env python3

"""Setup Guardian pre-commit hooks for backend."""

import os
import subprocess
import sys
from pathlib import Path

GREEN = '\033[0;32m'
BLUE = '\033[0;34m'
RED = '\033[0;31m'
NC = '\033[0m'


def run_command(cmd, check=True):
    """Run a command."""
    try:
        subprocess.run(cmd, check=check, shell=isinstance(cmd, str))
        return True
    except subprocess.CalledProcessError:
        return False


def main():
    print(f"{BLUE}Setting up Guardian hooks for Backend...{NC}\n")

    # Check if we're in a git repo
    if not Path(".git").exists():
        print(f"{RED}Error: Not in a Git repository root{NC}")
        sys.exit(1)

    # Create hooks directory
    Path(".git/hooks").mkdir(exist_ok=True)
    Path(".git-hooks").mkdir(exist_ok=True)

    # Create pre-commit hook
    pre_commit_content = """#!/bin/bash
python3 guardian.py
EXIT_CODE=$?

if [ $EXIT_CODE -ne 0 ]; then
    echo ""
    echo "❌ Commit blocked by Guardian"
    echo "Fix the issues above and try again"
    echo ""
    exit 1
fi

echo ""
echo "✅ Guardian checks passed - proceeding with commit"
echo ""
exit 0
"""

    pre_commit_path = Path(".git/hooks/pre-commit")
    pre_commit_path.write_text(pre_commit_content)
    pre_commit_path.chmod(0o755)

    # Make guardian.py executable
    Path("guardian.py").chmod(0o755)

    # Make scripts executable
    for script in Path("scripts").glob("*.py"):
        script.chmod(0o755)

    print(f"{GREEN}✓ Pre-commit hook installed{NC}\n")

    # Setup virtual environment if it doesn't exist
    if not Path("venv").exists():
        print("Creating Python virtual environment...")
        run_command([sys.executable, "-m", "venv", "venv"])

    # Install dev dependencies
    print("Installing dev dependencies...")
    venv_pip = "venv/bin/pip" if os.name != 'nt' else "venv\\Scripts\\pip"

    if Path(venv_pip).exists() or Path(venv_pip + ".exe").exists():
        run_command([venv_pip, "install", "mypy", "black", "pytest", "flake8"], check=False)

    print(f"\n{GREEN}╔═══════════════════════════════════════════════════════════╗{NC}")
    print(f"{GREEN}║           ✅ Guardian Setup Complete!                     ║{NC}")
    print(f"{GREEN}╚═══════════════════════════════════════════════════════════╝{NC}\n")
    print("Test it with: python3 guardian.py\n")


if __name__ == "__main__":
    main()
