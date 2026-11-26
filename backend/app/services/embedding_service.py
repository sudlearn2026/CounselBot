
from sentence_transformers import SentenceTransformer
from fastembed import SparseTextEmbedding

MODEL_NAME = "BAAI/bge-small-en-v1.5"
SPARSE_MODEL_NAME = "Qdrant/bm25"

sparse_model = SparseTextEmbedding(
    model_name=SPARSE_MODEL_NAME
)

# Load the embedding model
model = SentenceTransformer(MODEL_NAME)


def generate_embedding(text: str) -> list[float]:
    """Generate a dense embedding for a text."""
    embedding = model.encode(
        text,
        normalize_embeddings=True
    )
    return embedding.tolist()


def get_embedding_dimension() -> int:
    return model.get_embedding_dimension()
def generate_sparse_embedding(text: str) -> dict:
    embedding = list(sparse_model.embed([text]))[0]

    return {
        "indices": embedding.indices.tolist(),
        "values": embedding.values.tolist()
    }