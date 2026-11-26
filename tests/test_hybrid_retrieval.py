from backend.app.services.retrieval import hybrid_search
from backend.app.services.user_loader import get_user

query = "What approvals are required before offering gifts to public officials?"

# Test 1: Compliance officer
user = get_user("comp.deshpande")

results = hybrid_search(
    query=query,
    user=user,
    limit=5
)

print("\nCOMPLIANCE OFFICER RESULTS")
print("Number of results:", len(results))

for result in results:
    print("\nDocument:", result.payload["source_document"])
    print("Section:", result.payload["section_title"])
    print("Matter:", result.payload["matter_id"])
    print("Score:", result.score)
    print("Content:", result.payload["content"][:200])


# Test 2: Paralegal
user = get_user("para.sneha")

results = hybrid_search(
    query=query,
    user=user,
    limit=5
)

print("\nPARALEGAL RESULTS")
print("Number of results:", len(results))

for result in results:
    print("\nDocument:", result.payload["source_document"])
    print("Access roles:", result.payload["access_roles"])
    print("Matter:", result.payload["matter_id"])