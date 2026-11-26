
from backend.app.services.sql_retrieval import retrieve_sql_records
from backend.app.services.user_loader import get_user

test_users = [
    ("gc.sharma", "*"),
    ("adv.rao", "MTR-017"),
    ("adv.khan", "MTR-031,MTR-044"),
    ("comp.deshpande", "MTR-023"),
    ("comp.bose", "NONE")
]

for username, expected in test_users:
    user = get_user(username)

    print(f"\n{'=' * 50}")
    print("USER:", username)

    for table in ["contracts_register", "litigation_cases"]:
        records = retrieve_sql_records(
            table_name=table,
            user=user,
            limit=100
        )

        matter_ids = sorted({
            record["matter_id"]
            for record in records
        })

        print(f"\nTable: {table}")
        print("Records:", len(records))
        print("Matter IDs:", matter_ids)

        if "*" not in user["matters"]:
            allowed = {"NONE"} | set(user["matters"])

            assert all(
                record["matter_id"] in allowed
                for record in records
            ), f"Unauthorized access for {username}"

print("\nALL USER SQL ACCESS TESTS PASSED!")
