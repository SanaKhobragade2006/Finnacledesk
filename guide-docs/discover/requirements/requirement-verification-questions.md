# Module 4 — Requirement Verification Questions

Answer by filling in the `[Answer]:` line under each question.
My recommended option is marked ★.

---

## Q1 — What should the `checks` list contain for a refused claim?

The docstring says the three checks are always returned (FIN-001, FIN-003, FIN-008 in that order). When a claim is refused by FIN-003 (past deadline), should the check list still include the FIN-008 check that was never reached?

- **A** ★ Always return all three checks, in order. Mark the ones that were not reached as `passed: False` (they didn't pass, because the claim stopped earlier). This matches what the locked tests assert: `[c["rule_id"] for c in result["checks"]] == ["FIN-001", "FIN-003", "FIN-008"]`.
- **B** Return only the checks that were actually evaluated (stop after the first failure).
- **C** Return only the checks that passed.
- **D** Other (please describe).

[Answer]:A

---

## Q2 — For a claim refused by FIN-003 (past the deadline), what `passed` value should the FIN-008 check carry?

Since we stop at FIN-003 and never look for a duplicate:

- **A** ★ `passed: False` — it did not pass (we never confirmed it was clear).
- **B** `passed: True` — no duplicate was found (we just didn't check).
- **C** Omit `passed` entirely for the unreached check.
- **D** Other (please describe).

[Answer]:A

---

## Q3 — When the grade is unknown (empty string `""`), which rule triggers `manager_review`?

The docstring says "no limit known for the grade" goes to `manager_review`. Should the FIN-001 check be marked `passed: False` with `decided_by` left `""`?

- **A** ★ Yes — FIN-001 check is `passed: False`, decision is `manager_review`, `decided_by` is `""`. This is consistent with "anything not clearly fine goes to a person".
- **B** Treat an unknown grade as passing FIN-001 (let the other two rules decide), and add a note in `checked`.
- **C** Raise an exception so the caller knows the data is bad.
- **D** Other (please describe).

[Answer]:A

---

## Q4 — What string should go in `checked` for each of the three checks?

The test `test_each_check_says_what_was_compared` only asserts that `checked` is non-empty and that `passed` is a bool. The docstring says "what was compared". Which format fits best?

- **A** ★ A short human-readable phrase showing the actual values: e.g. `"₹1200 against limit ₹2500 for grade 3"`, `"expense date 2026-12-07, 2 days ago"`, `"vendor Cafe Aroma on 2026-12-07 not in earlier claims"`. This tells a reviewer exactly what the rule looked at.
- **B** Just the two values being compared, pipe-separated: `"1200|2500"`.
- **C** The rule parameters from the rule card only: `"limit=2500"`.
- **D** Other (please describe).

[Answer]:A

---

## Assumptions I am making (please correct any that are wrong)

1. **Rule order is fixed.** FIN-001 is always checked first, then FIN-003, then FIN-008 — in that exact order, matching the locked test.
2. **`decided_by` for `manager_review` is always `""`**, never the rule that sent it there (the docstring says so explicitly).
3. **A duplicate beats a late claim.** `test_a_duplicate_wins_over_the_deadline` requires `decided_by == "FIN-008"` even when the date is also past 30 days. This means FIN-008 must be checked even when FIN-003 fails.
   - Wait — this contradicts a simple "stop at first failure" approach. Looking at the test again: `claim(expense_date="2026-11-01")` with an earlier claim on the same date. `today` is `2026-12-09`, so `2026-11-01` is 38 days ago (past deadline). The test expects `decided_by == "FIN-008"`. This means **all three checks must run regardless of earlier failures**, and refusal priority is FIN-008 > FIN-003 (a duplicate takes precedence over a deadline failure). I am treating this as a confirmed design constraint — the test is locked and I will follow it.
4. **Vendor normalisation** uses the same logic as `claims_store.normalise_vendor`: lowercase, strip leading/trailing spaces, collapse internal runs of spaces to one.
5. **`expense_date` in `earlier_claims`** is always a string in `YYYY-MM-DD` format (that is what the database stores). I will convert it to `datetime.date` before comparing.
6. **`expense_date` in the incoming `claim`** is also a `YYYY-MM-DD` string (from the waiting claim stored in the database). I will convert it to `datetime.date` for the age calculation.
