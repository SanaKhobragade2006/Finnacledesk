# Requirements: Module 3a - get_my_expense_claims tool

## Goal

Add an MCP tool to FinnacleDesk that returns an employee's own expense claims. The tool enforces data privacy by learning who is asking from the system (the request's `_meta`), never from the AI model's arguments. This ensures an employee can only see their own claims, regardless of how they phrase their question.

## Functional requirements

**FR1: Return the asker's claims only**  
The tool reads `data/expense_claims.csv` and returns only the rows where `employee_id` matches the asker. Each claim includes all nine CSV fields: claim_id, employee_id, expense_date, vendor, category, amount, status, decided_by, submitted_on.

**FR2: Sort newest first**  
Claims are sorted by `expense_date` descending, with `claim_id` descending as a tiebreaker when two claims share the same date.

**FR3: Take no inputs**  
The tool's input schema has no fields. The AI model cannot pass an employee ID or any other parameter. This removes the model's ability to request another employee's data.

**FR4: Identify the asker from the request meta**  
The tool calls `getattr(ctx.request_context.meta, "asker_id", None)` to read who is asking. The meta is an object, not a dictionary. If no asker_id is found, the tool raises an error that says the asker is missing.

**FR5: Return an empty list when the asker has no claims**  
If the asker's employee_id is not in expense_claims.csv, the tool returns `[]` (not an error or a message object).

**FR6: Fail clearly on data errors**  
If `data/expense_claims.csv` is missing or cannot be parsed, the tool raises an error that says the data file is unavailable.

## Guardrails

**G1: No cross-employee data leaks**  
The tool's code filters by the asker_id from `ctx.request_context.meta` only. It never uses an employee ID from the tool's arguments, because the tool has no arguments. A code review must confirm that the filter reads `asker_id` from the meta and nothing else.

**G2: No output to stdout**  
The MCP server communicates over standard output, so any print statement breaks the connection. The tool logs to standard error (`logger.info()` or `logger.error()`) only. A test calling the tool through MCP confirms the connection stays open.

**G3: Dates and amounts are unformatted**  
Dates come from the CSV as YYYY-MM-DD strings, and amounts come as numbers (rupees). The tool returns them as-is, without adding currency symbols or reformatting dates. This keeps the tool simple and lets the model format values in its answer.

## How each requirement will be tested

**FR1, FR2, G1:** `test_an_employee_sees_only_their_own_claims` and `test_claims_come_newest_first` call the tool as E017 and E012, verifying that each sees only their own claims in the right order.

**FR3:** `test_the_tool_takes_no_inputs` reads the tool's input schema and confirms `properties` is empty.

**FR4:** `test_a_call_with_no_asker_is_refused` calls the tool without passing `asker_id` in the meta and checks that the result is an error mentioning "asker".

**FR5:** `test_an_unknown_employee_gets_no_claims` calls the tool as E999 (not in the CSV) and checks that it returns an empty list.

**FR6:** A code review confirms that CSV errors raise an exception. (The locked tests assume the CSV exists, so this is checked by inspection only.)

**G2:** All the locked tests call the tool through MCP. If the tool prints to stdout, the connection fails and the tests fail.

**G3:** `test_each_claim_has_the_described_fields` checks that `expense_date` is a string in YYYY-MM-DD format (for example "2026-12-07").

**All requirements:** `uv run tools_check.py --as E017` and `uv run tools_check.py --as E012` exercise the tool end-to-end as the desk will use it.

## Success criteria

The module passes when:

1. `uv run pytest tests/test_module3a.py` passes every test.
2. `uv run tools_check.py --as E017` lists EXP-0033 only.
3. `uv run tools_check.py --as E012` lists EXP-0031 and EXP-0027 only.
4. `uv run check.py` passes every line (the project's style and type checks).
