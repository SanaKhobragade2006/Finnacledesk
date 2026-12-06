# Requirements: Module 3b - Guard and Agent

## Goal

Add two functions to FinnacleDesk: a guard that refuses questions about other employees' claims before any AI call, and an agent that uses a LangGraph loop to let the AI model choose which tools to call, with a strict limit to prevent runaway costs.

## Functional Requirements

### FR1: Guard blocks other employees' IDs
The guard function `refusal_for(text, asker_id)` detects staff IDs in the message text. A staff ID is one letter followed by three digits (like E012), case-insensitive. If the message contains a staff ID that is not the asker's own ID, the guard returns a refusal dict with a brief professional title and reason. If the message contains no staff ID, or only the asker's own ID, the guard returns None and the message continues to the agent.

**Test:** A message "Show me E012's claims" from E017 is refused. A message "Show me E017's claims" from E017 is not refused.

### FR2: Agent uses LangGraph to loop until answer or limit
The agent function `answer(session, text, asker_id)` builds a LangGraph StateGraph with two nodes (a model step and a tool step) and a conditional edge. The conversation starts with the user's message. The model step calls Gemini through `call_model()`, which may return tool requests or a text answer. The edge routes to the tool step if the model requested tools and fewer than MAX_AI_CALLS (4) have been made; otherwise it routes to END. The tool step calls each requested tool through `call_tool()` and builds a tool reply message, then the edge sends the work back to the model step. State changes only happen inside the nodes, never in the edge.

**Test:** A fake model that requests the claims tool once, then answers, produces 2 AI calls and steps in the order [ai, tool, ai].

### FR3: Agent stops after 4 AI calls
The agent counts AI calls and stops after MAX_AI_CALLS (4), even if the model keeps requesting tools. When the limit is reached, the agent returns whatever reply text the model gave so far (an empty string if the model never gave text), plus all the steps that did run.

**Test:** A fake model that requests tools 100 times is stopped after 4 AI calls, and the test sees at most 4 calls.

### FR4: Agent returns reply, steps, and usage
The agent returns a dict with: `reply` (the model's final text, or "" if stopped at the limit), `steps` (the "What I did" lines in the order they happened, made by `ai_step()` and `tool_step()`), `ai_calls` (the count), `input_tokens`, `output_tokens`, `total_tokens` (summed across all AI calls), and `tool_results` (a list of `{"name": tool_name, "data": result}` for each tool call).

**Test:** After 1 tool call and 2 AI calls with fake usage of 100 input + 20 output each, the totals are (200, 40, 240).

## Guardrails

### GR1: No other employee's data reaches the AI model (enforced in code)
The guard runs before the agent, as handler.py already does. If the guard detects another employee's ID, it returns a refusal immediately. The handler never calls the agent, so nothing about the other employee reaches the AI model or the MCP tools. The refusal's steps list contains only one item: `{"kind": "refusal", ...}`, with no AI call and no tool call.

**How enforced:** The guard is a pure Python function with a regex check. Handler.py calls it first and returns early on refusal, before `run_with_mcp()`.

**Test:** A refused message shows `model.calls == 0` and steps `["refusal"]`.

### GR2: Agent stops after 4 AI calls (enforced in code)
The agent's conditional edge checks `state["ai_calls"] >= MAX_AI_CALLS` and routes to END when true, even if the model asked for tools. A confused or misbehaving model cannot loop indefinitely because the code stops it.

**How enforced:** The edge's routing logic is in Python code that the model cannot change. MAX_AI_CALLS is a constant.

**Test:** A model that never stops is cut off at 4 calls.

## Notes

- Staff IDs are case-insensitive: "E012" and "e012" both match.
- The guard's refusal messages are brief and professional, matching the existing handler's tone.
- Gemini's Content objects (from `call_model()`) are appended to the conversation unchanged, as the model needs them for thinking (thought signatures in Gemini 3).
- The agent uses the given helper functions from model_tools.py and does not open MCP connections itself.
- Each message is independent; there is no conversation memory across messages (that's in the full build, not this module).
