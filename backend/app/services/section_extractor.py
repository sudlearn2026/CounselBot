import re


def extract_parent_sections(markdown_text: str) -> list[dict]:
    """
    Split Markdown content into parent sections using headings.
    """

    lines = markdown_text.splitlines()

    sections = []
    current_heading = "Document Introduction"
    current_content = []

    for line in lines:
        heading_match = re.match(r"^(#{1,6})\s+(.+)", line)

        if heading_match:
            if current_content:
                sections.append({
                    "section_title": current_heading,
                    "content": "\n".join(current_content).strip()
                })

            current_heading = heading_match.group(2).strip()
            current_content = [line]

        else:
            current_content.append(line)

    if current_content:
        sections.append({
            "section_title": current_heading,
            "content": "\n".join(current_content).strip()
        })

    return sections