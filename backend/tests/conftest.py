import pytest
from fastapi.testclient import TestClient
from main import app
from models.base import Base
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from db.session import get_db


@pytest.fixture(autouse = True)
def test_db():
    test_engine = create_engine(
        "sqlite://",
        connect_args = {"check_same_thread": False},
        poolclass = StaticPool
    )

    TestingSession = sessionmaker(bind = test_engine)

    Base.metadata.create_all(bind = test_engine)

    def override_get_db():
        db = TestingSession()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    yield

    app.dependency_overrides.clear()
    test_engine.dispose()


@pytest.fixture
def test_client(test_db):
    return TestClient(app)

@pytest.fixture
def created_task(test_client: TestClient):
    response = test_client.post("/tasks", json={"title": "Начальная задача"})
    return response.json()