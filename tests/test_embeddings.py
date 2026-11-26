
from backend.app.services.embedding_service import (
    generate_embedding,
    get_embedding_dimension
)

sample_text = (
    "The company shall comply with all applicable "
    "anti-bribery and corruption laws."
)

embedding = generate_embedding(sample_text)

print("Embedding model loaded successfully!")
print("Vector dimensions:", get_embedding_dimension())
print("Generated vector length:", len(embedding))
print("First 5 values:", embedding[:5])
