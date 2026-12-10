# SQLite catalogue

Revision `0001` creates the `documents` table. Alembic records the applied revision in `alembic_version`.

| Column | Constraint | Purpose |
| --- | --- | --- |
| id | Integer primary key | Stable internal reference |
| filename | Required text | Original display name |
| sha256 | Required, unique, String(64) | Digest of the original bytes |
| created_at | Required, database default CURRENT_TIMESTAMP | UTC creation time |

The unique index rejects the same digest under another name. SQLite does not enforce the declared string length. The future upload path must compute a SHA-256 digest from the bytes and keep filenames separate from storage paths.

## Try a separate database in PowerShell

```powershell
$env:DOCUFLOW_DB = Join-Path $env:LOCALAPPDATA 'docuflow-practice.sqlite3'
uv run alembic upgrade head
uv run alembic current
uv run alembic check
```

Run the server in the same shell. To return to the default, use `Remove-Item Env:DOCUFLOW_DB`. For an optional .env file, use `uv run --env-file .env` in place of `uv run` for both migrations and the server.

If health returns 503, check the working directory, path, parent directory permissions and current revision. Opening a new SQLite file can succeed even when the schema is missing.

## Changing the schema

Edit SQLAlchemy metadata, generate a revision with `uv run alembic revision --autogenerate -m "Describe change"`, inspect both directions and test against a disposable database. Downgrading revision 0001 drops the catalogue and its data.

Future migrations will link pages to documents and fields to source pages. Review events should retain previous and corrected values. Jobs and export history will reference document IDs.
