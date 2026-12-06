"""FinnacleDesk's MCP server, built with FastMCP.

Each @mcp.tool() function becomes a tool the AI model can ask for. The model sees
the tool's name, its description (the docstring) and its inputs (the parameters),
so write the description for the model: what the tool returns, and in what format.
"""

import csv
import json
import logging
from pathlib import Path
from typing import Annotated

from dotenv import load_dotenv
from mcp.server.fastmcp import Context, FastMCP
from pydantic import BaseModel, Field

import handbook_search

load_dotenv()  # this server runs in its own process, so it loads .env itself
logger = logging.getLogger(__name__)

mcp = FastMCP("finnacle")


def asker_id_from(ctx: Context) -> str | None:
    """Who is asking. The desk puts it in the request's _meta; the model never sees it.

    _meta is an object, not a dictionary, so read it with getattr().
    """
    return getattr(ctx.request_context.meta, "asker_id", None)


class SearchHandbookInput(BaseModel):
    """The checked input of search_handbook."""
    question: str = Field(min_length=1, max_length=500)


@mcp.tool()
def search_handbook(
    question: Annotated[str, Field(min_length=1, max_length=500,
                                   description="The Finance policy question, as plain text of 1 to 500 characters.")],
    ctx: Context,
) -> str:
    """Search the FinWorks Finance Policy handbook.

    Input: question, plain text of 1 to 500 characters, for example "What is the meal limit for Grade 3?".
    Returns: a JSON list of up to 5 passages, best match first. Each passage has rule_id
    (for example FIN-001), title, text, source, and score (0 to 1). Cite rule IDs only from these passages.
    """
    logger.info("search_handbook called by %s", asker_id_from(ctx))
    checked = SearchHandbookInput(question=question)
    return json.dumps(handbook_search.search(checked.question), ensure_ascii=False)


# Module 3a: add the get_my_expense_claims tool below this line.


class GetMyExpenseClaimsInput(BaseModel):
    """Empty input model: the tool takes no parameters."""
    pass


@mcp.tool()
def get_my_expense_claims(ctx: Context) -> str:
    """Get the expense claims of the employee who is asking.

    Input: none. This tool takes no parameters. The employee is identified by the system,
    not by the AI model.
    
    Returns: a JSON list of expense claims for the employee who is asking, newest first
    (sorted by expense_date descending, then claim_id descending). Each claim has these fields:
    - claim_id (string, for example "EXP-0033")
    - employee_id (string, for example "E017")
    - expense_date (string in YYYY-MM-DD format, for example "2026-12-07")
    - vendor (string, for example "The Bay Leaf")
    - category (string, for example "client_entertainment")
    - amount (number in rupees, for example 4200)
    - status (string, for example "pending" or "approved")
    - decided_by (string, for example "AUTO-001", or empty string if pending)
    - submitted_on (string in YYYY-MM-DD format, for example "2026-12-08")
    
    If the employee has no claims, returns an empty list [].
    """
    asker_id = getattr(ctx.request_context.meta, "asker_id", None)
    logger.info("get_my_expense_claims called by %s", asker_id)
    
    if asker_id is None:
        raise RuntimeError("Cannot retrieve expense claims: asker is missing from request meta.")
    
    # Read the expense claims CSV
    csv_path = Path("data/expense_claims.csv")
    try:
        with open(csv_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            all_claims = list(reader)
    except FileNotFoundError:
        raise RuntimeError(f"Expense claims data file not found: {csv_path}")
    except Exception as e:
        raise RuntimeError(f"Cannot read expense claims data: {e}")
    
    # Filter to only the asker's claims
    my_claims = [claim for claim in all_claims if claim["employee_id"] == asker_id]
    
    # Sort by expense_date descending, then claim_id descending
    my_claims_sorted = sorted(
        my_claims,
        key=lambda c: (c["expense_date"], c["claim_id"]),
        reverse=True
    )
    
    # Convert amount from string to integer
    for claim in my_claims_sorted:
        claim["amount"] = int(claim["amount"])
    
    return json.dumps(my_claims_sorted, ensure_ascii=False)

