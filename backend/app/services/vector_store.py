
from pathlib import Path
from qdrant_client import QdrantClient, models

QDRANT_PATH = Path(__file__).resolve().parents[3] / "data" / "qdrant"
QDRANT_PATH.mkdir(parents=True, exist_ok=True)

client = QdrantClient(path=str(QDRANT_PATH))

COLLECTION_NAME = "counselbot_documents"
DENSE_VECTOR_SIZE = 384


def get_qdrant_client():
    return client


def create_collection():
    if client.collection_exists(COLLECTION_NAME):
        client.delete_collection(COLLECTION_NAME)
        print("Existing collection deleted.")

    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config={
            "dense": models.VectorParams(
                size=DENSE_VECTOR_SIZE,
                distance=models.Distance.COSINE
            )
        },
        sparse_vectors_config={
            "sparse": models.SparseVectorParams()
        }
    )

    print(f"Hybrid collection created: {COLLECTION_NAME}")