from backend.app.services.embedding_service import (
    generate_embedding,
    generate_sparse_embedding
)
from qdrant_client import models

from backend.app.services.reranker import rerank_documents

from backend.app.services.vector_store import (
    get_qdrant_client,
    COLLECTION_NAME
)

def generate_query_vectors(query: str) -> dict:
    dense_vector = generate_embedding(query)
    sparse_vector = generate_sparse_embedding(query)

    return {
        "dense": dense_vector,
        "sparse": sparse_vector
    }

def hybrid_search(
    query: str,
    user: dict,
    limit: int = 5
) -> list:

    client = get_qdrant_client()

    query_vectors = generate_query_vectors(query)

    # Enforce role-based access
    access_filter = models.Filter(
        must=[
            models.FieldCondition(
                key="access_roles",
                match=models.MatchValue(value=user["role"])
            )
        ]
    )

    # Enforce matter-based access
    if "*" not in user["matters"]:
        access_filter.should = [
            models.FieldCondition(
                key="matter_id",
                match=models.MatchValue(value="NONE")
            ),
            models.FieldCondition(
                key="matter_id",
                match=models.MatchAny(any=user["matters"])
            )
        ]

    results = client.query_points(
        collection_name=COLLECTION_NAME,
        prefetch=[
            models.Prefetch(
                query=query_vectors["dense"],
                using="dense",
                limit=20,
                filter=access_filter
            ),
            models.Prefetch(
                query=models.SparseVector(
                    indices=query_vectors["sparse"]["indices"],
                    values=query_vectors["sparse"]["values"]
                ),
                using="sparse",
                limit=20,
                filter=access_filter
            )
        ],
        query=models.FusionQuery(
            fusion=models.Fusion.RRF
        ),
        limit=limit,
        with_payload=True
    )

    return results.points
def search_and_rerank(
    query: str,
    user: dict,
    retrieval_limit: int = 20,
    final_limit: int = 5
) -> list:

    # Retrieve candidates using hybrid search
    documents = hybrid_search(
        query=query,
        user=user,
        limit=retrieval_limit
    )

    # Rerank candidates using cross-encoder
    ranked_documents = rerank_documents(
        query=query,
        documents=documents,
        top_k=final_limit
    )

    return ranked_documents