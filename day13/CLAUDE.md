# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Setup
uv venv
uv pip install -e .

# Run the MCP server
uv run main.py

# Run all tests
uv run pytest

# Run a single test file
uv run pytest tests/test_document.py

# Run a specific test
uv run pytest tests/test_document.py::TestBinaryDocumentToMarkdown::test_binary_document_to_markdown_with_docx
```

## Architecture

This is an MCP (Model Context Protocol) server that exposes document-processing tools to AI assistants using the FastMCP framework.

**Entry point:** `main.py` creates a FastMCP server instance and registers tools.

**Tool modules:** Located in `tools/` directory. Each tool is a Python function that gets registered with `mcp.tool()(function_name)`.

**Current tools:**
- `tools/math.py` - Arithmetic operations (`add`)
- `tools/document.py` - Document conversion (`binary_document_to_markdown` using MarkItDown library)

## Defining MCP Tools

Tools are Python functions registered with the MCP server:

```python
mcp.tool()(my_function)
```

**Tool docstrings must include:**
1. One-line summary
2. Detailed explanation of functionality
3. When to use (and not use) the tool
4. Usage examples with expected input/output

**Use `pydantic.Field` for parameter descriptions:**

```python
from pydantic import Field

def my_tool(
    param1: str = Field(description="Detailed description of this parameter"),
    param2: int = Field(description="Explain what this parameter does")
) -> ReturnType:
    """Comprehensive docstring here"""
    # Implementation
```

## Testing

Tests are in `tests/` using pytest. Test fixtures (sample documents) are in `tests/fixtures/`.
