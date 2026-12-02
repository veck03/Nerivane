"""Copy existing local Chroma chunks into a configured Qdrant Cloud collection."""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

import chromadb

BACKEND_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BACKEND_DIR / "src"))

from src.config import QDRANT_EMBEDDING_MODEL, SPARSE_MODEL  # noqa: E402
from src.database.qdrant import collection_path, point_id, qdrant_request  # noqa: E402

LOCAL_CHROMA_DIR = BACKEND_DIR / "data" / "chroma_db"
BATCH_SIZE = 100


def migrate() -> None:
    """Migrate documents and existing dense vectors without copying PDFs."""
    if not LOCAL_CHROMA_DIR.is_dir():
        raise SystemExit(f"Local Chroma database not found: {LOCAL_CHROMA_DIR}")

    try:
        qdrant_request("GET", collection_path())
    except RuntimeError as error:
        raise SystemExit(
            "Could not open the Qdrant collection. Check QDRANT_URL, QDRANT_API_KEY, "
            "and QDRANT_COLLECTION in backend/.env, and verify the collection exists. "
            f"Details: {error}"
        ) from error

    client = chromadb.PersistentClient(path=str(LOCAL_CHROMA_DIR))
    collection = client.get_collection("research_papers")
    total = collection.count()
    print(f"Migrating {total} chunks from local Chroma. PDFs are not read or copied.")

    for offset in range(0, total, BATCH_SIZE):
        batch = collection.get(
            limit=BATCH_SIZE,
            offset=offset,
            include=["documents", "metadatas", "embeddings"],
        )
        ids = batch.get("ids", [])
        documents = batch.get("documents") or []
        metadatas = batch.get("metadatas") or []
        embeddings = batch.get("embeddings")
        if embeddings is None:
            raise RuntimeError("The local Chroma collection has no stored embeddings to migrate.")

        points: list[dict[str, Any]] = []
        for index, chunk_id in enumerate(ids):
            text = documents[index] or ""
            metadata = dict(metadatas[index] or {})
            metadata.pop("pdf_path", None)
            points.append({
                "id": point_id(str(chunk_id)),
                "vector": {
                    "dense": [float(value) for value in embeddings[index]],
                    "sparse": {"text": text, "model": SPARSE_MODEL},
                },
                "payload": {
                    **metadata,
                    "chunk_id": str(chunk_id),
                    "text": text,
                },
            })

        qdrant_request(
            "PUT",
            collection_path("/points"),
            params={"wait": "true"},
            json={"points": points},
        )
        print(f"Uploaded {min(offset + len(points), total)} / {total} chunks")

    print(
        f"Migration complete. Dense vectors match {QDRANT_EMBEDDING_MODEL}; "
        f"Qdrant generated sparse vectors with {SPARSE_MODEL}."
    )
    print("The local Chroma database and PDFs were left unchanged.")


if __name__ == "__main__":
    migrate()
