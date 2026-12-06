# Module 4 — Requirements

## Goal

Fill in `decide_claim()` in `claim_rules.py` so the desk can decide a confirmed expense claim using three finance-policy rules, entirely in code, with no AI involvement. The function is pure: it reads only its arguments and returns a result dict. This design means the decision cannot be influenced by anything printed on a receipt.

---

## Functional requirements

**FR-1 (FIN-001 meal limit)**
The function checks whether the claim amount is at or under the meal limit for the employee's grade. The limit for each grade comes from the `rules["meal_limit"]` dict (e.g. grade "3" → ₹2500). Exactly at the limit passes; one rupee over fails. If the grade is not a key in that dict (including an empty string), the check fails.
*Test:* amounts at, below, and above the limit for each grade; unknown grade.

**FR-2 (FIN-003 deadline)**
The function checks that the expense date is at most `rules["max_age_days"]` days before `today`. Thirty days old passes; thirty-one days old fails. Both dates are compared as `datetime.date` objects, never as strings.
*Test:* expense exactly 30 days old (passes) and 31 days old (fails).

**FR-3 (FIN-008 duplicate detection)**
The function checks that no earlier claim (in `earlier_claims`) shares the same vendor and expense date as this claim. Vendor matching ignores capitalisation and runs of extra spaces ("Cafe  Aroma" equals "CAFE AROMA"). A set of `(normalised_vendor, date)` pairs is built once from `earlier_claims`; each lookup is then O(1).
*Test:* exact duplicate refused; same vendor on a different date passes; different vendor on the same date passes.

**FR-4 (All three checks always run)**
All three checks are always evaluated and always appear in `result["checks"]`, in order: FIN-001, FIN-003, FIN-008. A check that is not reached (because the claim will be refused anyway) is still recorded with `passed: False`.
*Test:* `test_a_duplicate_wins_over_the_deadline` — a claim past the deadline that is also a duplicate is refused with `decided_by == "FIN-008"`.

**FR-5 (Decision and priority)**
After all three checks run, the decision is:
- `"refused"` / `"FIN-008"` if the duplicate check failed.
- `"refused"` / `"FIN-003"` if the deadline check failed (and no duplicate).
- `"manager_review"` / `""` if the meal-limit check failed (and no refusal).
- `"approved"` / `"AUTO-001"` only if all three checks passed.

**FR-6 (checks list shape)**
Each entry in `checks` has four keys: `rule_id` (e.g. `"FIN-001"`), `name` (a short label), `checked` (a human-readable phrase showing the actual values compared — non-empty), and `passed` (a bool).

---

## Guardrails — what must never happen

| # | What must never happen | How the code enforces it |
|---|---|---|
| G-1 | An AI call, file read, database query, or clock read inside `decide_claim` | The function takes only its four arguments; it imports only `datetime`. No other imports or calls. |
| G-2 | A claim approved when any rule is unclear (unknown grade, missing limit) | An unknown grade makes FIN-001 `passed: False`, which routes to `manager_review`, never `approved`. |
| G-3 | Receipt text influencing the decision | `decide_claim` never receives or reads the receipt text; it only sees vendor, date, amount, and grade. |

---

## How each requirement is tested

| Requirement | Locked test(s) in `tests/test_module4.py` |
|---|---|
| FR-1 | `test_exactly_at_the_meal_limit_passes`, `test_one_rupee_over_the_meal_limit_goes_to_the_manager_not_approval`, `test_the_limit_depends_on_the_grade`, `test_no_known_limit_for_the_grade_goes_to_the_manager` |
| FR-2 | `test_thirty_days_old_passes`, `test_thirty_one_days_old_is_refused_by_fin_003` |
| FR-3 | `test_a_duplicate_is_refused_by_fin_008`, `test_same_vendor_on_another_day_is_not_a_duplicate` |
| FR-4 | `test_a_claim_that_passes_all_three_rules_is_approved` (checks list order), `test_a_duplicate_wins_over_the_deadline` |
| FR-5 | All decision/decided_by assertions across the test file |
| FR-6 | `test_each_check_says_what_was_compared` |
