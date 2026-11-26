from backend.app.services.metadata_loader import (
    load_manifest,
    get_document_metadata
)

# Load all document metadata
documents = load_manifest()

print("Total documents in manifest:", len(documents))

# Retrieve our sample compliance document
metadata = get_document_metadata("VLH-COM-001")

print("\n--- DOCUMENT METADATA ---")
print("Document ID:", metadata["doc_id"])
print("Source:", metadata["source_document"])
print("Collection:", metadata["collection"])
print("Access roles:", metadata["access_roles"])
print("Matter ID:", metadata["matter_id"])
print("Format:", metadata["format"])