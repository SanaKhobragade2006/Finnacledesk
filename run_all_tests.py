#!/usr/bin/env python
"""Run all pytest tests and show summary."""
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "-m", "pytest", "tests/", "-v", "--tb=short"],
    cwd=r"c:\Users\hp\Workspaces\FinnacleDesk"
)
sys.exit(result.returncode)
