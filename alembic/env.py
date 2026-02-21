from logging.config import fileConfig
import os
from sqlalchemy import pool
from sqlalchemy.engine import create_engine

from alembic import context

from app.models import Base
from app.config import settings

config = context.config

fileConfig(config.config_file_name)


def run_migrations_offline():
    url = settings.DATABASE_URL
    context.configure(url=url, target_metadata=Base.metadata, literal_binds=True)

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    connectable = create_engine(settings.DATABASE_URL)

    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=Base.metadata)

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
