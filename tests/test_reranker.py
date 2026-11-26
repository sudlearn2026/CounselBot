from backend.app.services.retrieval import hybrid_search
from backend.app.services.reranker import rerank_documents
from backend.app.services.user_loader import get_user

query = "What approvals are required before offering gifts to public officials?"

user = get_user("comp.deshpande")

# Step 1: Retrieve candidates using hybrid search
documents = hybrid_search(
    query=query,
    user=user,
    limit=20
)

print("Hybrid search results:", len(documents))

# Step 2: Rerank the retrieved documents
ranked_documents = rerank_documents(
    query=query,
    documents=documents,
    top_k=5
)

print("\nRERANKED RESULTS")

for index, item in enumerate(ranked_documents, start=1):
    document = item["document"]

    print(f"\nRank: {index}")
    print("Document:", document.payload["source_document"])
    print("Section:", document.payload["section_title"])
    print("Rerank score:", item["rerank_score"])
    print("Content:", document.payload["content"][:200])