def test_create_request(client, auth_headers):
    res = client.post(
        "/api/requests",
        json={"title": "Laptops", "quantity": 10, "description": "Gaming laptops"},
        headers=auth_headers,
    )
    assert res.status_code == 201
    assert res.get_json()["title"] == "Laptops"


def test_list_requests(client, auth_headers):
    client.post(
        "/api/requests",
        json={"title": "Phones", "quantity": 5},
        headers=auth_headers,
    )
    res = client.get("/api/requests", headers=auth_headers)
    assert res.status_code == 200
    assert len(res.get_json()) >= 1


def test_get_request(client, auth_headers):
    create = client.post(
        "/api/requests",
        json={"title": "Monitors", "quantity": 3},
        headers=auth_headers,
    )
    req_id = create.get_json()["id"]
    res = client.get(f"/api/requests/{req_id}", headers=auth_headers)
    assert res.status_code == 200
    assert res.get_json()["title"] == "Monitors"


def test_update_request(client, auth_headers):
    create = client.post(
        "/api/requests",
        json={"title": "Keyboards", "quantity": 2},
        headers=auth_headers,
    )
    req_id = create.get_json()["id"]
    res = client.put(
        f"/api/requests/{req_id}",
        json={"title": "Mechanical Keyboards"},
        headers=auth_headers,
    )
    assert res.status_code == 200
    assert res.get_json()["title"] == "Mechanical Keyboards"


def test_delete_request(client, auth_headers):
    create = client.post(
        "/api/requests",
        json={"title": "Mice", "quantity": 1},
        headers=auth_headers,
    )
    req_id = create.get_json()["id"]
    res = client.delete(f"/api/requests/{req_id}", headers=auth_headers)
    assert res.status_code == 200


def test_supplier_cannot_create_request(client, supplier_headers):
    res = client.post(
        "/api/requests",
        json={"title": "Test", "quantity": 1},
        headers=supplier_headers,
    )
    assert res.status_code == 403
