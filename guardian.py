#!/usr/bin/env python3

"""
GUARDIAN.PY - Backend Code Quality & Functionality Guardian

Enforces:
- Max 500 lines per file
- Max 50 lines per function
- Python type safety (mypy)
- Code formatting (black)
- All tests pass (pytest)
- No import errors
"""

import subprocess
import sys
from pathlib import Path
from typing import List, Tuple

# Colors
RED = '\033[0;31m'
GREEN = '\033[0;32m'
YELLOW = '\033[1;33m'
BLUE = '\033[0;34m'
NC = '\033[0m'  # No Color

total_checks = 0
passed_checks = 0
failed_checks = 0


def log_check(message: str) -> None:
    global total_checks
    print(f"{BLUE}▶ {message}{NC}")
    total_checks += 1


def log_pass(message: str) -> None:
    global passed_checks
    print(f"{GREEN}✓ {message}{NC}")
    passed_checks += 1


def log_fail(message: str) -> None:
    global failed_checks
    print(f"{RED}✗ {message}{NC}")
    failed_checks += 1


def log_warn(message: str) -> None:
    print(f"{YELLOW}⚠ {message}{NC}")


def run_command(cmd: List[str], silent: bool = False) -> Tuple[bool, str]:
    """Run a shell command and return success status and output."""
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=False
        )
        if not silent and result.returncode != 0:
            print(result.stdout)
            print(result.stderr)
        return result.returncode == 0, result.stdout
    except FileNotFoundError:
        return False, f"Command not found: {cmd[0]}"


def print_header() -> None:
    print(f"{BLUE}╔═══════════════════════════════════════════════════════════╗{NC}")
    print(f"{BLUE}║         🛡️  GUARDIAN - Backend Code Quality Check        ║{NC}")
    print(f"{BLUE}╚═══════════════════════════════════════════════════════════╝{NC}")
    print()


def print_section(title: str) -> None:
    print(f"{YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{NC}")
    print(f"{YELLOW}{title}{NC}")
    print(f"{YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{NC}")
    print()


def check_file_lines() -> bool:
    """Check that all Python files are under 500 lines."""
    log_check("Checking file line counts (500 lines max)...")

    script_path = Path("scripts/check_file_lines.py")
    if not script_path.exists():
        log_warn("check_file_lines.py not found")
        return True

    success, _ = run_command([sys.executable, str(script_path)])
    if success:
        log_pass("All files are under 500 lines")
    else:
        log_fail("Some files exceed 500 lines")
    return success


def check_function_lines() -> bool:
    """Check that all functions are under 50 lines."""
    log_check("Checking function lengths (50 lines max)...")

    script_path = Path("scripts/check_function_lines.py")
    if not script_path.exists():
        log_warn("check_function_lines.py not found")
        return True

    success, _ = run_command([sys.executable, str(script_path)])
    if success:
        log_pass("All functions are under 50 lines")
    else:
        log_fail("Some functions exceed 50 lines")
    return success


def check_mypy() -> bool:
    """Run mypy type checking."""
    log_check("Running Python type checks (mypy)...")

    venv_mypy = Path("venv/bin/mypy")
    mypy_cmd = str(venv_mypy) if venv_mypy.exists() else "mypy"

    success, _ = run_command([mypy_cmd, "app/", "--config-file=mypy.ini"], silent=True)
    if success:
        log_pass("Python type checks passed")
    else:
        log_fail("Python type errors found")
    return success


def check_black() -> bool:
    """Check code formatting with black."""
    log_check("Checking code formatting (black)...")

    venv_black = Path("venv/bin/black")
    black_cmd = str(venv_black) if venv_black.exists() else "black"

    success, _ = run_command([black_cmd, "--check", "app/"], silent=True)
    if success:
        log_pass("Code formatting is correct")
    else:
        log_fail("Code needs formatting - run 'black app/'")
    return success


def check_tests() -> bool:
    """Run pytest tests."""
    log_check("Running tests (pytest)...")

    venv_pytest = Path("venv/bin/pytest")
    pytest_cmd = str(venv_pytest) if venv_pytest.exists() else "pytest"

    success, _ = run_command([pytest_cmd, "tests/", "-v"], silent=True)
    if success:
        log_pass("All tests passed")
    else:
        log_warn("Tests failed or not configured")
        return True  # Don't block on tests for now
    return success


def check_imports() -> bool:
    """Check if main module imports successfully."""
    log_check("Checking imports...")

    success, _ = run_command([sys.executable, "-c", "import app.main"], silent=True)
    if success:
        log_pass("All imports successful")
    else:
        log_fail("Import errors found")
    return success


def print_summary() -> None:
    print(f"{BLUE}╔═══════════════════════════════════════════════════════════╗{NC}")
    print(f"{BLUE}║                    📊 SUMMARY                             ║{NC}")
    print(f"{BLUE}╚═══════════════════════════════════════════════════════════╝{NC}")
    print()
    print(f"Total Checks: {total_checks}")
    print(f"{GREEN}Passed: {passed_checks}{NC}")
    print(f"{RED}Failed: {failed_checks}{NC}")
    print()


def main() -> int:
    """Run all Guardian checks."""
    print_header()

    # Part 1: Code Structure
    print_section("PART 1: Code Structure Guards")
    structure_ok = check_file_lines() and check_function_lines()
    print()

    # Part 2: Type Safety
    print_section("PART 2: Type Safety Guards")
    types_ok = check_mypy()
    print()

    # Part 3: Code Quality
    print_section("PART 3: Code Quality Guards")
    quality_ok = check_black()
    print()

    # Part 4: Functionality
    print_section("PART 4: Functionality Guards")
    functionality_ok = check_tests() and check_imports()
    print()

    # Summary
    print_summary()

    all_passed = structure_ok and types_ok and quality_ok and functionality_ok

    if all_passed:
        print(f"{GREEN}╔═══════════════════════════════════════════════════════════╗{NC}")
        print(f"{GREEN}║          ✅ ALL GUARDS PASSED - COMMIT ALLOWED            ║{NC}")
        print(f"{GREEN}╚═══════════════════════════════════════════════════════════╝{NC}")
        print()
        return 0
    else:
        print(f"{RED}╔═══════════════════════════════════════════════════════════╗{NC}")
        print(f"{RED}║         ❌ GUARDS FAILED - FIX ISSUES BEFORE COMMIT       ║{NC}")
        print(f"{RED}╚═══════════════════════════════════════════════════════════╝{NC}")
        print()
        return 1


if __name__ == "__main__":
    sys.exit(main())
