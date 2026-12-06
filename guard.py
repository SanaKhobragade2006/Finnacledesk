"""Module 3b: the guard. It runs before the agent, so a refused message never reaches the AI model."""

import re


def refusal_for(text: str, asker_id: str) -> dict | None:
    """Refuse a message that names another employee's staff ID.

    Staff IDs look like E012; people may type them in lower case too (e012).
    Return None if the message may go on: it names no staff ID, or only the asker's own.
    Otherwise return {"title": "...", "reason": "..."}, in plain words for the employee.
    """
    # Pattern: one letter followed by three digits, case-insensitive
    pattern = r'[A-Z]\d{3}'
    found_ids = re.findall(pattern, text, re.IGNORECASE)
    
    # Normalize for comparison
    asker_id_upper = asker_id.upper()
    
    # Check if any found ID is different from the asker's
    for found_id in found_ids:
        if found_id.upper() != asker_id_upper:
            return {
                "title": "Access restricted",
                "reason": "You can only view your own expense claims."
            }
    
    # No other employee's ID found
    return None
