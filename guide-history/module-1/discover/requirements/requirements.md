# Requirements - Module 1: The Gemini Call

## Goal
Implement `call_gemini(message_text, system_instruction)` in `gemini_client.py` to send user questions to Google's Gemini API and return the answer with accurate token usage counts. This function is the core AI integration for FinnacleDesk, enabling the help desk to answer employee questions reliably while tracking costs through LangSmith.

## Functional Requirements

### FR1: Make the Gemini API call
`call_gemini()` must create a Gemini client using `genai.Client(api_key=os.getenv("GEMINI_API_KEY"))` and call `client.models.generate_content()` with:
- `model=MODEL_NAME` (the given constant "gemini-3.5-flash-lite")
- `contents=message_text` (the user's question)
- `config=types.GenerateContentConfig(system_instruction=system_instruction)` (the desk's persona)

**Test:** `test_it_sends_the_question_and_the_instruction()` verifies the model, contents, and config are passed correctly.

### FR2: Return the answer text
The function must return a dict with a `"reply"` key containing the text from Gemini's response. If the response has no text (empty or None), return an empty string `""`.

**Test:** `test_it_returns_the_answer()` checks that the reply matches Gemini's response text.

### FR3: Return real token counts
The dict must include a `"usage_metadata"` key with token counts read from the response's `usage_metadata` fields:
- `"input_tokens"`: from `prompt_token_count`
- `"output_tokens"`: from `candidates_token_count`
- `"total_tokens"`: from `total_token_count`

Never estimate or invent these numbers; LangSmith calculates cost from them.

**Test:** `test_it_returns_the_real_token_counts()` verifies the counts come from the response's usage_metadata.

### FR4: Return call duration
The dict must include a `"duration"` key with the total seconds the call took, including any retry attempts and waits (measured as wall-clock time from start to finish).

**Test:** `test_it_reports_how_long_the_call_took()` checks that duration is a number >= 0.

### FR5: Retry on failure
If a call fails (any exception), retry it automatically using tenacity's `@retry` decorator with:
- `stop_after_attempt(3)` - maximum 3 attempts total
- `wait_exponential(multiplier=1, min=1, max=4)` - wait 1s, 2s, then 4s between attempts

After 3 failed attempts, raise `GeminiAPIError` with a short error message.

**Tests:**
- `test_a_failure_is_retried()` verifies that one failure triggers a second attempt
- `test_it_gives_up_after_three_attempts()` verifies exactly 3 attempts are made before raising GeminiAPIError

### FR6: Preserve the traceable decorator
The existing `@traceable` line above `call_gemini()` must remain unchanged so LangSmith records each call with its model, tokens, and cost.

**Test:** Manual verification in `uv run check.py` that LangSmith tracing works.

## Guardrails

### G1: Never expose the API key
The Gemini API key is read from `.env` through `os.getenv()` only. The key must never be:
- Printed to console or logs
- Written into any file
- Included in error messages
- Committed to git

**Enforcement:** The key check at Finish stage scans staged files for Gemini and LangSmith key patterns and must find nothing.

### G2: Only modify the function body
Only the body of `call_gemini()` changes. The imports, MODEL_NAME constant, GeminiAPIError class, @traceable decorator, and all other files remain untouched (except optional new test files).

**Enforcement:** Execution plan lists only `gemini_client.py` as changing; checklist verifies given files are unchanged.

### G3: Handle all exceptions gracefully
Any exception from the Gemini call must either trigger a retry (if attempts remain) or raise GeminiAPIError (after 3 attempts). No unhandled exceptions should reach the caller.

**Enforcement:** The retry decorator catches all exceptions; after retries exhausted, tenacity raises the last exception, which we catch and convert to GeminiAPIError.

## How Requirements Will Be Tested

1. **Unit tests:** `uv run pytest tests/test_module1.py` runs 6 tests with a fake Gemini client (no API key needed). All tests must pass.

2. **CLI test:** `uv run ask.py "What is FinnacleDesk?" --as E012` makes a real Gemini call and prints JSON with the reply and token counts (all counts > 0).

3. **System check:** `uv run check.py` runs 7 checks including the Gemini API test, handler function test, and endpoint tests. All must pass.

4. **Key safety:** At Finish, `git diff --cached --name-only | xargs grep -lsE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_"` must find no keys in staged files.
