"""Rebuild the paper Chroma collection from its saved PDFs and metadata."""

import copy
import json
from pathlib import Path
import sys

import chromadb

BACKEND_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BACKEND_DIR / "src"))

from config import (  # noqa: E402
    BACKEND_DIR as CONFIG_BACKEND_DIR,
    CHROMA_DIR,
    EMBEDDING_MODEL,
    PROCESSED_PAPERS_PATH,
    RAW_PDF_DIR,
)
from database.repositories import save_status, store_chunks, verify_chunks  # noqa: E402
from ingestion.chunking import split_pages  # noqa: E402
from ingestion.embeddings import create_embeddings  # noqa: E402
from ingestion.metadata import chunk_metadata  # noqa: E402
from ingestion.processing import extract_pages  # noqa: E402

RESULTS_CACHE_PATH = CONFIG_BACKEND_DIR / "evaluation_results" / "retrieval_judgments_cache.json"


def _paper_metadata_from_collection(metadatas: list[dict | None]) -> dict[str, dict]:
    """Extract one bibliographic metadata record per indexed paper."""
    papers = {}
    paper_fields = (
        "paper_id",
        "title",
        "authors",
        "publication_year",
        "doi",
        "venue",
        "paper_url",
        "pdf_path",
    )
    for metadata in metadatas:
        metadata = metadata or {}
        paper_id = metadata.get("paper_id")
        if not paper_id:
            continue
        paper_id = str(paper_id)
        if paper_id in papers:
            continue

        authors = metadata.get("authors") or ""
        authors_json = metadata.get("authors_json")
        if authors_json:
            try:
                decoded_authors = json.loads(authors_json)
                if isinstance(decoded_authors, list):
                    authors = decoded_authors
            except (TypeError, json.JSONDecodeError):
                pass
        if isinstance(authors, str):
            authors = [author.strip() for author in authors.split(",") if author.strip()]

        paper = {field: metadata.get(field) for field in paper_fields}
        paper["paper_id"] = paper_id
        paper["title"] = str(paper.get("title") or "Untitled paper")
        paper["authors"] = authors
        papers[paper_id] = paper
    return papers


def _path_key(path: str | Path) -> str:
    return str(Path(path).resolve(strict=False)).casefold()


def _match_local_pdfs(papers: dict[str, dict], pdf_paths: list[Path]) -> tuple[dict[str, Path], list[Path]]:
    """Match local files by saved path first, then by their OpenAlex work-ID stem."""
    by_saved_path = {}
    by_work_id = {}
    for paper_id, paper in papers.items():
        saved_path = paper.get("pdf_path")
        if saved_path:
            by_saved_path[_path_key(saved_path)] = paper_id
        by_work_id.setdefault(paper_id.rstrip("/").rsplit("/", 1)[-1], paper_id)

    matched: dict[str, Path] = {}
    unmatched = []
    for pdf_path in pdf_paths:
        paper_id = by_saved_path.get(_path_key(pdf_path))
        if paper_id is None:
            paper_id = by_work_id.get(pdf_path.stem)
        if paper_id is None:
            unmatched.append(pdf_path)
            continue
        if paper_id in matched:
            raise RuntimeError(
                f"More than one local PDF matched paper {paper_id}: "
                f"{matched[paper_id]} and {pdf_path}"
            )
        matched[paper_id] = pdf_path
    return matched, unmatched


def _rebuild_paper(collection, paper: dict, pdf_path: Path) -> int:
    pages = extract_pages(pdf_path)
    if not pages:
        raise RuntimeError("PDF produced no extractable body text after back-matter filtering")
    chunks = split_pages(pages, title=paper["title"])
    if not chunks:
        raise RuntimeError("PDF produced no text chunks")

    texts = [chunk["text"] for chunk in chunks]
    embeddings = create_embeddings(texts, EMBEDDING_MODEL)
    ids = [f"{paper['paper_id']}::chunk::{index}" for index in range(len(chunks))]
    metadatas = [
        chunk_metadata(paper, chunk["page_number"], index, str(pdf_path))
        for index, chunk in enumerate(chunks)
    ]
    store_chunks(collection, ids, texts, embeddings, metadatas)
    if not verify_chunks(collection, paper["paper_id"], len(chunks)):
        raise RuntimeError("ChromaDB verification failed after upsert")
    return len(chunks)


def rebuild_chroma() -> dict[str, int]:
    """Replace all indexed chunks using saved metadata and existing local PDFs."""
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    current_collection = client.get_collection("research_papers")
    saved_collection_metadata = current_collection.metadata
    saved_collection_schema = copy.deepcopy(current_collection.schema)
    stored = current_collection.get(include=["metadatas"])
    papers = _paper_metadata_from_collection(stored.get("metadatas") or [])
    if not papers:
        raise RuntimeError("The existing Chroma collection contains no paper metadata to rebuild from.")

    pdf_paths = sorted(RAW_PDF_DIR.glob("*.pdf"))
    matched_pdfs, unmatched_pdfs = _match_local_pdfs(papers, pdf_paths)
    missing_paper_ids = sorted(set(papers) - set(matched_pdfs))
    if missing_paper_ids:
        preview = ", ".join(missing_paper_ids[:10])
        raise RuntimeError(
            "Rebuild stopped before changing Chroma: no matching local PDF was found "
            f"for {len(missing_paper_ids)} indexed paper(s): {preview}"
        )
    if not matched_pdfs:
        raise RuntimeError(f"No matching local PDFs found in {RAW_PDF_DIR}")

    collection_name = current_collection.name
    client.delete_collection(collection_name)
    collection = client.create_collection(
        name=collection_name,
        schema=saved_collection_schema,
        metadata=saved_collection_metadata,
    )

    # The old chunk IDs may refer to different text after filtering/title prefixing.
    if RESULTS_CACHE_PATH.is_file():
        RESULTS_CACHE_PATH.unlink()
    save_status(PROCESSED_PAPERS_PATH, {})

    summary = {"papers": len(matched_pdfs), "ingested": 0, "failed": 0, "chunks": 0}
    status = {}
    for paper_id, pdf_path in sorted(matched_pdfs.items()):
        paper = papers[paper_id]
        try:
            chunk_count = _rebuild_paper(collection, paper, pdf_path)
            status[paper_id] = {
                "status": "success",
                "title": paper["title"],
                "chunk_count": chunk_count,
            }
            summary["ingested"] += 1
            summary["chunks"] += chunk_count
        except Exception as error:
            status[paper_id] = {
                "status": "failed",
                "title": paper["title"],
                "error": str(error),
            }
            summary["failed"] += 1
            print(f"Failed {paper_id} ({paper['title']}): {error}")
        save_status(PROCESSED_PAPERS_PATH, status)

    print("\nChroma rebuild summary")
    print(f"Indexed papers found: {summary['papers']}")
    print(f"Papers successfully rebuilt: {summary['ingested']}")
    print(f"Papers that failed: {summary['failed']}")
    print(f"Chunks written: {summary['chunks']}")
    if unmatched_pdfs:
        print(f"Unmatched local PDFs skipped: {len(unmatched_pdfs)}")
    return summary


if __name__ == "__main__":
    rebuild_chroma()
