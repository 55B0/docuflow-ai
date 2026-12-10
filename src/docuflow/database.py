"""Shared SQLite configuration and schema for the document catalogue."""

import os

from sqlalchemy import URL, Column, DateTime, Integer, MetaData, String, Table, func


def database_url() -> URL:
    path = os.environ.get("DOCUFLOW_DB", "docuflow.sqlite3")
    if not path.strip() or path == ":memory:":
        raise ValueError("DOCUFLOW_DB must point to a persistent SQLite file.")
    return URL.create("sqlite+pysqlite", database=path)


metadata = MetaData()
documents = Table(
    "documents",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("filename", String, nullable=False),
    Column("sha256", String(64), unique=True, nullable=False),
    Column("created_at", DateTime, server_default=func.current_timestamp(), nullable=False),
)
