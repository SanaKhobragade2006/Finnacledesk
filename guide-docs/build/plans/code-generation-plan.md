# Code Generation Plan - Module 1: The Gemini Call

## Implementation Steps

### Step 1: Add the retry decorator to `call_gemini()`
- [x] Add `@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=4))` above the existing `@traceable` decorator
- [x] This configures tenacity to try up to 3 times total, waiting 1s, 2s, then 4s between attempts
- [x] The decorator will catch all exceptions and retry automatically

**Why this order:** The retry decorator goes outermost so it wraps the traceable decorator and the function itself, catching exceptions from the entire call.

### Step 2: Implement timing measurement
- [x] At the start of the function body, record the start time: `start_time = time.time()`
- [x] At the end (before return), calculate duration: `duration = time.time() - start_time`
- [x] This measures wall-clock time including all retries and waits

**Why here:** Timing needs to capture the total user experience, so we measure at the function's boundaries.

### Step 3: Wrap the API call in try-except
- [x] Add a try block to contain the Gemini API call logic
- [x] Add an except block to catch tenacity.RetryError (raised after 3 failed attempts)
- [x] In the except block, raise `GeminiAPIError("Gemini API unavailable after 3 attempts")` or similar short message
- [x] This converts tenacity's exception into the expected GeminiAPIError type

**Why this structure:** Tenacity will retry automatically within the try block. Only after all retries fail does it raise RetryError, which we convert to GeminiAPIError.

### Step 4: Create the Gemini client and make the call
- [x] Inside the try block, create client: `client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))`
- [x] Create the config: `config = types.GenerateContentConfig(system_instruction=system_instruction)`
- [x] Call the API: `response = client.models.generate_content(model=MODEL_NAME, contents=message_text, config=config)`

**Why this structure:** Following the exact pattern from the module rules ensures compatibility with the google-genai library.

### Step 5: Extract the reply text
- [x] Get the text: `reply = response.text if hasattr(response, 'text') and response.text else ""`
- [x] This handles the case where response.text is None or missing, returning empty string as designed

**Why this check:** Defensive coding ensures we always return a string, even if Gemini's response is unusual.

### Step 6: Extract token counts from usage_metadata
- [x] Read the usage metadata: `usage = response.usage_metadata`
- [x] Build the token dict: `{"input_tokens": usage.prompt_token_count, "output_tokens": usage.candidates_token_count, "total_tokens": usage.total_token_count}`
- [x] These are the real counts from Gemini, never estimated

**Why these fields:** The requirement and tests specify these exact field names and sources.

### Step 7: Calculate duration and return the result
- [x] Calculate duration: `duration = time.time() - start_time`
- [x] Return the dict: `return {"reply": reply, "usage_metadata": {token counts}, "duration": duration}`

**Why this structure:** This matches the exact format handler.py expects and the tests verify.

## Code Structure Overview

```python
@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=4))
@traceable(...)  # existing decorator stays
def call_gemini(message_text: str, system_instruction: str) -> dict:
    """..."""  # existing docstring stays
    start_time = time.time()
    
    try:
        # Create client and call API
        client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        config = types.GenerateContentConfig(system_instruction=system_instruction)
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=message_text,
            config=config
        )
        
        # Extract reply and tokens
        reply = response.text if hasattr(response, 'text') and response.text else ""
        usage = response.usage_metadata
        
        # Calculate duration and return
        duration = time.time() - start_time
        return {
            "reply": reply,
            "usage_metadata": {
                "input_tokens": usage.prompt_token_count,
                "output_tokens": usage.candidates_token_count,
                "total_tokens": usage.total_token_count
            },
            "duration": duration
        }
    
    except RetryError:
        raise GeminiAPIError("Gemini API unavailable after 3 attempts")
```

## Verification After Each Step

After implementing all steps:
1. Run `uv run pytest tests/test_module1.py` - all tests should pass
2. Run `uv run ask.py "What is FinnacleDesk?" --as E012` - should print reply with real token counts
3. Run `uv run check.py` - all 7 checks should pass
