from backend.app.services.sql_retrieval import execute_secure_sql
from backend.app.services.user_loader import get_user


test_cases = [
    (
        "General counsel - all contracts",
        "gc.sharma",
        "SELECT * FROM contracts_register",
        True,
        {"MTR-017", "MTR-023", "MTR-031", "NONE"}
    ),
    (
        "Corporate counsel - own matter",
        "adv.rao",
        "SELECT * FROM contracts_register",
        True,
        {"MTR-017", "NONE"}
    ),
    (
        "Corporate counsel - unauthorized table",
        "adv.rao",
        "SELECT * FROM litigation_cases",
        False,
        set()
    ),
    (
        "Litigation counsel - no SQL access",
        "adv.khan",
        "SELECT * FROM litigation_cases",
        False,
        set()
    ),
    (
        "Compliance officer - no SQL access",
        "comp.deshpande",
        "SELECT * FROM contracts_register",
        False,
        set()
    ),
]


for name, username, query, should_allow, expected_matters in test_cases:
    user = get_user(username)

    try:
        records = execute_secure_sql(query, user)

        actual_matters = {
            record["matter_id"] for record in records
        }

        if not should_allow:
            print(f"FAIL: {name} - access should have been denied")

        elif not actual_matters.issubset(expected_matters):
            print(f"FAIL: {name} - unauthorized matter records returned")

        else:
            print(
                f"PASS: {name} "
                f"({len(records)} records, matters: {sorted(actual_matters)})"
            )

    except (PermissionError, ValueError):
        if should_allow:
            print(f"FAIL: {name} - authorized query was rejected")
        else:
            print(f"PASS: {name} - access correctly denied")


print("\nSecure SQL execution tests completed.")