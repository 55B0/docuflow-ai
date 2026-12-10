# DocuFlow AI

A personal learning project exploring how to turn technical PDFs into structured records you can verify against the original page.

**Phase 1 · Backend foundation** — The FastAPI service checks whether it can query a local SQLite catalogue. PDF ingestion, the review interface and AI features are planned. No account, model download or API key is needed to run the service.

## The first workflow to build

Imagine a datasheet that lists a motor's rated power as **2.5 kW** on page 3. The first usable version should keep the original text, show the normalized value of **2,500 W** beside the page and let a reviewer approve it before exporting JSON. If the value is missing, the field should stay empty.

This gives me a concrete way to study parsing, validation and database design before comparing rule-based extraction with language models.

## Run locally

Use Python 3.11 and [uv](https://docs.astral.sh/uv/). Run these commands from the repository root.

```sh
uv sync --locked
uv run alembic upgrade head
uv run uvicorn docuflow.main:app --host 127.0.0.1 --port 8000
```

Open [the health endpoint](http://127.0.0.1:8000/api/v1/health) or explore [the interactive API docs](http://127.0.0.1:8000/docs). A ready catalogue returns HTTP 200.

```json
{"status":"ok","database":"ready"}
```

Stop the server with Ctrl+C. A 503 usually means the migration has yet to run or the service is pointing to a different file. See [database setup](docs/database.md).

### Configuration and privacy

The default database is `docuflow.sqlite3` in the working directory. Set `DOCUFLOW_DB` in your shell to use another path. The parent directory must exist. Use the same setting for Alembic and Uvicorn.

The service runs locally and has no authentication. Keep it on loopback. Use synthetic data for experiments. If your checkout syncs to cloud storage, put the database outside the synced folder. Git exclusions only affect Git.

## Check your changes

```sh
uv run pytest -q
uv run alembic check
uv run ruff check
uv run ruff format --check
uv run mypy
```

Tests use temporary databases. The schema check compares your migrated database with the SQLAlchemy model.

## Explore the project

| Guide | What it covers |
| --- | --- |
| [Roadmap](docs/roadmap.md) | Milestones, acceptance criteria and MVP scope |
| [Architecture](docs/architecture.md) | Request flow, package layout and dependency choices |
| [Database](docs/database.md) | Catalogue schema, migrations and troubleshooting |
| [API](docs/api.md) | Health responses and example requests |
| [Retrieval](docs/rag.md) | Planned evidence retrieval and citations |
| [Evaluation](docs/evaluation.md) | How to compare extraction strategies |
| [Learning journal](docs/learning-journal.md) | Design decisions and hands-on exercises |
