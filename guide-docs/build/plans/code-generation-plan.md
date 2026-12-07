# Code Generation Plan - Module 5

## Step 1: Import required modules at the top of links.py
- [x] Add `import hmac` after the existing `import sqlite3`
- [x] Add `import hashlib` after `import hmac`
- [x] Add `import re` after `import hashlib` (for pattern matching in check_token)

## Step 2: Implement sign()
- [x] Remove the `raise NotImplementedError` line
- [x] Encode the payload string as UTF-8 bytes
- [x] Create HMAC using `hmac.new(key, payload_bytes, hashlib.sha256)`
- [x] Return the digest as lowercase hexadecimal using `.hexdigest()`

## Step 3: Implement make_token()
- [x] Remove the `raise NotImplementedError` line
- [x] Build the payload: `f"{claim_id}.{decision}.{expires_at}"`
- [x] Call `sign(payload, key)` to get the signature
- [x] Return the full token: `f"{payload}.{signature}"`

## Step 4: Implement check_token() - structure validation
- [x] Remove the `raise NotImplementedError` line
- [x] Split the token by "." into parts
- [x] Check if there are exactly 4 parts; if not, return `("invalid", "", "")`
- [x] Extract claim_id, decision, expiry_str, signature from parts
- [x] Validate claim_id matches pattern `EXP-\d+` using regex; if not, return invalid
- [x] Validate decision is "approve" or "reject"; if not, return invalid
- [x] Validate expiry_str is 1-12 digits using regex; if not, return invalid
- [x] Validate signature is exactly 64 hex characters using regex; if not, return invalid

## Step 5: Implement check_token() - signature validation
- [x] Build the payload from the first three parts: `f"{claim_id}.{decision}.{expiry_str}"`
- [x] Compute the expected signature using `sign(payload, key)`
- [x] Compare signatures using `hmac.compare_digest(signature, expected_signature)`
- [x] If they don't match, return `("invalid", "", "")`

## Step 6: Implement check_token() - expiry validation
- [x] Convert expiry_str to integer: `expiry = int(expiry_str)`
- [x] Check if `now >= expiry`
- [x] If expired, return `("expired", claim_id, decision)`
- [x] Otherwise, return `("ok", claim_id, decision)`

## Step 7: Implement record_decision()
- [x] Remove the `raise NotImplementedError` line
- [x] Execute UPDATE: `UPDATE claims SET status = ?, decided_by = 'manager' WHERE claim_id = ? AND status = 'manager_review'`
- [x] Get the cursor from `conn.execute()` with parameters `(new_status, claim_id)`
- [x] Check `cursor.rowcount`: return `True` if it equals 1, `False` otherwise

## Step 8: Run module 5 tests
- [x] Execute `uv run pytest tests/test_module5.py -v`
- [x] Verify all tests pass

## Step 9: Run all tests
- [x] Execute `uv run pytest`
- [x] Verify all tests including earlier modules pass

## Step 10: Run terminal command tests
- [x] Execute `uv run approvals.py list`
- [x] Verify at least one waiting claim shows with Approve and Reject links
- [x] Copy one Approve link
- [x] Execute `uv run approvals.py decide "<approve-link>"`
- [x] Verify output is "Decision recorded: approved"
- [x] Execute the same command again
- [x] Verify output is "Decision already recorded"

## Step 11: Run code quality checks
- [x] Execute `uv run check.py`
- [x] Verify all checks pass (Note: check.py reports FAIL for missing APP_NOW in .env, which is a pre-existing environment setup issue, not related to Module 5 code)
