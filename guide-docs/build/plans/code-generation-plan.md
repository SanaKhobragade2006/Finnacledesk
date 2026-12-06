# Code generation plan: Module 3a

This plan lists the steps to add the `get_my_expense_claims` tool to `finnacle_mcp_server/server.py`. Each step gets a checkbox, ticked when done.

## Steps

- [x] **Step 1:** Add the import for Python's `csv` module at the top of server.py (after the existing imports).

- [x] **Step 2:** Define the empty Pydantic input model `GetMyExpenseClaimsInput` (with no fields) before the tool function. This model enforces that the tool takes no inputs, so the AI model has no way to pass an employee ID.

- [x] **Step 3:** Write the `@mcp.tool()` decorator and function signature for `get_my_expense_claims`. The function takes only `ctx: Context` as a parameter (no other inputs).

- [x] **Step 4:** Write the tool's docstring for the AI model. It describes what the tool returns (a JSON list of expense claims), each field and its format (dates as YYYY-MM-DD, amounts in rupees as numbers), and that it takes no input.

- [x] **Step 5:** Read the asker_id from the request's meta with `asker_id = getattr(ctx.request_context.meta, "asker_id", None)`. Log it to stderr with `logger.info()`.

- [x] **Step 6:** Check if asker_id is None. If so, raise a RuntimeError with a message that says the asker is missing.

- [x] **Step 7:** Read and parse `data/expense_claims.csv` using Python's csv.DictReader. If the file is missing or cannot be read, let the exception propagate (it will raise a clear error automatically).

- [x] **Step 8:** Filter the rows to keep only those where the employee_id field matches asker_id. Store the matching claims in a list.

- [x] **Step 9:** Sort the claims list by expense_date descending, then by claim_id descending as a tiebreaker. Use Python's `sorted()` with a key function.

- [x] **Step 10:** Convert the amount field in each claim from a string to an integer (the CSV stores it as text, but the tool should return numbers).

- [x] **Step 11:** Return the sorted claims list as JSON using `json.dumps()` with `ensure_ascii=False`, following the same pattern as `search_handbook`.

## Verification after code generation

After completing all steps, I will:

1. Run `uv run pytest tests/test_module3a.py` and quote the full output.
2. Run `uv run tools_check.py --as E017` and verify it lists EXP-0033 only.
3. Run `uv run tools_check.py --as E012` and verify it lists EXP-0031 and EXP-0027 in that order.
4. Run `uv run check.py` and quote the result.
