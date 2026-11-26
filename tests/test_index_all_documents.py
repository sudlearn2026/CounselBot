from backend.app.services.metadata_loader import load_manifest
from backend.app.services.vector_indexer import index_document
from backend.app.services.vector_store import (
    get_qdrant_client,
    COLLECTION_NAME
)

client = get_qdrant_client()

try:
    manifest = load_manifest()

    total_chunks = 0

    for document in manifest:
        count = index_document(document)
        total_chunks += count

        print(
            f'Indexed: {document["source_document"]} '
            f'| Chunks: {count}'
        )

    collection_info = client.get_collection(COLLECTION_NAME)

    print("\n--- INDEXING SUMMARY ---")
    print("Documents processed:", len(manifest))
    print("Chunks processed:", total_chunks)
    print("Total Qdrant points:", collection_info.points_count)

finally:
    client.close()