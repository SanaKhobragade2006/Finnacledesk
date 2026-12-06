"""Quick manual test of decide_claim"""
from datetime import date
from claim_rules import decide_claim

RULES = {"meal_limit": {"1": 1500.0, "2": 2000.0, "3": 2500.0}, "max_age_days": 30}
TODAY = date(2026, 12, 9)

# Test 1: A claim that passes all three
claim1 = {"employee_id": "E012", "grade": "3", "vendor": "Cafe Aroma", "expense_date": "2026-12-07", "amount": 1200}
result1 = decide_claim(claim1, RULES, [], TODAY)
print("Test 1 - Pass all three:")
print(f"  Decision: {result1['decision']}, Decided by: {result1['decided_by']}")
print(f"  Checks: {len(result1['checks'])}")
for c in result1['checks']:
    print(f"    - {c['rule_id']}: {c['passed']}")

# Test 2: Over limit
claim2 = {"employee_id": "E012", "grade": "3", "vendor": "Cafe Aroma", "expense_date": "2026-12-07", "amount": 2501}
result2 = decide_claim(claim2, RULES, [], TODAY)
print("\nTest 2 - Over limit:")
print(f"  Decision: {result2['decision']}, Decided by: {result2['decided_by']}")

# Test 3: Past deadline
claim3 = {"employee_id": "E012", "grade": "3", "vendor": "Cafe Aroma", "expense_date": "2026-11-08", "amount": 1200}
result3 = decide_claim(claim3, RULES, [], TODAY)
print("\nTest 3 - Past deadline:")
print(f"  Decision: {result3['decision']}, Decided by: {result3['decided_by']}")

# Test 4: Duplicate
earlier = [{"vendor": "CAFE AROMA", "expense_date": "2026-12-07"}]
claim4 = {"employee_id": "E012", "grade": "3", "vendor": "Cafe  Aroma ", "expense_date": "2026-12-07", "amount": 1200}
result4 = decide_claim(claim4, RULES, earlier, TODAY)
print("\nTest 4 - Duplicate:")
print(f"  Decision: {result4['decision']}, Decided by: {result4['decided_by']}")

print("\n✓ All manual tests complete")
