from docling.document_converter import DocumentConverter


def load_document(file_path: str):
    converter = DocumentConverter()

    result = converter.convert(file_path)

    return result.document.export_to_markdown()