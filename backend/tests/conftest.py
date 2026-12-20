import os

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

os.environ["DB_ADDR"] = "localhost"
os.environ["DB_USER"] = "test"
os.environ["DB_PASSWORD"] = "test"
os.environ["DB_NAME"] = "test"

from user_backend.__main__ import app
from user_backend.db import session
from user_backend.models.base import Base


@pytest.fixture
def client(monkeypatch):
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool
    )

    Base.metadata.create_all(engine)

    monkeypatch.setattr(session, "engine", engine)
    monkeypatch.setattr(session, "_session", sessionmaker(bind=engine))

    with TestClient(app) as test_client:
        yield test_client

    engine.dispose()
