"""Hybrid dense and BM25 retrieval through Qdrant Cloud Inference."""

from typing import Any

from config import QDRANT_EMBEDDING_MODEL, SPARSE_MODEL
from database.qdrant import collection_path, qdrant_request


def retrieve_paper_chunks(query: str, limit: int = 5) -> list[dict[str, Any]]:
    """Find relevant paper chunks with Qdrant's hosted MiniLM and BM25 models."""
    if not query.strip():
        raise ValueError("Enter a query for paper retrieval.")
    if limit < 1:
        raise ValueError("limit must be at least 1")

    candidate_limit = min(100, max(limit * 4, 20))
    result = qdrant_request(
        "POST",
        collection_path("/points/query"),
        json={
            "prefetch": [
                {
                    "query": {"text": query, "model": QDRANT_EMBEDDING_MODEL},
                    "using": "dense",
                    "limit": candidate_limit,
                },
                {
                    "query": {"text": query, "model": SPARSE_MODEL},
                    "using": "sparse",
                    "limit": candidate_limit,
                },
            ],
            "query": {"fusion": "rrf"},
            "limit": limit,
            "with_payload": True,
        },
    )

    chunks = []
    for rank, point in enumerate(result.get("points", []), start=1):
        payload = point.get("payload") or {}
        metadata = {
            key: value for key, value in payload.items()
            if key not in {"text", "chunk_id", "pdf_path"}
        }
        chunks.append({
            "chunk_id": payload.get("chunk_id", str(point.get("id", ""))),
            "text": payload.get("text", ""),
            "metadata": metadata,
            "hybrid_score": round(float(point.get("score", 0)), 6),
            "hybrid_rank": rank,
            "matched_by": ["dense", "keyword"],
        })
    return chunks
