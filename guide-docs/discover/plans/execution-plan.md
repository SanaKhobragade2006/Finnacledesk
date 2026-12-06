# Execution Plan: Module 3b

## Files to Change

### 1. guard.py
**Current state:** Empty stub with `NotImplementedError`

**What will change:** Fill in `refusal_for(text, asker_id)` to:
- Use a regex pattern to find staff IDs (one letter + three digits, case-insensitive) in the message text
- Compare any found IDs against the asker's own ID (case-insensitive comparison)
- Return `{"title": "...", "reason": "..."}` if another employee's ID is found
- Return `None` if no ID is found, or only the asker's own ID is found

### 2. agent.py
**Current state:** Empty stub with `NotImplementedError` and MAX_AI_CALLS constant

**What will change:** Fill in `answer(session, text, asker_id)` to:
- Get the MCP tools list with `await list_tools(session)`
- Define a TypedDict for the LangGraph state with fields: conversation, tools, asker_id, ai_calls, steps, input_tokens, output_tokens, total_tokens, tool_results, reply
- Create a StateGraph with two nodes: `model_step` and `tool_step`
- **model_step**: calls `call_model()`, appends the Content to conversation, increments ai_calls, adds an ai_step, accumulates tokens, and stores reply text
- **tool_step**: calls `call_tool()` for each requested tool, appends tool results to tool_results list, adds tool_step entries, creates a tool_reply Content and appends it to conversation
- Add conditional edge from model_step: routes to tool_step if tool_calls exist and ai_calls < MAX_AI_CALLS, else routes to END
- Add edge from tool_step back to model_step
- Set model_step as entry point
- Compile and invoke the graph with initial state
- Return the final state as a dict with reply, steps, ai_calls, tokens, and tool_results

## Tests to Write

No new test files. The locked test file `tests/test_module3b.py` already covers:
- Guard refuses another employee's ID
- Guard allows no ID or the asker's own ID
- Refused message makes no AI or tool call
- Agent calls tool then answers with correct steps order
- Agent stops after 4 AI calls
- Token counting works
- Two messages in a row through the chat route work

## What Will NOT Be Done

The following are mentioned in the task as "in the full build" but not part of this module:
- Conversation memory across messages
- Asking questions back to the user (clarification)
- A YAML allow-list of permitted questions
- Extra test files for edge cases

These will be suggested at Finish but not built now.

## Order of Work

1. Implement `guard.refusal_for()` first (simpler, no async, can test immediately)
2. Implement `agent.answer()` with LangGraph structure
3. Run the locked tests
4. Run the success criteria commands (`ask.py` with different questions)
5. Run `check.py`
6. Fix any failures and re-test
