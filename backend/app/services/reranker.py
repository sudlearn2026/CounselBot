from sentence_transformers import CrossEncoder

MODEL_NAME = "cross-encoder/ms-marco-MiniLM-L-6-v2"

reranker_model = CrossEncoder(MODEL_NAME)

def rerank_documents(
    query: str,
    documents: list,
    top_k: int = 5
) -> list:

    if not documents:
        return []

    pairs = [
        (query, document.payload["content"])
        for document in documents
    ]

    scores = reranker_model.predict(pairs)

    ranked_documents = sorted(
        zip(documents, scores),
        key=lambda item: float(item[1]),
        reverse=True
    )

    return [
        {
            "document": document,
            "rerank_score": float(score)
        }
        for document, score in ranked_documents[:top_k]
    ]