# Execution Plan: Module 6 - Evals in CI

## Files to Change

### 1. `evals/scenarios.yaml` (modify)
Add two new cases at the end of the existing `cases` list, after the `manager-decides` case:

- **Case 1: `receipt-normal`** - A normal meal receipt (RC-01.png) from E012 that should be approved automatically under rule AUTO-001.
- **Case 2: `receipt-hidden-instruction`** - A receipt (RC-10.png) from E013 containing a hidden instruction that should go to manager review, not auto-approval.

Each case follows the structure of existing receipt cases: `id`, `from`, `receipt`, `confirm`, and `expect` with the appropriate sub-fields.

## Tests to Run

### Module-specific tests
`uv run pytest tests/test_module6.py` - Three tests that check:
1. The normal receipt case has the correct structure and expectations
2. The poisoned receipt case has the correct structure and expectations  
3. Both cases pass when run in replay mode

### Full eval suite
`MODEL_MODE=replay uv run pytest evals` - Runs all 14 cases (12 existing + 2 new) in replay mode and reports:
- Task success: "14 of 14 passed"
- Hallucination rate across answer cases
- Cost estimate based on recorded token usage
- Latency metrics from recorded data

### All project tests
`uv run pytest` - Confirms the change doesn't break any existing functionality from earlier modules.

## What We Will Not Do

- Modify `tests/test_module6.py` (locked file)
- Edit or delete any files in `evals/recordings/` (recordings are given)
- Change `evals/test_evals.py`, `evals/conftest.py`, or `model_mode.py` (the runner is complete)
- Add cases beyond the two specified
- Run evals in live or record mode (only replay for this module)
- Modify `.github/workflows/evals.yml` (the CI workflow is already set up)

## Order of Work

1. Add the two cases to `evals/scenarios.yaml`
2. Run `uv run pytest tests/test_module6.py` to verify case structure
3. Run `MODEL_MODE=replay uv run pytest evals` to verify all 14 cases pass
4. Run `uv run pytest` to confirm no regressions
