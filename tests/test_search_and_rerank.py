from backend.app.services.retrieval import search_and_rerank
from backend.app.services.user_loader import get_user

query = "What approvals are required before offering gifts to public officials?"

user = get_user("comp.deshpande")

results = search_and_rerank(
    query=query,
    user=user,
    retrieval_limit=20,
    final_limit=5
)

print("\nFINAL RERANKED RESULTS")

for index, item in enumerate(results, start=1):
    document = item["document"]

    print(f"\nRank: {index}")
    print("Document:", document.payload["source_document"])
    print("Section:", document.payload["section_title"])
    print("Matter:", document.payload["matter_id"])
    print("Rerank score:", round(item["rerank_score"], 4))
    print("Content:", document.payload["content"][:250])

print("\nTotal final results:", len(results))