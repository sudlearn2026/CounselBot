import tiktoken


# Tokenizer used for chunk sizing
encoding = tiktoken.get_encoding("cl100k_base")


def count_tokens(text: str) -> int:
    return len(encoding.encode(text))


def split_into_child_chunks(
    text: str,
    chunk_size: int = 500,
    overlap: int = 60
) -> list[str]:

    tokens = encoding.encode(text)

    chunks = []
    start = 0

    while start < len(tokens):
        end = start + chunk_size

        chunk_tokens = tokens[start:end]
        chunk_text = encoding.decode(chunk_tokens)

        chunks.append(chunk_text)

        if end >= len(tokens):
            break

        start = end - overlap

    return chunks
def create_hierarchical_chunks(parent_sections: list[dict]) -> list[dict]:
    child_chunks = []

    for parent_index, parent in enumerate(parent_sections, start=1):

        chunks = split_into_child_chunks(
            parent["content"],
            chunk_size=500,
            overlap=60
        )

        for child_index, chunk in enumerate(chunks, start=1):
            child_chunks.append({
                "parent_id": f"parent_{parent_index}",
                "child_id": f"parent_{parent_index}_child_{child_index}",
                "section_title": parent["section_title"],
                "content": chunk,
                "token_count": count_tokens(chunk)
            })

    return child_chunks