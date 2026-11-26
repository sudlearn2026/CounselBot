
from backend.app.services.metadata_loader import get_document_metadata
from backend.app.services.ingestion import process_document

# Test with one known PDF
metadata = get_document_metadata("VLH-COM-001")

chunks = process_document(metadata)

print("Document:", metadata["source_document"])
print("Total child chunks:", len(chunks))

print("\n--- FIRST CHILD CHUNK ---")

first_chunk = chunks[0]

print("Document ID:", first_chunk["doc_id"])
print("Parent ID:", first_chunk["parent_id"])
print("Child ID:", first_chunk["child_id"])
print("Section:", first_chunk["section_title"])
print("Matter ID:", first_chunk["matter_id"])
print("Access roles:", first_chunk["access_roles"])
print("Token count:", first_chunk["token_count"])
print("\nContent preview:")
print(first_chunk["content"][:500])
