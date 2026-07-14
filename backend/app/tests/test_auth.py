def test_health(client):
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.get_json()["status"] == "ok"


def test_register(client):
    res = client.post(
        "/api/auth/register",
        json={
            "name": "User",
            "email": "user@test.com",
            "password": "pass123",
            "role": "CLIENT",
        },
    )
    assert res.status_code == 201
    data = res.get_json()
    assert "token" in data
    assert data["user"]["role"] == "CLIENT"


def test_login(client):
    client.post(
        "/api/auth/register",
        json={
            "name": "User",
            "email": "user@test.com",
            "password": "pass123",
            "role": "CLIENT",
        },
    )
    res = client.post(
        "/api/auth/login",
        json={"email": "user@test.com", "password": "pass123"},
    )
    assert res.status_code == 200
    assert "token" in res.get_json()


def test_login_wrong_password(client):
    client.post(
        "/api/auth/register",
        json={
            "name": "User",
            "email": "user@test.com",
            "password": "pass123",
            "role": "CLIENT",
        },
    )
    res = client.post(
        "/api/auth/login",
        json={"email": "user@test.com", "password": "wrong"},
    )
    assert res.status_code == 401


def test_profile(client, auth_headers):
    res = client.get("/api/auth/profile", headers=auth_headers)
    assert res.status_code == 200
    assert res.get_json()["email"] == "client@test.com"
