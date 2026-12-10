# HTTP API

## GET /api/v1/health

Use this readiness probe to check whether the service can query the expected catalogue columns. It accepts no request body and returns no document content.

```powershell
Invoke-RestMethod http://127.0.0.1:8000/api/v1/health
```

| HTTP | JSON | Meaning |
| --- | --- | --- |
| 200 | `{"status":"ok","database":"ready"}` | The catalogue query succeeded, even if the table is empty. |
| 503 | `{"status":"unavailable","database":"unavailable"}` | The database or expected schema is unavailable. Check [setup](database.md). |

A successful read does not prove that writes work or that all migrations are current. Use Alembic to verify the schema. Logs report the exception class without exposing SQL or paths in the response.

FastAPI serves the OpenAPI schema at `/openapi.json` and Swagger UI at `/docs`. The interactive page uses external browser assets. The JSON endpoints work offline.

Document upload, review, export and search endpoints are planned.
