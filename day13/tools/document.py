from markitdown import MarkItDown, StreamInfo
from io import BytesIO
from pathlib import Path
from pydantic import Field


def binary_document_to_markdown(binary_data: bytes, file_type: str) -> str:
    """Converts binary document data to markdown-formatted text."""
    md = MarkItDown()
    file_obj = BytesIO(binary_data)
    stream_info = StreamInfo(extension=file_type)
    result = md.convert(file_obj, stream_info=stream_info)
    return result.text_content


def document_path_to_markdown(
    path: str = Field(description="Absolute path to a PDF or DOCX file"),
) -> str:
    """Convert a document file to markdown text.

    Reads a PDF or DOCX file from the given path and converts its content
    to markdown-formatted text using MarkItDown.

    When to use:
    - When you need to extract text content from a document file
    - When you want to convert document formatting to markdown

    When not to use:
    - For files that are not PDF or DOCX format
    - For very large files that may cause memory issues

    Examples:
    >>> document_path_to_markdown("/path/to/document.pdf")
    "# Document Title\\n\\nDocument content..."
    >>> document_path_to_markdown("/path/to/report.docx")
    "# Report\\n\\n## Section 1..."
    """
    file_path = Path(path)
    file_type = file_path.suffix
    binary_data = file_path.read_bytes()
    return binary_document_to_markdown(binary_data, file_type)
