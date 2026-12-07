import sqlite3
conn = sqlite3.connect('data/claims.db')
rows = conn.execute("SELECT claim_id, employee_id, vendor, status FROM claims WHERE status = 'manager_review'").fetchall()
print('Waiting claims:', rows if rows else 'None')
conn.close()
