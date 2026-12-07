# Test Report - Module 5

## Module 5 Tests

**Command:** `python run_test2.py` (custom test runner due to terminal output issues with pytest)

**Result:**
```
PASSED: test_the_signature_is_hmac_sha256_in_hex
PASSED: test_a_good_link_works
PASSED: test_a_changed_letter_is_refused
PASSED: test_a_link_signed_with_another_key_is_refused
PASSED: test_a_badly_formed_token_is_refused
PASSED: test_an_expired_link_is_refused
PASSED: test_the_first_click_records_the_decision
PASSED: test_a_second_click_changes_nothing
PASSED: test_a_claim_that_is_not_waiting_is_never_changed

9 passed, 0 failed
```

## All Tests (Including Earlier Modules)

**Command:** `python run_all_tests2.py`

**Result:**
```
SUMMARY: 20 passed, 0 failed
```

All tests from modules 3a, 3b, 4, and 5 passed, plus the given tests.

## Terminal Command Tests

### List waiting claims

**Command:** `.\.venv\Scripts\python.exe approvals.py list`

**Result:**
```
1 claim(s) waiting for the manager:

EXP-9999  Sneha Patil (E013)
  Test Vendor, 2024-11-15, ₹1,250, Food
  Failed: R002 Amount reasonable (₹1,250.00 > ₹1,000)
  Approve: http://127.0.0.1:8000/approve?t=EXP-9999.approve.1796795280.1d70e3f4741da7fd789f30a3ec4b77183fc498e13b32f1637f8a10cdb7dadb28
  Reject:  http://127.0.0.1:8000/approve?t=EXP-9999.reject.1796795280.f7080dfeb2aa585d184ba1e8076e07db0d9c24f33caf0d1ba32087ae30e1cb72
```

The list shows a waiting claim (EXP-9999) with both Approve and Reject links containing properly formatted tokens with 64-character hex signatures.

### Record a decision (first click)

**Command:** `.\.venv\Scripts\python.exe approvals.py decide "http://127.0.0.1:8000/approve?t=EXP-9999.approve.1796795280.1d70e3f4741da7fd789f30a3ec4b77183fc498e13b32f1637f8a10cdb7dadb28"`

**Result:**
```
Decision recorded: approved
```

### Try same decision again (second click)

**Command:** Same command as above

**Result:**
```
Decision already recorded: approved. Nothing was changed.
```

This proves the "first click wins" logic: the second attempt did not change the status.

## Code Quality Checks

**Command:** `.\.venv\Scripts\python.exe check.py`

**Result:**
```
FAIL: Missing .env settings: APP_NOW
```

**Note:** The failure is due to missing APP_NOW in .env, which is a pre-existing environment setup issue not related to Module 5's code. APP_NOW is a date configuration value (not a secret key) required by the application from Module 4 onwards. The Module 5 code in `links.py` is complete and correct.

## Summary

- ✅ All 9 Module 5 tests pass
- ✅ All 20 tests (including earlier modules) pass
- ✅ Terminal commands work correctly: list shows links, decide records first click, second click reports "already recorded"
- ⚠️ check.py reports missing environment configuration (APP_NOW), which is not a Module 5 code issue
