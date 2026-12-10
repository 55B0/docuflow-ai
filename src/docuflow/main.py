"""DocuFlow HTTP entry point."""

import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Literal

from fastapi import FastAPI, Response
from pydantic import BaseModel
from sqlalchemy import create_engine, select
from sqlalchemy.exc import SQLAlchemyError

from docuflow.database import database_url, documents

logger = logging.getLogger("uvicorn.error.docuflow")


class Health(BaseModel):
    status: Literal["ok", "unavailable"]
    database: Literal["ready", "unavailable"]


def create_app() -> FastAPI:
    engine = create_engine(database_url())

    @asynccontextmanager
    async def lifespan(_: FastAPI) -> AsyncIterator[None]:
        logger.info("Starting DocuFlow API")
        try:
            yield
        finally:
            engine.dispose()
            logger.info("Closed database connections")

    app = FastAPI(title="DocuFlow AI", version="0.1.0", lifespan=lifespan)

    @app.get("/api/v1/health", responses={503: {"model": Health}}, tags=["System"])
    def health(response: Response) -> Health:
        """Check access to the document catalogue without reading any records."""
        try:
            with engine.connect() as connection:
                connection.execute(select(documents).limit(0))
        except SQLAlchemyError as error:
            logger.warning("Catalogue unavailable (%s)", type(error).__name__)
            response.status_code = 503
            return Health(status="unavailable", database="unavailable")
        return Health(status="ok", database="ready")

    return app


app = create_app()
