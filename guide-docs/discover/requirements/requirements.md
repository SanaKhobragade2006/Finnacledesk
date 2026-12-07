# Requirements - Module 5: Signed Links and First Click Wins

## Goal

Fill in four functions in `links.py` that create and verify signed approval links for manager decisions, ensuring that links cannot be forged and that only the first click on a claim is recorded, even if two clicks arrive simultaneously.

## Functional Requirements

### FR1: HMAC-SHA256 Signature
`sign(payload, key)` computes the HMAC-SHA256 of a payload string with a secret key and returns it as 64 lowercase hexadecimal characters.

**Test:** `test_the_signature_is_hmac_sha256_in_hex` verifies the signature matches the expected HMAC-SHA256 hex output, that different inputs produce different signatures, and that all characters are lowercase hex digits.

### FR2: Token Creation
`make_token(claim_id, decision, expires_at, key)` builds a token in the form `claim_id.decision.expires_at.signature`, where the signature is the HMAC-SHA256 (from FR1) of the first three parts joined by dots.

**Test:** `test_a_good_link_works` checks the token has the correct structure (four dot-separated parts starting with the claim_id and decision) and can be verified as "ok".

### FR3: Token Validation - Structure and Signature
`check_token(token, key, now)` validates a token's structure and signature. It returns `("invalid", "", "")` if:
- The token doesn't have exactly four dot-separated parts
- The claim_id doesn't match the pattern `EXP-\d+`
- The decision isn't "approve" or "reject"
- The expiry isn't 1-12 digits
- The signature isn't exactly 64 hex characters
- The signature doesn't match the HMAC of the first three parts

**Test:** `test_a_badly_formed_token_is_refused` checks various malformed tokens. `test_a_changed_letter_is_refused` verifies that changing any character invalidates the token. `test_a_link_signed_with_another_key_is_refused` confirms wrong-key tokens are rejected.

### FR4: Token Validation - Expiry
`check_token(token, key, now)` returns `("expired", claim_id, decision)` when `now` is greater than or equal to the token's expiry timestamp.

**Test:** `test_an_expired_link_is_refused` verifies that tokens with expiry at `NOW - 1` and exactly `NOW` are both treated as expired.

### FR5: Token Validation - Success
`check_token(token, key, now)` returns `("ok", claim_id, decision)` when the token is well-formed, has a valid signature, and has not expired.

**Test:** `test_a_good_link_works` verifies a valid, non-expired token returns "ok" with the correct claim_id and decision.

### FR6: First Click Wins
`record_decision(conn, claim_id, new_status)` updates a claim's status and sets `decided_by` to 'manager' only if the claim's current status is 'manager_review'. It returns True if a row was updated (first click), False if no row was updated (second click or claim not waiting).

**Test:** `test_the_first_click_records_the_decision` verifies the first call returns True and updates the database. `test_a_second_click_changes_nothing` verifies a second call with a different decision returns False and leaves the first decision unchanged. `test_a_claim_that_is_not_waiting_is_never_changed` verifies claims not in 'manager_review' status are never updated.

## Guardrails

### G1: Timing-Safe Signature Comparison
Signatures must be compared with `hmac.compare_digest()`, never with `==`, to prevent timing attacks where an attacker measures how long comparison takes to guess the signature byte by byte.

**Enforcement:** The code uses `hmac.compare_digest()` in `check_token()` for all signature comparisons.

**Test:** Code review during the Code and test run stage confirms `hmac.compare_digest()` is used.

### G2: Atomic First-Click Detection
The "first click wins" logic must use a single guarded UPDATE statement with `WHERE status = 'manager_review'` in its condition. This ensures that two simultaneous clicks cannot both pass a check: the database row lock means only one UPDATE can succeed.

**Enforcement:** `record_decision()` uses one UPDATE statement: `UPDATE claims SET status = ?, decided_by = 'manager' WHERE claim_id = ? AND status = 'manager_review'`. The rowcount of this UPDATE determines the return value.

**Test:** `test_a_second_click_changes_nothing` verifies that after one decision is recorded, a second call with a different decision changes nothing, proving the guarded UPDATE works correctly.

### G3: No Key Exposure
The secret key must never be printed, logged, or committed to version control. `links.py` only receives the key as a parameter and uses it for HMAC computation.

**Enforcement:** No logging or print statements in `links.py`. The key is passed as bytes and used only with the `hmac` module. The Finish checklist includes a grep command to verify no keys are staged for commit.

**Test:** Manual verification at Finish that `git diff --cached --name-only | xargs grep -lsE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_"` finds nothing, and `git check-ignore data/approval.key` confirms the key file is ignored.

### G4: No Transaction Management
`record_decision()` must not call `commit()` or `rollback()`. The caller (`approvals.py`) manages the transaction, so it can combine the status update with other database operations atomically.

**Enforcement:** `record_decision()` only executes the UPDATE statement and returns the boolean result. No transaction commands are called.

**Test:** Code review confirms no commit() or rollback() in `record_decision()`. The function works correctly in the broader transaction managed by `approvals.decide()`.
