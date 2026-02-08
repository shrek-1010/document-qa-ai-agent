import pymupdf4llm


def extract_markdown(pdf_path: str) -> str:
    """
    Extract markdown text from a single PDF file.
    """
    markdown_text = pymupdf4llm.to_markdown(pdf_path)
    return markdown_text