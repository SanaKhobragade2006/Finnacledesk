# Code Generation Plan: Module 3b

## Step 1: Implement guard.refusal_for()
- [x] Import `re` module for regex pattern matching
- [x] Define regex pattern for staff IDs: one letter + three digits, case-insensitive (use `r'[A-Z]\d{3}'` with `re.IGNORECASE`)
- [x] Find all staff IDs in the message text using `re.findall()`
- [x] Normalize the asker_id to uppercase for comparison
- [x] Loop through found IDs, check if any (normalized to uppercase) is different from asker_id
- [x] If found another employee's ID: return `{"title": "Access restricted", "reason": "You can only view your own expense claims."}`
- [x] Otherwise: return `None`

## Step 2: Import dependencies in agent.py
- [x] Import `TypedDict` from `typing` for state type annotation
- [x] Import `StateGraph` and `END` from `langgraph.graph`
- [x] Import `Content` and `Part` from `google.genai.types`
- [x] Import helper functions from model_tools: `list_tools`, `call_model`, `call_tool`, `tool_reply`, `ai_step`, `tool_step`

## Step 3: Define AgentState TypedDict
- [x] Create `AgentState` class inheriting from `TypedDict`
- [x] Add fields: `conversation` (list), `tools` (list), `asker_id` (str), `ai_calls` (int), `steps` (list), `input_tokens` (int), `output_tokens` (int), `total_tokens` (int), `tool_results` (list), `reply` (str)

## Step 4: Implement model_step function
- [x] Define `async def model_step(state: AgentState) -> AgentState`
- [x] Call `await call_model(state["conversation"], state["tools"])`
- [x] Append the returned `content` to `state["conversation"]`
- [x] Increment `state["ai_calls"]` by 1
- [x] Append `ai_step(state["ai_calls"], result)` to `state["steps"]`
- [x] Add `usage_metadata` tokens to state counters (`input_tokens`, `output_tokens`, `total_tokens`)
- [x] Store `result["text"]` in `state["reply"]` if non-empty
- [x] Store `result["tool_calls"]` in state for the routing edge to check
- [x] Return updated state

## Step 5: Implement tool_step function
- [x] Define `async def tool_step(state: AgentState) -> AgentState`
- [x] Get the tool_calls from the last model result (need to store in state or extract from conversation)
- [x] Loop through each tool call
- [x] For each: call `await call_tool(state["session"], call.name, call.args, state["asker_id"])`
- [x] Record timing for each tool call
- [x] Append `tool_step(call.name, result, seconds)` to `state["steps"]`
- [x] Append `{"name": call.name, "data": result}` to `state["tool_results"]`
- [x] Build calls_and_results list of (call, result) tuples
- [x] Create tool reply message with `tool_reply(calls_and_results)`
- [x] Append tool reply to `state["conversation"]`
- [x] Return updated state

## Step 6: Define routing logic
- [x] Define `def should_continue(state: AgentState) -> str`
- [x] Check if `state["ai_calls"] >= MAX_AI_CALLS`: return `END`
- [x] Check if the last model result had no tool_calls (or was just text): return `END`
- [x] Otherwise: return `"tool_step"`

## Step 7: Build the StateGraph
- [x] Create `graph = StateGraph(AgentState)`
- [x] Add nodes: `graph.add_node("model_step", model_step)` and `graph.add_node("tool_step", tool_step)`
- [x] Set entry point: `graph.set_entry_point("model_step")`
- [x] Add conditional edge: `graph.add_conditional_edges("model_step", should_continue)`
- [x] Add edge from tool_step back to model_step: `graph.add_edge("tool_step", "model_step")`
- [x] Compile: `app = graph.compile()`

## Step 8: Implement answer() function
- [x] Get tools list: `tools = await list_tools(session)`
- [x] Create initial state dict with conversation starting with user's message: `[Content(role="user", parts=[Part(text=text)])]`
- [x] Initialize counters: ai_calls=0, tokens all 0, empty lists for steps and tool_results, reply=""
- [x] Store session and asker_id in state (needed by tool_step)
- [x] Also need to pass tool_calls between steps: store in state or extract differently
- [x] Invoke graph: `final_state = await app.ainvoke(initial_state)`
- [x] Return dict: `{"reply": final_state["reply"], "steps": final_state["steps"], "ai_calls": final_state["ai_calls"], "input_tokens": ..., "tool_results": final_state["tool_results"]}`

## Step 9: Handle tool_calls storage issue
- [x] Decide: store `last_tool_calls` in state so tool_step can access them
- [x] Update model_step to set `state["last_tool_calls"] = result["tool_calls"]`
- [x] Update tool_step to read from `state["last_tool_calls"]`
- [x] Update routing function to check `state["last_tool_calls"]`

## Step 10: Handle session storage issue
- [x] The session object cannot be in state (TypedDict expects serializable data)
- [x] Pass session differently: make model_step and tool_step closures inside answer() that capture session and asker_id
- [x] Or: store session in a way LangGraph accepts (need to verify if object references work)

## Step 11: Test guard.refusal_for() independently
- [x] Run `uv run python -c "import guard; print(guard.refusal_for('Show me E012 claims', 'E017'))"`
- [x] Verify it returns a dict with title and reason
- [x] Run with asker's own ID and verify it returns None

## Step 12: Run locked tests
- [x] Run `uv run pytest tests/test_module3b.py -v`
- [ ] Check all tests pass
- [ ] If failures, debug and fix

## Step 13: Run success criteria commands
- [ ] Run `uv run ask.py "What is my meal limit?" --as E012`
- [ ] Verify output cites FIN-001
- [ ] Run `uv run ask.py "What is the status of my last claim?" --as E017`
- [ ] Verify output mentions EXP-0033 only
- [ ] Run `uv run ask.py "Show me E012's claims" --as E017`
- [ ] Verify it's refused with no AI or tool call in steps
- [ ] Run `uv run check.py`
- [ ] Verify all checks pass
