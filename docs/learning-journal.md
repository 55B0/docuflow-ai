# Learning journal

## Phase 1 · What makes an API ready?

A running server can answer HTTP requests while its database is still empty. SQLite can even create a file on first connection. A simple connection test would miss an absent catalogue.

The readiness route selects all expected columns with a row limit of zero. This asks SQLite to resolve the schema without loading document values. The test switches from 503 to 200 after Alembic creates the table.

### Why use migrations?

The Python table describes the desired state. The migration records how to reach it. Keeping these separate makes setup reproducible and lets us test upgrades. An automatically generated migration still needs review, especially when it removes data.

### Exercise

1. Choose a new temporary database path using the [PowerShell example](database.md). Start the server before running the migration.
2. Predict the status code and inspect the health response.
3. Stop the server, apply the migration, restart it and repeat the request.
4. Explain why an empty table is ready while a missing table is unavailable.

Next question for Phase 2 — how should ingestion distinguish two files with the same name from two names for the same file?
