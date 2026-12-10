"""Use the same database configuration as the API."""

import logging

from alembic import context
from sqlalchemy import create_engine

from docuflow.database import database_url, metadata

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s %(message)s")

if context.is_offline_mode():
    context.configure(url=database_url(), target_metadata=metadata, literal_binds=True)
    with context.begin_transaction():
        context.run_migrations()
else:
    engine = create_engine(database_url())
    with engine.connect() as connection:
        context.configure(connection=connection, target_metadata=metadata)
        with context.begin_transaction():
            context.run_migrations()
    engine.dispose()
