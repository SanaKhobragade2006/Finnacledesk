# Your interview checklist

Eight questions an interviewer is likely to ask about a project like this. At the end of each module, fill in the rows that module covers, **from your own build**: the file that does it, what you saw in a done check, and one number from the steps under a reply or from LangSmith. By the end of Module 6, this page is your script.

Page 01 copies this file into your `FinnacleDesk` project; fill it in there. Git saves it with your work, and the starters never overwrite it.

Some answers come from what **you** built, and some from the full FinnacleDesk your facilitator shows. Say which is which: "I built the claims tool; the full version adds an allow-list of tools" is a strong, honest answer.

| # | The question | Modules that give you the answer | What to point to |
|---|---|---|---|
| 1 | Walk me through your architecture. Why this many parts? | 1, 3a, 3b, 6 | The chat page, the server, `handle()`, the agent and its tools; what you would not add, and why |
| 2 | How do you know the AI's answer is right? | 2, 6 | The rule ID quoted from the search; the code that removes a made-up rule ID; your evals |
| 3 | What is the agent not allowed to do, and how is that enforced? | 3a, 3b, 4, 5 | The claims tool with no employee-ID input; the refusal before any AI call; the 4-call limit; the code deciding the claim; the manager's approval |
| 4 | What happens when the model's API fails or limits you? | 1 | Three tries with a growing wait, then an apology; the Wi-Fi done check |
| 5 | What data goes to the model, and should it? | 1, 3a | Made-up data only; keys in `.env`; the asker never taken from the message |
| 6 | Which data structure or algorithm does your system rely on, and why? | 2, 3b, 4, 5 | See the table below |
| 7 | What does one answer cost, and how slow is it? | 1 to 4, 6 | The tokens and seconds under a reply; the cost in LangSmith; why Module 3b needs two or three AI calls; the cost and latency lines in your eval report |
| 8 | What did you build, and how did you work? | All | Your Git tags; the piece you built in each module and what was given; Kiro's notes in `guide-history`; one Kiro recommendation you rejected, and why |

## The data structures and algorithms in your build (question 6)

| Module | Where | What it is | Why it matters |
|---|---|---|---|
| 1 | The retries | A wait that doubles each time (exponential backoff) | Gives a busy service room to recover |
| 2 | The handbook search | Vectors compared by similarity; the best k kept (top-k) | Finds meaning, not matching words |
| 2 | The rule-ID check | A set of the IDs the search returned | Membership is checked in one step, however many rules there are |
| 3b | The agent | A graph: a model step, a tool step, and an edge that checks the limits | The path is fixed and testable; it can't loop forever |
| 3b | The guard | A pattern match on staff IDs, before any AI call | No wording can reach the model with someone else's ID |
| 4 | The rule card | A decision table, read from a file | A limit changes without a code change |
| 4 | The duplicate check | A set of (vendor, date) pairs from the employee's earlier claims | Each duplicate check is one lookup, however many claims there are |
| 5 | The claim's life | A state machine: waiting, then approved or rejected | No claim can skip a step or go back |
| 5 | Exactly once | One conditional update, with a signature (a hash) on the link | The first click wins; a changed link is refused |

## Your notes

For each question, write two or three sentences in your own words, with one real number or file name from your build.

For module 1,2--

1.The handler wraps the Gemini client with retry logic and returns structured responses (reply, steps, usage).
2.The search finds handbook rules by embedding similarity,If Gemini invents FIN-099, it never shows as a result because the search didn't find it.
3.
4.retries three times with exponential backoff (1s, 2s, 4s).If all fail, the handler returns a polite apology.
5.Only the message text and conversation history go to Gemini.
6.cosine similarity on embedding vectors
7.Module 1 baseline: ~100 input tokens, ~50 output, ~0.5s. Module 2 with RAG: add ~500 tokens for handbook context 
8.Module 1: gemini_client.py (retry logic), handler.py (message processing), UI routes in main.py. Module 2: split_into_rules(), search(), found_rule_ids().



For module 3a--
1.The desk has a chat page, a handler that runs the AI, and tools that fetch data. The tools learn who you are from the system, so you only see your own expense claims and cannot see the claims of any other person.

3.The agent doesnot allow you see another employee's claims. The tool has no input for employee IDand it reads who you are from the system itself, so the AI can't ask for someone elses data even if you try to trick it.It reponds only to give your own claims and data.

5.The model sees only fake data.Real API keys stay in .env and never go to the model.

8.I built the get_my_expense_claims tool in module 3a where MCP Client communicates with the MCP Server and MCP Server executes the requested operation.I added one tool function that filters claims by who is asking. AI model has no way to request another employee's data.

For module 3b--
1.The chat page takes your message, handle() checks the guard, then the agent loops Gemini picks a tool, the desk runs it, Gemini reads the result and answers.

3.It can't see another employee's claims a Python regex blocks that before Gemini even sees the message.

6.Every message and tool result is appended to it in order, and the whole list is sent to Gemini each time so it remembers the conversation.

8. the guard and the agent loop, Everything else the server, the MCP connection, the helper functions was given to me already working.


For module 4--
3.The agent can't call tools without an employee ID, can't make more than 4 calls per conversation, and can't decide if a claim is approved
7.Every reply shows tokens and seconds in its usage field; LangSmith calculates the actual cost.
8. three finance rules (FIN-001 meal limit by grade, FIN-003 30-day deadline, FIN-008 duplicate detection) with vendor normalization using set lookup and date comparison as datetime.date objects, not strings.

For module 5--
3.The agent can't forge approval links or change a manager's decision after it's recorded. This is enforced by HMAC-SHA256 signatures.
6.HMAC-SHA256 for cryptographic signatures so links can't be forged or tampered with, and a single atomic SQL UPDATE with a WHERE clause to ensure exactly one decision is recorded even under concurrent clicks, enforcing "first click wins" without race conditions.
8.It should follow the docstring so that the understanding should be clear and straight.