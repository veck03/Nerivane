# Nerivane — Ocean Research Assistant

A research assistant for querying the ocean Q1 2020 master dataset and indexed research papers. Chat questions are routed automatically to `data`, `paper`, `both`, or `none`. Dashboard suggestion cards can start a paper, dataset, or combined workflow directly. Paper retrieval uses hybrid dense and BM25 search in Qdrant Cloud; data questions use tools over the master Zarr dataset.

For the full workflow walkthrough and file/function reference, see [the project guide](docs/PROJECT_GUIDE.md).

## How a chat request works

1. The React app sends a question to FastAPI.
2. The Groq router selects a route for typed questions. Dashboard suggestion cards supply a preset route and skip the router.
3. The selected source agents run:
   - `data` or `both`: the ocean data agent chooses and calls Python data tools.
   - `paper` or `both`: Qdrant Cloud embeds the query and returns hybrid dense and keyword results.
   - `none`: no data or paper retrieval runs.
4. The final answer agent makes one Groq call with the route and gathered context.
5. The backend validates paper source labels and page numbers, builds references, and returns the answer and sources.
6. If **Check claim support** is enabled, another Groq call compares claims with retrieved evidence. It is a review aid, not proof.

Paper citations use response-local labels such as `[S1, p. 4]`, mapped to stable paper IDs. The chat shows paper details and excerpts, links to available DOI or landing pages, and can copy references or download BibTeX.

Dataset trend queries can return chart-ready monthly means for Q1 or daily values at a selected grid point. When those tools return a series, the chat renders it as a lightweight inline SVG bar or line chart. Missing observations remain gaps; no chart is shown when a tool returns only a single statistic or point value.

## End-to-end workflow

```mermaid
flowchart TD
    User[User asks a question] --> UI[React Dashboard or Research Assistant]
    UI -->|Dashboard suggestion card| Directive[Add preset route directive]
    UI -->|Typed question| API[POST /api/chat]
    Directive --> API
    API --> Auth{Bearer token supplied?}
    Auth -->|No| Guest[Apply guest rate limit]
    Auth -->|Yes| Verify[Validate token with Supabase and apply user rate limit]
    Guest --> Route{Source directive present?}
    Verify --> Route
    Route -->|Yes| Fixed[Use selected route]
    Route -->|No| Router[Groq router chooses data, paper, both, or none]
    Fixed --> Sources{Selected route}
    Router --> Sources
    Sources -->|data or both| DataAgent[Groq data agent selects Python tools]
    DataAgent --> Dataset[(Local ocean_q1_2020.zarr)]
    Sources -->|paper or both| Retrieval[Hybrid dense and BM25 paper retrieval]
    Retrieval --> Qdrant[(Qdrant Cloud)]
    Sources -->|none| Final[Groq final-answer agent]
    Dataset --> Final
    Qdrant --> Final
    Final --> Validate[Validate paper citations and format references]
    Validate --> Check{Claim support requested?}
    Check -->|Yes, on paper or both routes| Support[Groq evidence-support check]
    Check -->|No, or not applicable| Result[Return answer, route, evidence, and warnings]
    Support --> Result
    Result --> Render[Render answer, evidence, and chart when a data series is returned]
```

Typed questions from either page use automatic routing. Dashboard suggestion cards start a preset paper, dataset, or combined route directly. Claim support runs only when requested for `paper` and `both` routes; it is a review aid, not proof.

## LLM call counts

These are logical Groq model invocations per question, not counting transient HTTP retries. Qdrant Cloud inference, Python data tools, citation validation, and reference formatting do not call the Groq chat model.

| Route | Calls without optional claim check | Notes |
|---|---:|---|
| `none` | 2 | One router call and one final-answer call. |
| `paper` | 2 | One router call and one final-answer call. If claim checking is enabled and paper sources exist, add 1. |
| `data` | 3–6 | Router 1 + data agent 1–4 + final answer 1. |
| `both` | 3–6 | Router 1 + data agent 1–4 + final answer 1. Claim checking adds 1 when enabled and paper sources or a data-agent result are present. |

The data agent can select several Python tools during one model turn; those tool executions are not additional LLM calls. It allows up to three tool-producing rounds. It may make a fourth model call to decide it is finished or hit the round limit, so the maximum is four data-agent calls. The optional support check only runs on `paper` and `both` routes. It adds one call when paper sources or a data-agent result are present; it is skipped when there are no paper sources and `raw_data_output` is `None`.

Typed questions from the Dashboard and Research Assistant use automatic routing and the call counts in the table. Dashboard suggestion cards use preset routes and skip the router, saving one Groq call: the paper suggestion uses one final-answer call, while dataset and combined suggestions use one to four data-agent calls plus the final answer.

## Project layout

```text
backend/                 FastAPI app, agents, ingestion, and data tools
docs/                    Detailed workflows and file/function reference
data/                    Local ocean datasets (ignored by Git)
frontend/                React + Vite app and Supabase auth client
notebooks/               Dataset inspection notebooks
```

The ocean data tools read only:

```text
data/legacy_dataset/processed/ocean_q1_2020.zarr
```

Raw NetCDF files for inspection can be placed under `data/legacy_dataset/raw/`. The master dataset remains local and is mounted read-only into Docker. The existing local Chroma index is retained as a migration source; paper chunks are migrated to Qdrant Cloud.

## Requirements

- Python 3.14 or newer
- [uv](https://docs.astral.sh/uv/)
- Node.js and npm
- A Groq API key
- A Qdrant Cloud collection and credentials for paper retrieval
- The master Zarr dataset for ocean data questions
- A Supabase project for optional sign-in (email/password or Google)

## Configure and install the backend

From PowerShell:

```powershell
cd D:\Projects\Nerivane\backend
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Edit `backend/.env` locally and set `GROQ_API_KEY`. `GROQ_CHAT_MODEL` is optional; the configured default is `openai/gpt-oss-120b` on Groq. `OPENALEX_API_KEY` and `MAIL_TO` are optional for OpenAlex ingestion. Never commit `.env` or put actual keys in source files. The root `.gitignore` ignores `.env` and keeps `.env.example`.

### Configure Supabase login

In Supabase, enable the Email and Google providers. Copy the project's **Project URL** and **publishable key** into `backend/.env` and `frontend/.env`, using the names shown in each `.env.example`. These are public project settings; do not put a service-role key in this app. In Google Cloud, create a Web OAuth client and enter its client ID and secret in the Supabase Google provider settings. Add the Supabase callback URL shown there to Google's authorized redirect URIs. Add your local app URLs (for example `http://localhost:5173` and `http://127.0.0.1:5173`) and production origin to Supabase Auth's allowed redirect URLs. Restart both processes after changing the app environment values. If email confirmation is enabled, new email/password users must confirm their email before signing in.

Signing in is optional for chat. Guests can ask questions with a lower rate limit; signing in from the sidebar provides a higher limit. The app adds a Supabase bearer token when a session exists, and FastAPI validates it when supplied to `/api/chat`. `/api/auth/me` always requires a valid token. The app reads the trusted `app_metadata.app_role` value and displays it in the sidebar; users without a role appear as `member`. Roles are informational for now; no feature restrictions are enforced. Set roles only through trusted Supabase admin/server tooling, never client-editable user metadata. Disable public sign-ups in Supabase Auth settings if accounts should be invite-only.

Install the Python dependencies:

```powershell
uv sync
```

## Start the application

### Run the backend in Docker

Docker Compose builds and runs only the FastAPI backend. The React frontend can run
elsewhere; set `CORS_ORIGINS` in `backend/.env` to its full origin (scheme, host,
and port), for example `https://research.example.com`. Local Vite origins are
allowed by default.

Create a Qdrant Cloud collection with dense field `dense` (384 dimensions, Cosine)
and sparse field `sparse` with IDF enabled. Add the Qdrant cluster URL and database
API key to `backend/.env` as `QDRANT_URL` and `QDRANT_API_KEY`; set
`QDRANT_COLLECTION=research_papers`. Migrate the existing Chroma index once from
the `backend` directory:

```powershell
uv run python migrate_chroma_to_qdrant.py
```

Then build and start the backend from the repository root:

```powershell
docker compose up --build -d
```

The API is available on port 8000 (`http://localhost:8000/docs`). Set `API_PORT`
to change the host port. Qdrant stores the paper index remotely; Docker mounts only
the required Zarr dataset read-only. The image does not include the local Chroma
database, downloaded PDFs, or model caches. To stop the service, run
`docker compose down` from the repository root.

Start the backend in one terminal:

```powershell
cd D:\Projects\Nerivane\backend
uv run python run_api.py
```

FastAPI listens at `http://127.0.0.1:8000`. The API docs are at `http://127.0.0.1:8000/docs`; health check is `http://127.0.0.1:8000/api/health`.

Paper retrieval requires `QDRANT_URL` and `QDRANT_API_KEY`; the backend sends query text to Qdrant Cloud for hosted dense and BM25 inference.

Start the frontend in a second terminal:

```powershell
cd D:\Projects\Nerivane\frontend
npm ci
npm run dev
```

Open the Vite URL printed in the terminal, usually `http://localhost:5173`. The Dashboard is the default page. Guests can chat; conversation history is kept in browser memory for the current session and is lost on reload. The Research Assistant route is `/research-assistant`; `/` opens the Dashboard. The sidebar also links to Settings and About Developer. Vite proxies `/api` requests to FastAPI at `127.0.0.1:8000`. Run `npm ci` when setting up or refreshing dependencies; start the frontend with `npm run dev`.

## Chat API

`POST /api/chat` accepts a JSON request such as:

```json
{
  "query": "What do the papers say about ocean temperature profiles?",
  "paper_limit": 5,
  "verify_citations": false
}
```

`verify_citations` is optional and defaults to `false`; setting it to `true` requests a claim-support check on `paper` and `both` routes. It may be skipped when no evidence was retrieved. The response includes the selected route, answer, retrieved paper chunks and grouped references, source errors, citation warnings, and optional claim-check findings.

## Ingest papers

From `backend`, edit `QUERY` and `LIMIT` in `run_ingestion.py` if needed, then run:

```powershell
uv run python run_ingestion.py
```

OpenAlex search filters for works marked open access with full text available. The downloader tries OpenAlex-provided PDF URLs; some papers may still have no accessible direct PDF. PDFs are fetched into memory, parsed, and discarded without saving local copies. Text chunks and vectors are written to Qdrant Cloud for Research Assistant retrieval.

## Other commands

Run the interactive research agent:

```powershell
cd D:\Projects\Nerivane\backend
uv run python run_query_agent.py
```

Run the raw ocean data agent:

```powershell
uv run python run_data_agent.py
```

Run the initial router evaluation stage:

```powershell
uv run python run_router_evaluation.py
```

It calls the existing Groq router and writes `backend/evaluation_results/router_eval_report.md`. Route selection is measured separately from `answerable` / `expected_behavior`; abstention belongs to end-to-end evaluation. Pass `--dataset` or `--output` to select different paths.

Run LLM-as-a-judge hybrid retrieval evaluation:

```powershell
uv run python run_retrieval_judge_evaluation.py
```

It judges each retrieved chunk's content for eligible answerable PAPER/BOTH questions using the configured Qdrant Cloud collection, batches chunks per question, and caches valid judgments in `backend/evaluation_results/retrieval_judgments_cache.json`. The report is written to `backend/evaluation_results/retrieval_judge_report.md`. K defaults to 5. Use `--judge-model MODEL` to override `GROQ_CHAT_MODEL`. No expected relevance labels or document ID mapping are needed.

Open the dataset inspection notebooks using the backend environment:

```powershell
uv run jupyter lab ..\notebooks
```

## Retrieval and citation notes

- Dense MiniLM and sparse BM25 retrieval run through Qdrant Cloud's hosted inference; no local embedding or reranking model is loaded by the API.
- Hybrid results are fused with reciprocal rank fusion in Qdrant. Paper metadata remains in the payload for citations and source display.
- Citation labels and page numbers are checked against the retrieved chunks. This catches unknown labels and pages but does not prove that an excerpt supports a claim.
- The optional claim-support check asks the Groq model to classify claims as supported, unsupported, or unclear. Treat this as a review aid.
- Newly ingested chunks store structured author names, venue, and landing-page URL. Existing chunks without those fields fall back to their previously stored metadata, DOI, or OpenAlex work URL.
