#!/usr/bin/env python
"""Run all tests manually."""
import sys
import os
os.chdir(r"c:\Users\hp\Workspaces\FinnacleDesk")
sys.path.insert(0, r"c:\Users\hp\Workspaces\FinnacleDesk")

# Import all test modules
test_files = [
    "tests.test_given_approvals",
    "tests.test_given_handler",
    "tests.test_given_receipts",
    "tests.test_module3a",
    "tests.test_module3b",
    "tests.test_module4",
    "tests.test_module5",
]

passed = 0
failed = 0
test_results = []

for module_name in test_files:
    try:
        module = __import__(module_name, fromlist=[''])
        # Get all test functions
        test_funcs = [name for name in dir(module) if name.startswith('test_')]
        
        for test_name in test_funcs:
            test_func = getattr(module, test_name)
            if callable(test_func):
                try:
                    test_func()
                    passed += 1
                    test_results.append(f"PASSED: {module_name}.{test_name}")
                except Exception as e:
                    failed += 1
                    test_results.append(f"FAILED: {module_name}.{test_name} - {str(e)[:80]}")
    except Exception as e:
        print(f"Error loading {module_name}: {e}")

# Print summary
for result in test_results:
    print(result)

print(f"\n{'='*70}")
print(f"SUMMARY: {passed} passed, {failed} failed")
print(f"{'='*70}")

sys.exit(0 if failed == 0 else 1)
