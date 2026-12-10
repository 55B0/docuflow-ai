# Architecture

## Current request path

```mermaid
flowchart LR
    Client[HTTP client] -->|GET /api/v1/health| API[FastAPI]
    API -->|SELECT ... LIMIT 0| DB[(SQLite)]
    Alembic -->|Apply schema changes| DB
```

One Python package keeps the first milestone small. Uvicorn serves HTTP. FastAPI routes requests and uses Pydantic to describe and validate responses. A synchronous handler lets FastAPI run blocking SQLAlchemy work in a worker thread. Each request borrows a connection for the query. Shutdown disposes the pool.

| Location | Responsibility |
| --- | --- |
| `src/docuflow/main.py` | App factory, lifecycle, logging and HTTP contract |
| `src/docuflow/database.py` | SQLite URL and SQLAlchemy Core tables |
| `migrations/versions/` | Reviewed, ordered schema changes |
| `tests/` | pytest checks using temporary files and an HTTP test client |
| `pyproject.toml`, `uv.lock` | Dependency ranges, tools and resolved versions |

SQLAlchemy Core gives direct control over the one query we need. SQLite keeps setup to a single file. Revisit database choice if concurrent writers become a bottleneck. Ruff checks style and formatting. Strict mypy checks Python types independently of runtime validation.

## Planned MVP

```mermaid
flowchart LR
    UI[Streamlit] -->|REST| API[FastAPI]
    API --> Parse[Read PDF pages]
    Parse --> Extract[Extract fields and units]
    Extract --> Store[(SQLite)]
    Store --> Review[Human review]
    Review -->|Approved only| Export[JSON]
```

Add parsing and extraction modules as each milestone needs them. Keep these functions independent of HTTP so the same fixtures can exercise them directly. The UI will use the API for all changes. Later retrieval can reuse the page references collected during ingestion.
