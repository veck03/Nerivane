"""FastAPI routes for chatting with the Ocean Research agent."""

import logging
import os
import threading
import time
from typing import Any, Literal

from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from agents import answer_query
from api.auth import AuthenticatedUser, get_authenticated_user, get_optional_authenticated_user

logger = logging.getLogger(__name__)
_chat_rate_lock = threading.Lock()
_chat_requests: dict[str, list[float]] = {}
CORS_ORIGINS = [
    origin.strip()
    for origin in os.getenv(
        "CORS_ORIGINS", 
        "http://localhost:5173,http://127.0.0.1:5173,https://nerivane.pages.dev",
    ).split(",")
    if origin.strip()
]


app = FastAPI(
    title="Nerivane API",
    telemetry={
        "tracing": False,
        "metrics": False,
        "logs": False,
    },
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "Authorization"],
)


class ChatRequest(BaseModel):
    query: str = Field(min_length=1, max_length=4000)
    paper_limit: int = Field(default=5, ge=1, le=20)
    verify_citations: bool = False


class ChatResponse(BaseModel):
    route: Literal["data", "paper", "both", "none"]
    raw_data_output: Any | None = None
    paper_chunks: list[dict[str, Any]] = Field(default_factory=list)
    paper_sources: list[dict[str, Any]] = Field(default_factory=list)
    citation_warnings: list[str] = Field(default_factory=list)
    claim_checks: list[dict[str, Any]] = Field(default_factory=list)
    claim_check_status: Literal["not_requested", "not_applicable", "completed", "skipped", "failed"] = "not_requested"
    source_errors: dict[str, str] = Field(default_factory=dict)
    answer: str


@app.get("/api/health")
def health() -> dict[str, str]:
    """Return a lightweight process health response."""
    return {"status": "ok"}


@app.get("/api/auth/me")
def auth_me(current_user: AuthenticatedUser = Depends(get_authenticated_user)) -> dict[str, str | None]:
    """Return the verified user's identity and application role."""
    return {
        "id": current_user.user_id,
        "email": current_user.email,
        "app_role": current_user.app_role,
    }


@app.post("/api/chat", response_model=ChatResponse)
def chat(
    request: ChatRequest,
    _current_user: AuthenticatedUser | None = Depends(get_optional_authenticated_user),
) -> ChatResponse:
    """Send a query through the router and its selected source agents."""
    query = request.query.strip()
    if not query:
        raise HTTPException(status_code=422, detail="Query cannot be blank.")

    now = time.monotonic()
    limit, window = (15, 5.0) if _current_user else (5, 300.0)
    bucket = f"user:{_current_user.user_id}" if _current_user else "guest"
    with _chat_rate_lock:
        recent = [stamp for stamp in _chat_requests.get(bucket, []) if now - stamp < window]
        if len(recent) >= limit:
            retry_after = max(1, int(window - (now - recent[0])))
            raise HTTPException(
                status_code=429,
                detail=f"Chat rate limit reached. Try again in {retry_after} seconds.",
                headers={"Retry-After": str(retry_after)},
            )
        recent.append(now)
        _chat_requests[bucket] = recent

    try:
        result = answer_query(
            query,
            paper_limit=request.paper_limit,
            verify_citations=request.verify_citations,
        )
    except Exception as error:
        logger.exception("Ocean Research query failed")
        raise HTTPException(
            status_code=500,
            detail="The assistant could not complete this request. Check the backend logs.",
        ) from error

    return ChatResponse(**result)
