from backend.app.services.document_loader import load_document
from backend.app.services.section_extractor import extract_parent_sections
from backend.app.services.chunking import create_hierarchical_chunks

pdf_path = (
    r"CounselBot_Assignment\veridian_legal_dataset"
    r"\veridian_legal_dataset\documents\compliance"
    r"\Anti_Bribery_and_Corruption_Policy.pdf"
)

# Extract document
markdown_content = load_document(pdf_path)

# Extract parent sections
parent_sections = extract_parent_sections(markdown_content)

# Generate child chunks
child_chunks = create_hierarchical_chunks(parent_sections)

print("Total parent sections:", len(parent_sections))
print("Total child chunks:", len(child_chunks))

for child in child_chunks:
    print("\n----------------------------")
    print("Parent ID:", child["parent_id"])
    print("Child ID:", child["child_id"])
    print("Section:", child["section_title"])
    print("Token count:", child["token_count"])
    print("Content:", child["content"][:200])