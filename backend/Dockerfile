FROM python:3.14-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

COPY requirements-api.txt ./requirements-api.txt
RUN pip install --no-cache-dir -r requirements-api.txt

RUN groupadd --system app && useradd --system --gid app --home-dir /app app

COPY --chown=app:app run_api.py ./run_api.py
COPY --chown=app:app src/config.py ./src/config.py
COPY --chown=app:app src/agents ./src/agents
COPY --chown=app:app src/api ./src/api
COPY --chown=app:app src/database/__init__.py src/database/qdrant.py ./src/database/
COPY --chown=app:app src/retrieval/__init__.py src/retrieval/hybrid.py ./src/retrieval/
COPY --chown=app:app src/tools ./src/tools

USER app

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=3s --start-period=20s --retries=3 \
    CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/api/health', timeout=2)"]

CMD ["python", "run_api.py"]
