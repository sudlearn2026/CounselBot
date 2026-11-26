from backend.app.services.vector_store import (
    get_qdrant_client,
    create_collection,
    COLLECTION_NAME
)

from backend.app.services.metadata_loader import get_document_metadata
from backend.app.services.vector_indexer import index_document

client = get_qdrant_client()

try:
    # Recreate the Qdrant collection
    create_collection()

    # Index the Anti-Bribery policy
    metadata = get_document_metadata("VLH-COM-001")
    indexed_count = index_document(metadata)

    print("\nDocument:", metadata["source_document"])
    print("Chunks indexed:", indexed_count)

    collection_info = client.get_collection(COLLECTION_NAME)
    print("Total Qdrant points:", collection_info.points_count)

finally:
    client.close()