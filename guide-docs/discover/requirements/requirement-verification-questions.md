# Requirement Verification Questions - Module 5

## Question 1: Signature encoding
When converting the HMAC-SHA256 digest to hexadecimal, should the letters be lowercase or uppercase?

**Options:**
- A. Lowercase (Recommended)
- B. Uppercase
- C. Either is acceptable
- D. Other (please describe)

**Recommendation:** A. Lowercase - The test file shows the expected signature with lowercase hex characters, and the docstring specifies "64 lower-case hexadecimal characters".

[Answer]:A 

---

## Question 2: Token validation - claim ID format
The docstring says claim IDs "look like EXP-0035". Should `check_token()` validate that the claim_id part matches this exact pattern (uppercase EXP, hyphen, digits)?

**Options:**
- A. Yes, validate the exact pattern EXP-\d+ (Recommended)
- B. No, accept any non-empty string as a claim ID
- C. Only check that it's not empty
- D. Other (please describe)

**Recommendation:** A. The docstring explicitly states the form, and the tests use this pattern. Validating it makes the function more robust against malformed tokens.

[Answer]:A

---

## Question 3: Token validation - decision values
Should `check_token()` validate that the decision part is exactly "approve" or "reject" (the two values used in the system)?

**Options:**
- A. Yes, only "approve" or "reject" are valid (Recommended)
- B. Accept any non-empty string
- C. Other (please describe)

**Recommendation:** A. The docstring says "the decision is approve or reject", so other values should be treated as invalid.

[Answer]:A

---

## Question 4: Expiry time boundary
When a token's expiry equals `now` exactly, should it be treated as expired?

**Options:**
- A. Yes, expired when now >= expiry (Recommended)
- B. No, expired only when now > expiry
- C. Other (please describe)

**Recommendation:** A. The test `test_an_expired_link_is_refused` checks both `NOW - 1` and `NOW` and expects both to be expired. The docstring says "now is at or after the expiry", which includes equality.

[Answer]:A 

---

## Question 5: record_decision return value
When `record_decision()` finds that the claim's status is not 'manager_review', what should it return?

**Options:**
- A. False - no row was changed (Recommended)
- B. Raise an exception
- C. True anyway
- D. Other (please describe)

**Recommendation:** A. The test `test_a_claim_that_is_not_waiting_is_never_changed` expects False when the status is 'refused'. The docstring says the row count determines the return value: 0 means False.

[Answer]:A 

---

## Question 6: SQL UPDATE statement
Should `record_decision()` also check that `decided_by` is empty or just rely on the status check?

**Options:**
- A. Only check status = 'manager_review' in the WHERE clause (Recommended)
- B. Also check decided_by = '' or decided_by IS NULL
- C. Other (please describe)

**Recommendation:** A. The status alone is sufficient: if status is 'manager_review', the claim is waiting. Adding more conditions makes the query more complex without added safety, since the status already captures the claim's state.

[Answer]:A 

---

## Assumptions

1. **UTF-8 encoding:** The payload string will be encoded as UTF-8 before computing the HMAC, as specified in the `sign()` docstring.

2. **No logging in links.py:** Since the functions are called from `approvals.py` which does the logging, and the rules say "Never print, log or commit the key", the functions in `links.py` won't include any logging.

3. **Empty string returns for invalid tokens:** When `check_token()` returns "invalid", both claim_id and decision will be empty strings "", as specified in the docstring.

4. **Signature comparison timing:** `hmac.compare_digest()` will be used for all signature comparisons to prevent timing attacks, as required by the rules and checklist.

5. **No transaction management in record_decision():** The function won't call commit() or rollback() since the docstring explicitly states "Don't commit: approvals.py runs this inside its own transaction."

6. **Token part separator:** The token uses dots (".") to separate its four parts: claim_id, decision, expiry, and signature, as shown in the docstring example.
