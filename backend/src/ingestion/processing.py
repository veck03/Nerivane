"""Extract page text from in-memory PDF bytes with PyMuPDF."""

from pathlib import Path
import re

import fitz

_BACK_MATTER_HEADING_RE = re.compile(
    r"(?im)^[ \t]*(?:\d+(?:\.\d+)*[.)]?[ \t]+)?"
    r"(?:acknowledg(?:e)?ments?|references|bibliography)[ \t]*:?[ \t]*$"
)


def filter_back_matter(pages: list[dict[str, int | str]]) -> list[dict[str, int | str]]:
    """Trim acknowledgments/references from the latter part of extracted text."""
    if not pages:
        return []

    search_from = int(len(pages) * 0.55)
    kept_pages = []
    for index, page in enumerate(pages):
        text = str(page.get("text") or "")
        match = _BACK_MATTER_HEADING_RE.search(text) if index >= search_from else None
        if match:
            preceding_text = text[:match.start()].rstrip()
            if preceding_text:
                kept_pages.append({**page, "text": preceding_text})
            break
        kept_pages.append(page)
    return kept_pages


def extract_pages(pdf_source: bytes | Path) -> list[dict[str, int | str]]:
    """Read nonempty PDF pages and remove back matter before chunking."""
    pages = []
    document = (
        fitz.open(stream=pdf_source, filetype="pdf")
        if isinstance(pdf_source, bytes)
        else fitz.open(pdf_source)
    )
    with document:
        for page_number, page in enumerate(document, start=1):
            text = page.get_text("text").strip()
            if text:
                pages.append({"page_number": page_number, "text": text})
    return filter_back_matter(pages)
