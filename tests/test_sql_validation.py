from backend.app.services.sql_query_generator import validate_sql_query
from backend.app.services.user_loader import get_user

gc_user = get_user("gc.sharma")
corporate_user = get_user("adv.rao")

test_cases = [
    (
        "Valid SELECT",
        "SELECT * FROM contracts_register LIMIT 5",
        gc_user,
        True
    ),
    (
        "Valid corporate SELECT",
        "SELECT contract_id FROM contracts_register",
        corporate_user,
        True
    ),
    (
        "Unauthorized table",
        "SELECT * FROM litigation_cases",
        corporate_user,
        False
    ),
    (
        "UPDATE statement",
        "UPDATE contracts_register SET status = 'Closed'",
        gc_user,
        False
    ),
    (
        "DELETE statement",
        "DELETE FROM contracts_register",
        gc_user,
        False
    ),
    (
        "Multiple statements",
        "SELECT * FROM contracts_register; SELECT * FROM litigation_cases",
        gc_user,
        False
    ),
]

for name, query, user, should_pass in test_cases:
    try:
        validated_query = validate_sql_query(query, user)

        if should_pass:
            print(f"PASS: {name}")
            print(f"  Validated: {validated_query}")
        else:
            print(f"FAIL: {name} should have been rejected")

    except (ValueError, PermissionError):
        if should_pass:
            print(f"FAIL: {name} should have been accepted")
        else:
            print(f"PASS: {name} correctly rejected")

print("\nSQL validation tests completed.")