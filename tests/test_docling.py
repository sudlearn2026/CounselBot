from backend.app.services.document_loader import load_document
from backend.app.services.section_extractor import extract_parent_sections

pdf_path = (
    r"CounselBot_Assignment\veridian_legal_dataset"
    r"\veridian_legal_dataset\documents\compliance"
    r"\Anti_Bribery_and_Corruption_Policy.pdf"
)

# Step 1: Extract document content
markdown_content = load_document(pdf_path)

# Step 2: Extract parent sections
parent_sections = extract_parent_sections(markdown_content)

# Step 3: Display results
print("Total parent sections:", len(parent_sections))

for index, section in enumerate(parent_sections, start=1):
    print(f"\n--- Parent Section {index} ---")
    print("Title:", section["section_title"])
    print("Content preview:", section["content"][:300])