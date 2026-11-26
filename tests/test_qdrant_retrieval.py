
from backend.app.services.vector_store import (
    get_qdrant_client,
    COLLECTION_NAME
)

client = get_qdrant_client()

try:
    results = client.scroll(
        collection_name=COLLECTION_NAME,
        limit=2,
        with_payload=True,
        with_vectors=False
    )

    points = results[0]

    print("Retrieved points:", len(points))

    for point in points:
        print("\n--- STORED DOCUMENT CHUNK ---")
        print("Point ID:", point.id)
        print("Document ID:", point.payload["doc_id"])
        print("Source:", point.payload["source_document"])
        print("Section:", point.payload["section_title"])
        print("Matter ID:", point.payload["matter_id"])
        print("Access roles:", point.payload["access_roles"])
        print("Content:", point.payload["content"][:200])

finally:
    client.close()
