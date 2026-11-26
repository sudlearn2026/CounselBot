from backend.app.services.ingestion import ingest_all_documents

all_chunks = ingest_all_documents()

print("\n========== INGESTION SUMMARY ==========")
print("Total child chunks generated:", len(all_chunks))

unique_documents = {
    chunk["doc_id"] for chunk in all_chunks
}

print("Total documents processed:", len(unique_documents))

print("\nSample document IDs:")
for doc_id in sorted(unique_documents):
    print(doc_id)