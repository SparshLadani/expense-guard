import os
import sys
import pytest
from sqlalchemy.pool import StaticPool

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

os.environ["DATABASE_URL"] = "sqlite:///:memory:"

from app import create_app, db  # noqa: E402


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {
        "connect_args": {"check_same_thread": False},
        "poolclass": StaticPool,
    }

    with app.app_context():
        db.create_all()
        with app.test_client() as client:
            yield client
        db.session.remove()
        db.drop_all()


def test_register_and_login(client):
    resp = client.post("/api/auth/register", json={
        "email": "newuser@expenseguard.io",
        "password": "SuperSecret123!",
        "full_name": "New User",
    })
    assert resp.status_code == 201
    assert "token" in resp.get_json()

    resp = client.post("/api/auth/login", json={
        "email": "newuser@expenseguard.io",
        "password": "SuperSecret123!",
    })
    assert resp.status_code == 200
    assert "token" in resp.get_json()


def test_login_wrong_password(client):
    client.post("/api/auth/register", json={
        "email": "user2@expenseguard.io",
        "password": "CorrectHorse123!",
        "full_name": "User Two",
    })
    resp = client.post("/api/auth/login", json={
        "email": "user2@expenseguard.io",
        "password": "wrongpassword",
    })
    assert resp.status_code == 401


def test_me_requires_auth(client):
    resp = client.get("/api/auth/me")
    assert resp.status_code == 401