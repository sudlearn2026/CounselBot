
from uuid import uuid5, NAMESPACE_URL

from qdrant_client import models

from backend.app.services.ingestion import process_document
from backend.app.services.embedding_service import (
    generate_embedding,
    generate_sparse_embedding
)
from backend.app.services.vector_store import (
    get_qdrant_client,
    COLLECTION_NAME
)


def index_document(document_metadata: dict) -> int:
    """Process a document and store its chunks in Qdrant."""

    client = get_qdrant_client()

    # Generate hierarchical chunks
    chunks = process_document(document_metadata)

    points = []

    for chunk in chunks:
        # Generate dense embedding
        dense_vector = generate_embedding(chunk["content"])
        sparse_vector = generate_sparse_embedding(chunk["content"])

        # Prepare metadata payload
        payload = {
            "doc_id": chunk["doc_id"],
            "source_document": chunk["source_document"],
            "collection": chunk["collection"],
            "parent_id": chunk["parent_id"],
            "child_id": chunk["child_id"],
            "section_title": chunk["section_title"],
            "content": chunk["content"],
            "token_count": chunk["token_count"],
            "access_roles": chunk["access_roles"],
            "matter_id": chunk["matter_id"],
            "format": chunk["format"]
        }

        points.append(
        models.PointStruct(
    id=str(uuid5(NAMESPACE_URL, f'{chunk["doc_id"]}:{chunk["child_id"]}')),
    vector={
        "dense": dense_vector,
        "sparse": models.SparseVector(
            indices=sparse_vector["indices"],
            values=sparse_vector["values"]
        )
    },
    payload=payload
)
        )

    # Insert points into Qdrant
    if points:
        client.upsert(
            collection_name=COLLECTION_NAME,
            points=points
        )

    return len(points)
