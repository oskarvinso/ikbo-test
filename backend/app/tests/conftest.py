import pytest
from app import create_app, db as _db


class TestConfig:
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    JWT_SECRET_KEY = "test-secret"
    SECRET_KEY = "test-secret"
    WTF_CSRF_ENABLED = False


@pytest.fixture(scope="session")
def app():
    application = create_app(TestConfig)
    with application.app_context():
        yield application


@pytest.fixture(scope="function")
def db(app):
    with app.app_context():
        _db.create_all()
        yield _db
        _db.session.rollback()
        _db.drop_all()


@pytest.fixture
def client(app, db):
    return app.test_client()


@pytest.fixture
def auth_headers(client):
    res = client.post(
        "/api/auth/register",
        json={
            "name": "Test Client",
            "email": "client@test.com",
            "password": "test123",
            "role": "CLIENT",
        },
    )
    token = res.get_json()["token"]
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def supplier_headers(client):
    res = client.post(
        "/api/auth/register",
        json={
            "name": "Test Supplier",
            "email": "supplier@test.com",
            "password": "test123",
            "role": "SUPPLIER",
        },
    )
    token = res.get_json()["token"]
    return {"Authorization": f"Bearer {token}"}
