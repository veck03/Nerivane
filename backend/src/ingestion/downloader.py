"""Fetch OpenAlex PDF bytes in memory without saving local copies."""

from urllib.parse import urlparse

import requests

def download_pdf(paper: dict, mail_to: str | None = None) -> tuple[bytes | None, str | None]:
    """Fetch one valid PDF into memory; never write it to disk."""
    urls = paper.get("pdf_urls", [])
    if not urls:
        return None, "OpenAlex did not provide a PDF URL"
    errors = []
    for url in urls:
        try:
            response = requests.get(url, timeout=60, headers={"User-Agent": "OceanRAG/1.0 (research ingestion)"}) #may change useragent later
            response.raise_for_status()
            content_type = response.headers.get("Content-Type", "").lower()
            if "pdf" not in content_type and not response.content.startswith(b"%PDF"):
                errors.append(f"{urlparse(url).netloc} did not return a PDF")
                continue
            if not response.content.startswith(b"%PDF"):
                errors.append(f"{urlparse(url).netloc} returned an invalid PDF")
                continue
            return response.content, None
        except requests.RequestException as error:
            errors.append(f"{urlparse(url).netloc}: {error}")
    return None, "Could not download an OpenAlex PDF URL: " + "; ".join(errors)
