import pytest
from fastapi.testclient import TestClient
from sqlalchemy import StaticPool, create_engine
from sqlalchemy.orm import sessionmaker

from app.db.base import Base
from app.dependencies.database import get_db
from app.main import app
from app.models import *  # noqa: F401,F403

SQLALCHEMY_DATABASE_URL = "sqlite+pysqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False, expire_on_commit=False)


@pytest.fixture()
def client():
    Base.metadata.create_all(bind=engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=engine)


@pytest.fixture()
def admin_headers(client):
    client.post("/api/v1/auth/register", json={"email": "admin@example.com", "password": "Password123!"})
    from app.core.security import hash_password
    from app.models.user import User, UserRole

    db = TestingSessionLocal()
    user = db.query(User).filter(User.email == "admin@example.com").one()
    user.role = UserRole.ADMIN
    user.password_hash = hash_password("Password123!")
    db.commit()
    db.close()
    response = client.post("/api/v1/auth/login", json={"email": "admin@example.com", "password": "Password123!"})
    return {"Authorization": f"Bearer {response.json()['access_token']}"}

