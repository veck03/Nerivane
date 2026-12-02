FROM python:3.14-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

COPY requirements-api.txt ./requirements-api.txt
RUN pip install --no-cache-dir -r requirements-api.txt

COPY run_api.py ./run_api.py
COPY src/config.py ./src/config.py
COPY src/agents ./src/agents
COPY src/api ./src/api
COPY src/database/__init__.py src/database/qdrant.py ./src/database/
COPY src/retrieval/__init__.py src/retrieval/hybrid.py ./src/retrieval/
COPY src/tools ./src/tools

EXPOSE 3000

CMD ["python", "run_api.py"]
