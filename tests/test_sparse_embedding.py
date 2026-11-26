from backend.app.services.embedding_service import (
    generate_embedding,
    generate_sparse_embedding,
    get_embedding_dimension
)

text = """
No gift, hospitality, payment or other advantage
may be offered to a public official without prior
written approval.
"""

# Generate dense embedding
dense_vector = generate_embedding(text)

# Generate sparse embedding
sparse_vector = generate_sparse_embedding(text)

print("DENSE EMBEDDING")
print("Dimensions:", len(dense_vector))
print("Expected dimensions:", get_embedding_dimension())

print("\nSPARSE EMBEDDING")
print("Number of indices:", len(sparse_vector["indices"]))
print("Number of values:", len(sparse_vector["values"]))

print("\nBoth embeddings generated successfully!")