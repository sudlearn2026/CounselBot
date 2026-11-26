import json
from pathlib import Path


DATASET_ROOT = (
    Path(__file__).resolve().parents[3]
    / "CounselBot_Assignment"
    / "veridian_legal_dataset"
    / "veridian_legal_dataset"
)

MANIFEST_PATH = DATASET_ROOT / "manifest.json"


def load_manifest() -> list[dict]:
    with open(MANIFEST_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def get_document_metadata(doc_id: str) -> dict:
    manifest = load_manifest()

    for document in manifest:
        if document["doc_id"] == doc_id:
            return document

    raise ValueError(f"Document metadata not found: {doc_id}")