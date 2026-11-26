from backend.app.services.vector_store import (
    get_qdrant_client,
    COLLECTION_NAME
)

client = get_qdrant_client()

try:
    results = client.scroll(
        collection_name=COLLECTION_NAME,
        limit=1,
        with_payload=True,
        with_vectors=True
    )

    points = results[0]

    for point in points:
        print("Document ID:", point.payload["doc_id"])

        print("\nStored vector names:")
        print(list(point.vector.keys()))

        print("\nDense vector dimensions:")
        print(len(point.vector["dense"]))

        print("\nSparse vector indices:")
        print(len(point.vector["sparse"].indices))

        print("\nSparse vector values:")
        print(len(point.vector["sparse"].values))

finally:
    client.close()