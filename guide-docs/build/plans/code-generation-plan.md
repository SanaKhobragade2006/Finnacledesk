# Module 4 — Code Generation Plan

One function body in `claim_rules.py`. Each step is ticked when the code for it is written.

---

## Steps

- [x] **Step 1 — Write the vendor normalisation helper (inline)**
  Inside `decide_claim`, normalise the incoming vendor with `.strip().lower()` and collapse internal spaces with a split-rejoin: `" ".join(vendor.split())`. No regex needed; `str.split()` with no argument splits on any run of whitespace.

- [x] **Step 2 — Parse the incoming expense date**
  Convert `claim["expense_date"]` from the `"YYYY-MM-DD"` string to a `datetime.date` with `date.fromisoformat()`. Store it as `expense_date`.

- [x] **Step 3 — Build the duplicate lookup set**
  Loop through `earlier_claims` once. For each entry, normalise its vendor the same way and convert its `expense_date` string to a `datetime.date`. Add the `(normalised_vendor, date)` tuple to a `set` called `seen_pairs`. This is O(n) to build and O(1) per lookup.

- [x] **Step 4 — Run FIN-001 (meal limit)**
  Look up `rules["meal_limit"].get(claim["grade"])`. If the result is `None` (grade unknown), `passed = False` and record `"no limit on the rule card for grade '...'"` in `checked`. Otherwise `passed = (claim["amount"] <= limit)` and record `"₹{amount} against limit ₹{limit} for grade {grade}"`.

- [x] **Step 5 — Run FIN-003 (deadline)**
  Compute `age = (today - expense_date).days`. `passed = (age <= rules["max_age_days"])`. Record `"expense date {expense_date}, {age} day(s) ago (limit {max_age_days})"` in `checked`.

- [x] **Step 6 — Run FIN-008 (duplicate)**
  `normalised_incoming = (" ".join(claim["vendor"].split())).strip().lower()`. Check `(normalised_incoming, expense_date) in seen_pairs`. Record `"vendor '{vendor}' on {expense_date} {'found' if duplicate else 'not found'} in {len(earlier_claims)} earlier claim(s)"` in `checked`.

- [x] **Step 7 — Assemble the checks list**
  Build the list of three dicts in order: FIN-001, FIN-003, FIN-008. Each dict has `rule_id`, `name`, `checked`, `passed`.

- [x] **Step 8 — Apply priority and return**
  Determine decision and decided_by:
  - FIN-008 failed → `"refused"`, `"FIN-008"`
  - FIN-003 failed → `"refused"`, `"FIN-003"`
  - FIN-001 failed → `"manager_review"`, `""`
  - All passed → `"approved"`, `"AUTO-001"`

  Return `{"decision": decision, "decided_by": decided_by, "checks": checks}`.
