"""Small Qdrant Cloud REST client using the existing requests dependency."""

from __future__ import annotations

import uuid
from typing import Any
from urllib.parse import quote

import requests

from config import (
    QDRANT_API_KEY,
    QDRANT_COLLECTION,
    QDRANT_EMBEDDING_MODEL,
    QDRANT_URL,
    SPARSE_MODEL,
)

_POINT_NAMESPACE = uuid.UUID("c101ea9e-5034-5d05-b8f7-18a36a58dfbf")


def point_id(chunk_id: str) -> str:
    """Convert stable paper chunk IDs into Qdrant-compatible UUIDs."""
    return str(uuid.uuid5(_POINT_NAMESPACE, chunk_id))


def collection_path(suffix: str = "") -> str:
    if not QDRANT_URL or not QDRANT_API_KEY:
        raise RuntimeError("Set QDRANT_URL and QDRANT_API_KEY in backend/.env.")
    return f"/collections/{quote(QDRANT_COLLECTION, safe='')}{suffix}"


def qdrant_request(method: str, path: str, **kwargs: Any) -> dict[str, Any]:
    """Send one authenticated request to Qdrant Cloud and return its result."""
    try:
        response = requests.request(
            method,
            f"{QDRANT_URL}{path}",
            headers={"api-key": QDRANT_API_KEY},
            timeout=60,
            **kwargs,
        )
    except requests.RequestException as error:
        raise RuntimeError(f"Could not connect to Qdrant Cloud: {error}") from error
    if not response.ok:
        raise RuntimeError(
            f"Qdrant Cloud returned HTTP {response.status_code}: {response.text[:1000]}"
        )
    try:
        payload = response.json()
    except ValueError as error:
        raise RuntimeError("Qdrant Cloud returned an invalid JSON response.") from error
    if payload.get("status") != "ok":
        raise RuntimeError(f"Qdrant Cloud returned an unexpected response: {payload}")
    result = payload.get("result")
    return result if isinstance(result, dict) else {}


def upsert_chunks(chunks: list[dict[str, Any]]) -> None:
    """Store chunks and have Qdrant Cloud generate their BM25 sparse vectors."""
    if not chunks:
        return
    points = []
    for chunk in chunks:
        chunk_id = str(chunk["id"])
        text = str(chunk["text"])
        points.append({
            "id": point_id(chunk_id),
            "vector": {
                "dense": {"text": text, "model": QDRANT_EMBEDDING_MODEL},
                "sparse": {"text": text, "model": SPARSE_MODEL},
            },
            "payload": {
                **chunk.get("metadata", {}),
                "chunk_id": chunk_id,
                "text": text,
            },
        })
    qdrant_request(
        "PUT",
        collection_path("/points"),
        params={"wait": "true"},
        json={"points": points},
    )


def paper_is_indexed(paper_id: str) -> bool:
    """Check whether Qdrant already contains at least one chunk for a paper."""
    result = qdrant_request(
        "POST",
        collection_path("/points/scroll"),
        json={
            "filter": {"must": [{"key": "paper_id", "match": {"value": paper_id}}]},
            "limit": 1,
            "with_payload": False,
            "with_vector": False,
        },
    )
    return bool(result.get("points"))
