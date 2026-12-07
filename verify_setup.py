#!/usr/bin/env python
"""Verify setup manually."""
import os
import sys
from pathlib import Path
from dotenv import load_dotenv

os.chdir(r"c:\Users\hp\Workspaces\FinnacleDesk")
load_dotenv()

print("=" * 60)
print("Setup Verification")
print("=" * 60)

# Check APP_NOW
app_now = os.getenv("APP_NOW")
if app_now and app_now.strip():
    print(f"PASS: APP_NOW is set")
else:
    print(f"FAIL: APP_NOW is missing")
    sys.exit(1)

# Check other env vars
required = ["GEMINI_API_KEY", "LANGSMITH_API_KEY", "LANGSMITH_TRACING", "LANGSMITH_PROJECT"]
all_present = True
for var in required:
    value = os.getenv(var)
    if value and value.strip():
        print(f"PASS: {var} is set")
    else:
        print(f"FAIL: {var} is missing")
        all_present = False

if all_present:
    print("=" * 60)
    print("All required settings present")
    print("=" * 60)
    sys.exit(0)
else:
    sys.exit(1)
