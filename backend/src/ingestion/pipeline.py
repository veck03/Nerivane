"""Discover papers and ingest PDF text into Qdrant without local PDF files."""

from database.qdrant import paper_is_indexed, upsert_chunks
from ingestion.chunking import split_pages
from ingestion.discovery import search_papers
from ingestion.downloader import download_pdf
from ingestion.metadata import chunk_metadata
from ingestion.processing import extract_pages


def run_pipeline(query: str, limit: int, mail_to: str | None = None) -> dict[str, int]:
    """Fetch PDFs in memory, chunk them, and upsert them to Qdrant Cloud."""
    papers = search_papers(query, limit, mail_to)
    summary = {
        "discovered": len(papers),
        "skipped": 0,
        "no_pdf": 0,
        "fetched": 0,
        "ingested": 0,
        "failed": 0,
        "chunks": 0,
    }

    for paper in papers:
        paper_id = paper["paper_id"]
        try:
            if paper_is_indexed(paper_id):
                summary["skipped"] += 1
                continue

            pdf_bytes, download_error = download_pdf(paper, mail_to)
            if pdf_bytes is None:
                summary["no_pdf"] += 1
                print(f"Skipped {paper_id} ({paper['title']}): {download_error}")
                continue
            summary["fetched"] += 1

            pages = extract_pages(pdf_bytes)
            del pdf_bytes
            if not pages:
                raise RuntimeError("PDF contained no extractable text")
            chunks = split_pages(pages, title=paper["title"])
            if not chunks:
                raise RuntimeError("PDF produced no text chunks")

            qdrant_chunks = [
                {
                    "id": f"{paper_id}::chunk::{index}",
                    "text": chunk["text"],
                    "metadata": chunk_metadata(paper, chunk["page_number"], index),
                }
                for index, chunk in enumerate(chunks)
            ]
            upsert_chunks(qdrant_chunks)
            if not paper_is_indexed(paper_id):
                raise RuntimeError("Qdrant verification failed after upsert")
            summary["ingested"] += 1
            summary["chunks"] += len(chunks)
        except Exception as error:
            summary["failed"] += 1
            print(f"Failed {paper_id} ({paper['title']}): {error}")

    print("\nIngestion summary")
    print(f"Papers discovered: {summary['discovered']}")
    print(f"Skipped as already indexed: {summary['skipped']}")
    print(f"Papers without accessible PDFs: {summary['no_pdf']}")
    print(f"PDFs fetched into memory (not saved): {summary['fetched']}")
    print(f"Papers successfully indexed: {summary['ingested']}")
    print(f"Papers that failed: {summary['failed']}")
    print(f"Total chunks inserted: {summary['chunks']}")
    return summary
