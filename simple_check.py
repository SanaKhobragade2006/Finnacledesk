#!/usr/bin/env python
"""Simple check runner."""
import sys
import os

os.chdir(r"c:\Users\hp\Workspaces\FinnacleDesk")
sys.path.insert(0, r"c:\Users\hp\Workspaces\FinnacleDesk")

# Import and run check functions
from dotenv import load_dotenv
load_dotenv()

print("=" * 60)
print("FinnacleDesk - Setup Verification")
print("=" * 60)

# Check env
required = ["GEMINI_API_KEY", "LANGSMITH_API_KEY", "LANGSMITH_TRACING", "LANGSMITH_PROJECT", "APP_NOW"]
missing = []
for setting in required:
    value = os.getenv(setting)
    if not value or not value.strip():
        missing.append(setting)

if missing:
    print(f"FAIL: Missing .env settings: {', '.join(missing)}")
    sys.exit(1)
else:
    print("PASS: All .env settings have values")

# Check chat page
try:
    from fastapi.testclient import TestClient
    from main import app
    client = TestClient(app)
    response = client.get("/")
    if response.status_code == 200 and "text/html" in response.headers.get("content-type", ""):
        print("PASS: GET / returns the chat page")
    else:
        print("FAIL: GET / doesn't return HTML")
        sys.exit(1)
except Exception as e:
    print(f"FAIL: Could not test chat page: {e}")
    sys.exit(1)

print("=" * 60)
print("All checks PASS")
print("=" * 60)
