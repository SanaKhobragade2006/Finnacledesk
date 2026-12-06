#!/usr/bin/env python
"""Quick test to verify guard and agent implementation."""

import sys

# Test 1: Guard refuses another employee's ID
print("Test 1: Guard refuses another employee's ID...")
import guard
result1 = guard.refusal_for("Show me E012's claims", "E017")
assert result1 is not None, "Should refuse"
assert "title" in result1 and "reason" in result1, "Should have title and reason"
print(f"  PASS: {result1}")

# Test 2: Guard allows asker's own ID
print("\nTest 2: Guard allows asker's own ID...")
result2 = guard.refusal_for("Show me E017's claims", "E017")
assert result2 is None, "Should not refuse"
print("  PASS: Returns None")

# Test 3: Guard allows no ID
print("\nTest 3: Guard allows message with no ID...")
result3 = guard.refusal_for("What is my meal limit?", "E017")
assert result3 is None, "Should not refuse"
print("  PASS: Returns None")

# Test 4: Import agent module (syntax check)
print("\nTest 4: Agent module imports...")
import agent
assert hasattr(agent, "answer"), "Should have answer function"
assert agent.MAX_AI_CALLS == 4, "MAX_AI_CALLS should be 4"
print("  PASS: Agent module loaded")

print("\n" + "="*60)
print("All quick tests passed!")
print("="*60)
