from backend.app.services.retrieval import hybrid_search
from backend.app.services.user_loader import get_user
from backend.app.services.access_control import can_access_document

# Queries targeting the four matter-specific documents
test_cases = [
    {
        "document": "VLH-MTR-017",
        "name": "Project Falcon",
        "query": "Project Falcon due diligence memo"
    },
    {
        "document": "VLH-MTR-031",
        "name": "Meridian Arbitration",
        "query": "Meridian arbitration strategy memo"
    },
    {
        "document": "VLH-MTR-023",
        "name": "Project Harbor",
        "query": "Project Harbor investigation interim report"
    },
    {
        "document": "VLH-MTR-044",
        "name": "NovaGen Patent Dispute",
        "query": "NovaGen patent dispute strategy note"
    }
]

usernames = [
    "adv.rao",
    "adv.khan",
    "comp.deshpande",
    "gc.sharma"
]

for username in usernames:
    user = get_user(username)

    print(f"\n{'=' * 55}")
    print("USER:", username)
    print("ROLE:", user["role"])
    print("MATTERS:", user["matters"])
    print("=" * 55)

    for test in test_cases:
        results = hybrid_search(
            query=test["query"],
            user=user,
            limit=20
        )

        returned_doc_ids = {
            result.payload["doc_id"]
            for result in results
        }

        # Independently validate every returned document
        for result in results:
            assert can_access_document(
                user,
                result.payload
            ), (
                f"SECURITY VIOLATION: {username} "
                f"retrieved {result.payload['doc_id']}"
            )

        expected_access = can_access_document(
            user,
            {
                "access_roles": (
                    ["corporate_counsel", "general_counsel"]
                    if test["document"] == "VLH-MTR-017"
                    else ["litigation_counsel", "general_counsel"]
                    if test["document"] in ["VLH-MTR-031", "VLH-MTR-044"]
                    else ["compliance_officer", "general_counsel"]
                ),
                "matter_id": test["document"].replace("VLH-MTR-", "MTR-")
            }
        )

        document_found = test["document"] in returned_doc_ids

        print(
            f"{test['name']}: "
            f"{'ALLOWED' if document_found else 'NOT RETURNED'}"
        )

        if expected_access:
            assert document_found, (
                f"Expected document {test['document']} "
                f"was not retrieved for {username}"
            )
        else:
            assert not document_found, (
                f"Unauthorized document {test['document']} "
                f"was retrieved for {username}"
            )

print("\nALL ETHICAL-WALL TESTS PASSED!")