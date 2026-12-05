# Execution Plan - Module 1: The Gemini Call

## Files to Change

### 1. `gemini_client.py` (MODIFY)
**What:** Fill the body of the `call_gemini()` function (currently raises NotImplementedError)

**Changes:**
- Add timing measurement (record start time, calculate duration at end)
- Add `@retry` decorator with `stop_after_attempt(3)` and `wait_exponential(multiplier=1, min=1, max=4)`
- Create Gemini client: `genai.Client(api_key=os.getenv("GEMINI_API_KEY"))`
- Call `client.models.generate_content()` with model, contents, and config
- Extract token counts from `response.usage_metadata` (prompt_token_count, candidates_token_count, total_token_count)
- Extract reply text from `response.text` (use empty string if None)
- Catch any exceptions after 3 retries and raise `GeminiAPIError` with a short message
- Return dict with "reply", "usage_metadata", and "duration"

**Lines affected:** Approximately lines 32-37 (the function body only)

## Files That Will NOT Change

The following files are given and remain untouched:
- `handler.py` - already calls `call_gemini()` correctly
- `main.py` - the FastAPI server
- `ask.py` - the CLI tool
- `check.py` - the validation script
- `ui/` directory - the chat page frontend
- `tests/test_module1.py` - locked test file
- `pyproject.toml` - dependencies are already correct
- `.env` - keys stay in environment, not in code

The imports, MODEL_NAME, GeminiAPIError, and @traceable decorator in `gemini_client.py` also remain unchanged.

## Tests to Write

No new tests are required. All tests already exist in `tests/test_module1.py`:
- `test_it_returns_the_answer()` - verifies reply text
- `test_it_returns_the_real_token_counts()` - verifies token counts from usage_metadata
- `test_it_sends_the_question_and_the_instruction()` - verifies API call parameters
- `test_it_reports_how_long_the_call_took()` - verifies duration field
- `test_a_failure_is_retried()` - verifies retry on failure
- `test_it_gives_up_after_three_attempts()` - verifies 3 attempts max
- `test_live_gemini_answers()` - live test (skipped unless RUN_LIVE=1)

## Work Units

This is **one unit of work**:
1. Implement the `call_gemini()` function body in `gemini_client.py`

## What We Will NOT Do

- Not adding logging for retries (answered C in questions: stay silent)
- Not validating the API key before use (assumption: .env provides valid key)
- Not adding error handling for missing usage_metadata (assumption: Gemini always provides it)
- Not implementing conversation history (that's Module 3)
- Not adding image support (Module 2)
- Not changing the @traceable decorator or its parameters
- Not creating additional helper functions (decorator goes directly on call_gemini)
- Not adding type hints beyond what's already in the docstring
