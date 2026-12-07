# Execution Plan - Module 5

## Files to Change

### `links.py` (modify)
Fill in four functions:
1. `sign(payload, key)` - Compute HMAC-SHA256 and return as 64 lowercase hex characters
2. `make_token(claim_id, decision, expires_at, key)` - Build the four-part token with signature
3. `check_token(token, key, now)` - Validate token structure, signature, and expiry
4. `record_decision(conn, claim_id, new_status)` - Use guarded UPDATE for first-click enforcement

## Implementation Order

1. **`sign()`** - Foundation function that the others depend on
2. **`make_token()`** - Uses `sign()` to build tokens
3. **`check_token()`** - Most complex function; validates structure, signature, and expiry
4. **`record_decision()`** - Database function; independent of the token functions

## Tests to Run

After implementation:
1. `uv run pytest tests/test_module5.py` - All module 5 tests
2. `uv run pytest` - Verify no earlier tests broke
3. `uv run approvals.py list` - Verify the terminal command shows waiting claims with links
4. `uv run approvals.py decide "<approve link>"` - Verify decision is recorded and second call reports "already recorded"
5. `uv run check.py` - Verify code quality checks pass

## What Will Not Be Done

- No changes to `approvals.py`, `approval_pages.py`, or `tests/test_module5.py` (these are given and locked)
- No new web routes or pages (the manager interface already exists)
- No changes to the database schema (the claims table already has status and decided_by columns)
- No changes to key generation or storage (this is handled by `approvals.py`)
- No logging in `links.py` (logging is done by the caller)
