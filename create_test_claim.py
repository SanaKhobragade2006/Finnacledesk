"""Create a test claim for manager review."""
import sqlite3
from datetime import datetime

conn = sqlite3.connect('data/claims.db')

# Insert a test claim
claim_id = "EXP-9999"
conn.execute("""
    INSERT OR REPLACE INTO claims 
    (claim_id, employee_id, expense_date, vendor, category, amount, status, decided_by, submitted_on)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
""", (claim_id, "E013", "2024-11-15", "Test Vendor", "Food", 1250.00, "manager_review", "", datetime.now().isoformat()))

# Insert some failed checks so it looks realistic
conn.execute("DELETE FROM claim_checks WHERE claim_id = ?", (claim_id,))
conn.execute("""
    INSERT INTO claim_checks (claim_id, position, rule_id, name, checked, passed)
    VALUES (?, ?, ?, ?, ?, ?)
""", (claim_id, 1, "R002", "Amount reasonable", "₹1,250.00 > ₹1,000", 0))

conn.commit()
conn.close()

print(f"Created test claim {claim_id} in manager_review status")
