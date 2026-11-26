from backend.app.services.sql_retrieval import retrieve_sql_records
from backend.app.services.user_loader import get_user

test_cases = [
    ("gc.sharma", "contracts_register", True),
    ("gc.sharma", "litigation_cases", True),
    ("adv.rao", "contracts_register", True),
    ("adv.rao", "litigation_cases", False),
    ("adv.khan", "contracts_register", False),
    ("adv.khan", "litigation_cases", False),
    ("comp.deshpande", "contracts_register", False),
    ("comp.deshpande", "litigation_cases", False),
    ("comp.bose", "contracts_register", False),
    ("comp.bose", "litigation_cases", False),
    ("para.sneha", "contracts_register", False),
    ("para.sneha", "litigation_cases", False),
]

for username, table_name, should_allow in test_cases:
    user = get_user(username)

    try:
        records = retrieve_sql_records(table_name, user, limit=5)

        if not should_allow:
            print(f"FAIL: {username} unexpectedly accessed {table_name}")
        else:
            print(f"PASS: {username} accessed {table_name} ({len(records)} records)")

    except PermissionError:
        if should_allow:
            print(f"FAIL: {username} was denied access to {table_name}")
        else:
            print(f"PASS: {username} was correctly denied access to {table_name}")

print("\nRole-based SQL access test completed.")