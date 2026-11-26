
from pathlib import Path

from backend.app.services.metadata_loader import (
    DATASET_ROOT,
    load_manifest
)
from backend.app.services.document_loader import load_document
from backend.app.services.section_extractor import extract_parent_sections
from backend.app.services.chunking import create_hierarchical_chunks


def process_document(document_metadata: dict) -> list[dict]:
    """
    Load a document, extract its sections,
    create child chunks, and attach access metadata.
    """

    file_path = DATASET_ROOT / document_metadata["path"]

    if not file_path.exists():
        raise FileNotFoundError(f"Document not found: {file_path}")

    # Load document content
    if file_path.suffix.lower() == ".md":
        markdown_text = file_path.read_text(encoding="utf-8")
    else:
        markdown_text = load_document(str(file_path))

    # Extract parent sections
    parent_sections = extract_parent_sections(markdown_text)

    # Generate child chunks
    child_chunks = create_hierarchical_chunks(parent_sections)

    # Attach document metadata to every chunk
    for index, chunk in enumerate(child_chunks, start=1):
        chunk["doc_id"] = document_metadata["doc_id"]
        chunk["source_document"] = document_metadata["source_document"]
        chunk["collection"] = document_metadata["collection"]
        chunk["access_roles"] = document_metadata["access_roles"]
        chunk["matter_id"] = document_metadata["matter_id"]
        chunk["format"] = document_metadata["format"]

        # Make IDs unique across different documents
        chunk["parent_id"] = (
            f'{document_metadata["doc_id"]}_{chunk["parent_id"]}'
        )
        chunk["child_id"] = (
            f'{document_metadata["doc_id"]}_child_{index}'
        )

    return child_chunks


def ingest_all_documents() -> list[dict]:
    """Process all documents listed in the manifest."""

    manifest = load_manifest()
    all_chunks = []

    for document_metadata in manifest:
        chunks = process_document(document_metadata)
        all_chunks.extend(chunks)

        print(
            f'Processed: {document_metadata["source_document"]} '
            f'| Chunks: {len(chunks)}'
        )

    return all_chunks
