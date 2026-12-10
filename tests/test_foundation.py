from pathlib import Path

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, inspect
from sqlalchemy.exc import IntegrityError

from docuflow.database import database_url, documents
from docuflow.main import create_app


@pytest.fixture
def config(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Config:
    monkeypatch.setenv("DOCUFLOW_DB", str(tmp_path / "test catalogue.sqlite3"))
    return Config("alembic.ini")


def test_readiness_before_and_after_migration(config: Config) -> None:
    with TestClient(create_app()) as client:
        response = client.get("/api/v1/health")
        assert response.status_code == 503
        assert response.json() == {"status": "unavailable", "database": "unavailable"}
        command.upgrade(config, "head")
        response = client.get("/api/v1/health")
        assert response.status_code == 200
        assert response.json() == {"status": "ok", "database": "ready"}


def test_migration_round_trip_and_unique_digest(config: Config) -> None:
    command.upgrade(config, "head")
    command.upgrade(config, "head")
    engine = create_engine(database_url())
    with engine.begin() as conn:
        conn.execute(documents.insert(), {"filename": "a.pdf", "sha256": "a" * 64})
    with pytest.raises(IntegrityError), engine.begin() as conn:
        conn.execute(documents.insert(), {"filename": "b.pdf", "sha256": "a" * 64})
    command.downgrade(config, "base")
    assert not inspect(engine).has_table("documents")
    engine.dispose()


def test_inaccessible_database(
    config: Config, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("DOCUFLOW_DB", str(tmp_path / "missing" / "test.db"))
    with TestClient(create_app()) as client:
        result = client.get("/api/v1/health")
        assert result.status_code == 503
        assert str(tmp_path) not in result.text


@pytest.mark.parametrize("value", ["", "  ", ":memory:"])
def test_reject_ephemeral_database(monkeypatch: pytest.MonkeyPatch, value: str) -> None:
    monkeypatch.setenv("DOCUFLOW_DB", value)
    with pytest.raises(ValueError):
        database_url()
