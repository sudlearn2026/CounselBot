
from backend.app.services.retrieval import search_and_rerank
from backend.app.services.answer_generator import generate_answer
from backend.app.services.user_loader import get_user


query = "What approvals are required before offering gifts to public officials?"

user = get_user("comp.deshpande")

# Retrieve and rerank authorized documents
documents = search_and_rerank(
    query=query,
    user=user,
    retrieval_limit=20,
    final_limit=5
)

# Generate answer using Groq
result = generate_answer(
    query=query,
    documents=documents
)

print("\nCOUNSELBOT ANSWER")
print("=" * 60)
print(result["answer"])

print("\nSOURCES")
print("=" * 60)

for source in result["sources"]:
    print(
        f'{source["source_id"]}. '
        f'{source["document"]} | '
        f'{source["section"]} | '
        f'Matter: {source["matter_id"]}'
    )
