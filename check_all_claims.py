import sqlite3
conn = sqlite3.connect('data/claims.db')
rows = conn.execute("SELECT claim_id, employee_id, vendor, status, decided_by FROM claims ORDER BY submitted_on DESC LIMIT 10").fetchall()
print('Recent claims:')
for row in rows:
    print(f"  {row}")
conn.close()
