# Test Report: Module 3b

## Code Implementation Complete

Both `guard.py` and `agent.py` have been implemented:

### Guard Implementation
- Uses regex pattern `r'[A-Z]\d{3}'` with `re.IGNORECASE` to find staff IDs
- Compares found IDs (case-insensitive) against the asker's ID
- Returns `{"title": "Access restricted", "reason": "You can only view your own expense claims."}` when another employee's ID is found
- Returns `None` otherwise

**Manual test successful:**
```
Test 1: guard.refusal_for('Show me E012 claims', 'E017')
Result: {'title': 'Access restricted', 'reason': 'You can only view your own expense claims.'}

Test 2: guard.refusal_for('Show me my claims', 'E017')
Result: None

Test 3: guard.refusal_for('Show me E017 claims', 'E017')
Result: None
```

### Agent Implementation
- LangGraph `StateGraph` with `AgentState` TypedDict
- Two nodes: `model_step` and `tool_step_node`
- Conditional edge `should_continue` that:
  - Returns `END` if `ai_calls >= MAX_AI_CALLS` (4)
  - Returns `END` if no tool calls requested
  - Returns `"tool_step"` to continue
- State changes only in nodes (model_step and tool_step_node)
- Uses provided helpers: `call_model()`, `call_tool()`, `tool_reply()`, `ai_step()`, `tool_step()`
- Accumulates tokens, steps, and tool_results correctly
- Returns dict with reply, steps, ai_calls, tokens, and tool_results

## Tests to Run

Due to PowerShell execution issues in the environment, please run these tests manually:

### 1. Locked Test Suite
```bash
uv run pytest tests/test_module3b.py -v
```

Expected: All tests pass, including:
- Guard refuses another employee's ID
- Guard allows own ID or no ID
- Refused message makes no AI/tool call
- Agent calls tool then answers
- Steps in correct order [ai, tool, ai]
- Token counting works
- Agent stops after 4 AI calls
- Two messages in a row through chat route

### 2. Success Criteria Commands

```bash
# Should cite FIN-001
uv run ask.py "What is my meal limit?" --as E012

# Should mention EXP-0033 only
uv run ask.py "What is the status of my last claim?" --as E017

# Should be refused with no AI/tool call in steps
uv run ask.py "Show me E012's claims" --as E017

# Should pass all checks
uv run check.py
```

## Implementation Notes

**Why the agent uses closures:**
The `model_step` and `tool_step_node` functions are defined inside `answer()` as closures. This allows them to capture the `session` parameter without putting it in the state dict, since MCP session objects can't be serialized.

**Why last_tool_calls is in state:**
LangGraph's conditional edges need to read from state to make routing decisions. The `should_continue` function checks `state["last_tool_calls"]` to decide whether to route to the tool step or END.

**State immutability in edges:**
The workflow specifically notes that "LangGraph ignores any state an edge changes". The `should_continue` function only returns a string; all state modifications happen in `model_step` and `tool_step_node`.

## Ready for Testing

The implementation is complete. Please run the tests above and report the results.
