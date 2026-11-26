from qdrant_client import models

from backend.app.services.metadata_loader import get_document_metadata
from backend.app.services.vector_indexer import index_document
from backend.app.services.vector_store import get_qdrant_client, COLLECTION_NAME

client = get_qdrant_client()

try:
    metadata = get_document_metadata("VLH-COM-001")

    # Remove existing points for this document
    client.delete(
        collection_name=COLLECTION_NAME,
        points_selector=models.FilterSelector(
            filter=models.Filter(
                must=[
                    models.FieldCondition(
                        key="doc_id",
                        match=models.MatchValue(value="VLH-COM-001")
                    )
                ]
            )
        )
    )

    print("Old document chunks deleted.")

    # Index again using deterministic IDs
    indexed_count = index_document(metadata)

    print("Document:", metadata["source_document"])
    print("New chunks indexed:", indexed_count)

    collection_info = client.get_collection(COLLECTION_NAME)
    print("Total Qdrant points:", collection_info.points_count)

finally:
    client.close()