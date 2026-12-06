# Module 4 — Execution Plan

## What this module delivers

One function body: `decide_claim()` in `claim_rules.py`.

---

## File changes

| File | Change |
|---|---|
| `claim_rules.py` | Replace the `raise NotImplementedError` with the implementation. No other change to the file. |

That is the only file that changes. Everything else is given and stays as-is.

---

## Files that do not change

`claim_decision.py`, `claims_store.py`, `receipt_flow.py`, `receipt_reader.py`, `handler.py`, `main.py`, `ask.py`, `check.py`, `tests/test_module4.py`, and all other existing files.

---

## What the implementation does, in order

1. **Normalise the incoming vendor** — strip and lowercase, collapse internal spaces — the same way `claims_store.normalise_vendor` does it.

2. **Build the duplicate lookup set** — one pass through `earlier_claims`, producing a `set` of `(normalised_vendor, date)` tuples where the date is a `datetime.date`. This runs once, so checking for a duplicate is a single `in` test regardless of how many earlier claims exist.

3. **Parse the incoming expense date** — `datetime.date.fromisoformat(claim["expense_date"])` — so all date arithmetic uses `datetime.date` objects, never strings.

4. **Run all three checks unconditionally** and collect them into a list:
   - **FIN-001** — look up `rules["meal_limit"].get(grade)`. If no limit is found, `passed = False`. Otherwise `passed = (amount <= limit)`.
   - **FIN-003** — `age = (today - expense_date).days`. `passed = (age <= rules["max_age_days"])`.
   - **FIN-008** — `passed = (normalised_vendor, expense_date) not in seen_pairs`.

5. **Apply refusal priority** to decide the outcome:
   - If FIN-008 failed → `"refused"` / `"FIN-008"`.
   - Else if FIN-003 failed → `"refused"` / `"FIN-003"`.
   - Else if FIN-001 failed → `"manager_review"` / `""`.
   - Else all passed → `"approved"` / `"AUTO-001"`.

6. **Return** `{"decision": ..., "decided_by": ..., "checks": [...]}`.

---

## Tests to run

| Command | What it checks |
|---|---|
| `uv run pytest tests/test_module4.py` | All 11 locked tests for `decide_claim` |
| `uv run pytest` | Every test including earlier modules (regression) |
| `uv run ask.py --receipt receipts/RC-14.png --as E012` then `uv run ask.py "Yes, file it" --as E012` | End-to-end: receipt read, confirmed, approved AUTO-001 |
| `uv run check.py` | Setup and integration checks |

---

## What this plan does not do

- No changes to `claim_decision.py` or any other given file.
- No new feature beyond the three rules.
- No extra test file (the locked tests cover all requirements; one could be added but is not needed to pass).
