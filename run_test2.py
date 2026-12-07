#!/usr/bin/env python
"""Quick test runner for module 5."""
import sys
sys.path.insert(0, "c:\\Users\\hp\\Workspaces\\FinnacleDesk")

from tests.test_module5 import *

tests = [
    ("test_the_signature_is_hmac_sha256_in_hex", test_the_signature_is_hmac_sha256_in_hex),
    ("test_a_good_link_works", test_a_good_link_works),
    ("test_a_changed_letter_is_refused", test_a_changed_letter_is_refused),
    ("test_a_link_signed_with_another_key_is_refused", test_a_link_signed_with_another_key_is_refused),
    ("test_a_badly_formed_token_is_refused", test_a_badly_formed_token_is_refused),
    ("test_an_expired_link_is_refused", test_an_expired_link_is_refused),
    ("test_the_first_click_records_the_decision", test_the_first_click_records_the_decision),
    ("test_a_second_click_changes_nothing", test_a_second_click_changes_nothing),
    ("test_a_claim_that_is_not_waiting_is_never_changed", test_a_claim_that_is_not_waiting_is_never_changed),
]

passed = 0
failed = 0

for name, test_func in tests:
    try:
        test_func()
        print(f"PASSED: {name}")
        passed += 1
    except Exception as e:
        print(f"FAILED: {name} - {e}")
        failed += 1

print(f"\n{passed} passed, {failed} failed")
sys.exit(0 if failed == 0 else 1)
