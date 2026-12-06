# Requirement verification questions: Module 3a

These questions clarify design choices where the module prompt leaves room for interpretation. Answer each one, and I'll use your answers to write the requirements.

## Question 1: What to return when an employee has no claims?

The tool will find the asker's claims by filtering expense_claims.csv. What should it return when that employee has zero claims?

A. An empty JSON list: `[]` **(Recommended)**  
B. A JSON object with a message: `{"message": "No claims found"}`  
C. Raise an error that says no claims were found  
D. Other (please describe)

**Why A:** An empty list is the most common pattern for "no results" in tools and APIs. The model can easily check the length and phrase an answer, and it matches Python's `filter()` behavior.

[Answer]:A

---

## Question 2: How should the tool handle CSV parsing errors?

If expense_claims.csv is missing or corrupted, what should the tool do?

A. Raise an error that says the data file is unavailable **(Recommended)**  
B. Return an empty list  
C. Log the error and return a JSON error object  
D. Other (please describe)

**Why A:** A missing or corrupted file is a system failure, not a "no results" case. Raising an error stops the workflow and signals that something needs fixing, which is safer than silently returning nothing.

[Answer]:A

---

## Question 3: Should the tool validate that the asker_id exists in employees.csv?

The tool knows who is asking from the request's meta. Should it check that the employee ID is in employees.csv before searching claims?

A. No, just filter claims by employee_id; if they're not in employees.csv they'll get zero claims **(Recommended)**  
B. Yes, raise an error if the asker_id is not in employees.csv  
C. Yes, but log a warning instead of raising an error  
D. Other (please describe)

**Why A:** The tool's job is to return claims for the asker. If the asker isn't in employees.csv, they simply have no claims (or none yet). Checking employees.csv adds a dependency and an extra failure mode without a clear benefit for this use case.

[Answer]:A

---

## Question 4: What fields should each claim include in the JSON output?

expense_claims.csv has these columns: claim_id, employee_id, expense_date, vendor, category, amount, status, decided_by, submitted_on.

Which fields should the tool return?

A. All fields from the CSV **(Recommended)**  
B. All except employee_id (since the asker already knows they're asking about themselves)  
C. Only claim_id, expense_date, vendor, category, amount, status (drop decided_by and submitted_on)  
D. Other (please describe)

**Why A:** The model might need any of these fields to answer a question. Including all of them is simpler than guessing which ones matter, and the extra data is small.

[Answer]:A 

---

## Question 5: How should the tool handle the "decided_by" field when status is "pending"?

Looking at the data, EXP-0033 has status "pending" and decided_by is empty. Should the tool:

A. Return decided_by as an empty string when it's empty in the CSV **(Recommended)**  
B. Return decided_by as `null` when it's empty  
C. Omit the decided_by field entirely when status is pending  
D. Other (please describe)

**Why A:** The CSV uses an empty string, so the tool should reflect what's in the data. Converting to null or omitting the field adds logic that might confuse later analysis.

[Answer]:A

---

## Assumptions

I'm making these assumptions unless you tell me otherwise:

1. **Date format:** The CSV's dates are already in YYYY-MM-DD format, so the tool returns them as-is.
2. **Amount format:** The amount in the CSV is in rupees and stored as a number. The tool will return it as a number in the JSON (not formatted with currency symbols).
3. **Sorting:** "Newest first" means sorted by expense_date descending. If two claims have the same expense_date, they're sorted by claim_id descending as a tiebreaker.
4. **Case sensitivity:** The employee_id match is case-sensitive (E012 is different from e012).
5. **CSV location:** The file is at `data/expense_claims.csv`, relative to the project root where the MCP server runs.

If any of these assumptions are wrong, please let me know.
