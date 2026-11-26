from backend.app.services.chunking import encoding
from backend.app.services.chunking import (
    count_tokens,
    split_into_child_chunks
)

sample_text = """
Veridian Industries Limited has established an information
security policy. All employees must protect confidential
information and follow the company's security procedures.
Access to sensitive information must be restricted to
authorized personnel only.
""" * 30

chunks = split_into_child_chunks(
    sample_text,
    chunk_size=100,
    overlap=20
)

print("Original token count:", count_tokens(sample_text))
print("Number of child chunks:", len(chunks))

for index, chunk in enumerate(chunks, start=1):
    print(f"\n--- Child Chunk {index} ---")
    print("Tokens:", count_tokens(chunk))
    print(chunk[:200])
    print("\n--- CHUNK VALIDATION ---")

for index, chunk in enumerate(chunks, start=1):
    tokens = count_tokens(chunk)
    print(f"Chunk {index}: {tokens} tokens | Within limit: {tokens <= 100}")

print("\n--- OVERLAP VALIDATION ---")

for index in range(len(chunks) - 1):
    current_tokens = encoding.encode(chunks[index])
    next_tokens = encoding.encode(chunks[index + 1])

    overlap_count = 0

    for size in range(min(20, len(current_tokens), len(next_tokens)), 0, -1):
        if current_tokens[-size:] == next_tokens[:size]:
            overlap_count = size
            break

    print(f"Chunks {index + 1} and {index + 2}: {overlap_count} overlapping tokens")