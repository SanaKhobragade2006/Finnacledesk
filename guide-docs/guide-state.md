# Guide state: Module 3a

**Current stage:** Finish (Deploy phase)
**Completed stages:** Start, Requirements, Execution plan, Code generation plan, Code and test run

This is the first module in this guide-docs folder. Module 3a adds the get_my_expense_claims tool.

## Summary

The get_my_expense_claims tool has been implemented in finnacle_mcp_server/server.py. It reads expense claims from data/expense_claims.csv and returns only the asker's claims, newest first. The tool takes no inputs - the asker is identified from ctx.request_context.meta, ensuring employees can only see their own claims. Ready to commit.
