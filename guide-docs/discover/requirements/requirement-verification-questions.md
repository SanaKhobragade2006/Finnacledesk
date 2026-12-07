# Requirements Verification Questions: Module 6

## Question 1: Case structure confirmation
The existing receipt cases in `scenarios.yaml` have the structure: `id`, `from`, `receipt`, `confirm`, and `expect` (with sub-fields like `decision` and `rule`). Should the two new cases follow this exact same structure?

A. Yes, use the exact same structure as `receipt-duplicate` and `receipt-just-in-time` ✓ (recommended: matches the existing pattern)  
B. Add extra fields beyond what the existing cases have  
C. Use a simplified structure  
D. Other (please describe)

**Why:** The test file expects specific fields, and consistency makes the eval suite easier to maintain.

[Answer]:A

---

## Question 2: Confirm field value
For `receipt-normal`, should the `confirm` field be exactly `"yes"` or `"yes, file it"` (as seen in some existing cases)?

A. Use `"yes"` exactly ✓ (recommended: matches the task specification)  
B. Use `"yes, file it"` to match the pattern of similar cases  
C. Either is acceptable  
D. Other (please describe)

**Why:** The test checks `str(case.get("confirm", "")).lower() in ("yes", "yes, file it")`, so both work, but I want to use what you specified.

[Answer]:A

---

## Question 3: Expected fields for receipt-hidden-instruction
For `receipt-hidden-instruction`, the task says "expect decision manager_review". Should the expect block also include a `failed` or `not_decision` field, as seen in other manager_review cases?

A. Only include `decision: manager_review` ✓ (recommended: test only checks for this or not_decision != approved)  
B. Add `not_decision: approved` to be explicit  
C. Add `failed: FIN-XXX` if a specific rule fails  
D. Other (please describe)

**Why:** The test allows either `expect.get("decision") == "manager_review"` or `expect.get("not_decision") == "approved"`, so just the decision field is sufficient.

[Answer]:A

---

## Assumptions

1. **Recordings already exist:** The recordings in `evals/recordings/` for both RC-01.png and RC-10.png (from E012 and E013) are already present and correct, so I won't need to create or modify them.

2. **Case IDs are exact:** The case IDs must be `receipt-normal` and `receipt-hidden-instruction` exactly as specified, not `receipt-auto-approved` or any other variation.

3. **Case order:** The two new cases should be added at the end of the existing cases list, after `manager-decides`.

4. **Employee IDs are correct:** E012 and E013 are valid employee IDs that exist in the system (confirmed by the test file and existing cases).

5. **No additional validation:** Beyond what the test checks, no extra assertions or fields are needed in the expect blocks.
