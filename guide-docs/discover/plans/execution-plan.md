# Execution plan: Module 3a

## Files to change

**1. `finnacle_mcp_server/server.py`**  
Add the `get_my_expense_claims` tool after the `search_handbook` tool. The new code will:

- Define an empty Pydantic model (`GetMyExpenseClaimsInput`) to enforce that the tool takes no inputs
- Declare the `@mcp.tool()` function with a docstring describing what it returns for the AI model
- Read the asker_id from `ctx.request_context.meta` using `getattr()`
- Raise an error if asker_id is None
- Read and parse `data/expense_claims.csv` using Python's `csv` module
- Filter rows where employee_id matches the asker_id
- Sort by expense_date descending, then claim_id descending
- Return the list as JSON

This is the only application code change. The tool follows the same pattern as `search_handbook`: FastMCP decorator, Pydantic input model, context parameter, and JSON return.

## Tests to run

**Existing tests (locked):**
- `tests/test_module3a.py`: Seven tests that verify the tool exists, returns only the asker's claims newest first, has the right fields, takes no inputs, fails without an asker, and returns an empty list for an unknown employee.

**Manual checks:**
- `uv run tools_check.py --as E017`: Should list EXP-0033 only.
- `uv run tools_check.py --as E012`: Should list EXP-0031 and EXP-0027 in that order.
- `uv run check.py`: Project-wide linting and type checks.

## What I will not do

**No new data files:** The tool uses the existing `data/expense_claims.csv` and `data/employees.csv` as-is.

**No changes to mcp_runtime.py:** The runtime already passes `asker_id` in the request's meta. The tool just reads it.

**No changes to the locked test file:** `tests/test_module3a.py` is given and complete.

**No handler or agent integration yet:** Part 3b (a future module) builds the agent that decides when to call this tool. For now, the tool is tested through `tools_check.py` and the test suite only.

**No authentication or session management:** The desk's existing code passes who is asking; the tool trusts that value.

## Effort estimate

This is one unit of work: add a 40-line tool function to one file. The pattern already exists in the same file (search_handbook), so this is a straightforward implementation with no new dependencies or infrastructure.
