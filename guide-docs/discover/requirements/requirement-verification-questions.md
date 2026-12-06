# Requirement Verification Questions: Module 3b

## 1. Staff ID detection pattern
When detecting staff IDs in the guard, should the pattern:
- **A. Match only uppercase (E012) and lowercase (e012) exactly** ✓ Recommended
- B. Match partial IDs like "E01" or mixed case like "e012"
- C. Match IDs with spaces like "E 012"
- D. Other (please describe)

**Reason:** The task specifies "E012 or e012" as examples, suggesting exact case-insensitive matching of the full pattern (letter + three digits). The tests use complete IDs in both cases.

[Answer]:A

---

## 2. Guard refusal message tone
The refusal's title and reason should be:
- **A. Brief and professional** ("Access restricted", "You can only view your own expense claims") ✓ Recommended
- B. Detailed and apologetic with alternatives
- C. Technical with security terminology
- D. Other (please describe)

**Reason:** Employees need a clear, quick explanation. The existing handler already has professional tone in other refusals ("Unknown employee", "Image not supported").

[Answer]:A

---

## 3. Agent loop exit condition
When the agent reaches MAX_AI_CALLS (4), should it:
- **A. Return with whatever reply text the model gave so far (empty string "" if none), plus all the steps that did run** ✓ Recommended
- B. Add a special "limit reached" step to explain why it stopped
- C. Return an error message instead of a reply
- D. Other (please describe)

**Reason:** The task says return `reply: ""` if stopped at the limit without one. The test checks the agent doesn't exceed 4 calls and that steps show what actually happened. No error or extra explanation step is mentioned.

[Answer]:A

---

## 4. LangGraph state structure
The state dict should track:
- **A. conversation (list of Content), tools (list), asker_id (str), ai_calls (int), plus accumulators for steps, tokens and tool_results** ✓ Recommended
- B. Only conversation and ai_calls, computing everything else at the end
- C. Add fields for a maximum token budget or time limit
- D. Other (please describe)

**Reason:** The agent needs the conversation for the next AI call, the tools list from the MCP session, and counters to build the return dict. The tests expect `steps`, `ai_calls`, token counts and `tool_results` in the result.

[Answer]:A

---

## 5. Edge routing logic
After the model step, the edge should route to END when:
- **A. The model gave a text reply (no tool calls requested), OR ai_calls >= MAX_AI_CALLS** ✓ Recommended
- B. Only when the model gave a text reply, ignoring the call limit
- C. Only when ai_calls >= MAX_AI_CALLS, letting the model continue if under
- D. Other (please describe)

**Reason:** The agent should answer when the model is ready, or stop at the limit. The task says "ends after the answer or after 4 AI calls". If the model asks for tools but we're at the limit, we can't call them, so we end.

[Answer]:A

---

## 6. Testing scope
Beyond the locked test file, should I:
- **A. Add no extra tests (the locked tests are complete for this module)** ✓ Recommended
- B. Add a test file for edge cases like empty tool results or MCP errors
- C. Add integration tests with the real MCP server
- D. Other (please describe)

**Reason:** The task says "If you want an extra test, add it in a new file", suggesting it's optional. The workflow says "Keep to the module's scope" and "suggest anything extra... at Finish". The locked tests cover the requirements.

[Answer]:A

---

## Assumptions

1. **Staff ID format:** A staff ID is one letter (E) followed by exactly three digits (012), case-insensitive.
2. **Guard runs first:** The guard checks the message text before any AI or tool call, as handler.py already does.
3. **Agent state is immutable in edges:** LangGraph 1.2.16 ignores state changes in conditional edges; only nodes (steps) can modify state.
4. **Tool results format:** Each tool result is `{"name": tool_name, "data": result_from_call_tool}`, matching the return dict's `tool_results` list.
5. **Gemini's Content objects are opaque:** The agent keeps and passes them unchanged, as model_tools.py's docstring says.
6. **No conversation memory:** Each message is independent; the conversation starts fresh with the user's text, as the task specifies.
