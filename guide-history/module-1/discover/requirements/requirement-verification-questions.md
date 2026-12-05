# Requirement Verification Questions - Module 1

## Question 1: Retry decorator placement
When implementing the retry logic with tenacity, should the `@retry` decorator be:

A. Applied directly to `call_gemini()` itself  
B. Applied to an internal helper function that makes the actual API call  
C. Implemented manually with a loop inside `call_gemini()`  
D. Other (please describe)

**Recommended:** A - Apply directly to `call_gemini()` for simplicity and clarity

**Reason:** The docstring describes retry as part of `call_gemini()`'s contract, so decorating the function directly is clearest for a learning context.

[Answer]:A

---

## Question 2: Duration measurement with retries
The `duration` field should measure:

A. Only the time of the final successful call  
B. Total time including all retry attempts and waits  
C. Average time per attempt  
D. Other (please describe)

**Recommended:** B - Total time including all retry attempts and waits

**Reason:** The handler uses this for user-facing reporting, so total wall-clock time is most accurate for what the user experienced.

[Answer]:B

---

## Question 3: Empty response handling
If Gemini returns a response but with no text (empty or None), should `call_gemini()`:

A. Return an empty string "" for the reply field  
B. Raise GeminiAPIError  
C. Retry the call  
D. Other (please describe)

**Recommended:** A - Return an empty string "" for the reply field

**Reason:** The test expects this behavior, and the handler can deal with an empty reply gracefully.

[Answer]:A

---

## Question 4: Which exceptions trigger a retry?
The retry logic should catch and retry on:

A. All exceptions from generate_content()  
B. Only specific Gemini API errors (e.g., 503, rate limits)  
C. RuntimeError and similar general exceptions  
D. Other (please describe)

**Recommended:** A - All exceptions from generate_content()

**Reason:** The test uses RuntimeError("503 The model is overloaded"), and real API calls can fail in various ways. Retrying all exceptions is safest.

[Answer]:A

---

## Question 5: Logging during retries
Should the function log retry attempts?

A. Yes, log each retry at INFO level  
B. Yes, log each retry at WARNING level  
C. No, stay silent to avoid noise  
D. Other (please describe)

**Recommended:** C - No, stay silent to avoid noise

**Reason:** The logger is already configured at INFO level elsewhere. For a learning module, keeping logs minimal helps students see what matters. The tenacity library can add its own logging if needed later.

[Answer]:C

---

## Assumptions

1. **API key validation**: We assume `os.getenv("GEMINI_API_KEY")` returns a valid key; we won't validate it before calling.

2. **Token count presence**: We assume Gemini's response always includes `usage_metadata` with the three token count fields when the call succeeds.

3. **System instruction format**: We assume passing `system_instruction` as a string to `GenerateContentConfig` is correct per the google-genai library.

4. **Model availability**: We assume `MODEL_NAME = "gemini-3.5-flash-lite"` is a valid, accessible model.

5. **Thread safety**: This module doesn't need thread-safe retry state since each call is independent.
