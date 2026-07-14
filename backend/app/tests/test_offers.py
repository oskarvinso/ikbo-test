def _create_request(client, auth_headers):
    res = client.post(
        "/api/requests",
        json={"title": "Tablets", "quantity": 20},
        headers=auth_headers,
    )
    return res.get_json()["id"]


def test_create_offer(client, supplier_headers, auth_headers):
    req_id = _create_request(client, auth_headers)
    res = client.post(
        "/api/offers",
        json={"request_id": req_id, "price": 299.99, "comments": "Best price"},
        headers=supplier_headers,
    )
    assert res.status_code == 201
    assert res.get_json()["price"] == 299.99


def test_list_offers(client, supplier_headers, auth_headers):
    req_id = _create_request(client, auth_headers)
    client.post(
        "/api/offers",
        json={"request_id": req_id, "price": 199.99},
        headers=supplier_headers,
    )
    res = client.get("/api/offers", headers=supplier_headers)
    assert res.status_code == 200
    assert len(res.get_json()) >= 1


def test_accept_offer(client, supplier_headers, auth_headers):
    req_id = _create_request(client, auth_headers)
    offer_res = client.post(
        "/api/offers",
        json={"request_id": req_id, "price": 500},
        headers=supplier_headers,
    )
    offer_id = offer_res.get_json()["id"]
    res = client.post(f"/api/offers/{offer_id}/accept", headers=auth_headers)
    assert res.status_code == 200
    assert res.get_json()["status"] == "ACCEPTED"


def test_reject_offer(client, supplier_headers, auth_headers):
    req_id = _create_request(client, auth_headers)
    offer_res = client.post(
        "/api/offers",
        json={"request_id": req_id, "price": 500},
        headers=supplier_headers,
    )
    offer_id = offer_res.get_json()["id"]
    res = client.post(f"/api/offers/{offer_id}/reject", headers=auth_headers)
    assert res.status_code == 200
    assert res.get_json()["status"] == "REJECTED"


def test_counter_offer(client, supplier_headers, auth_headers):
    req_id = _create_request(client, auth_headers)
    offer_res = client.post(
        "/api/offers",
        json={"request_id": req_id, "price": 500},
        headers=supplier_headers,
    )
    offer_id = offer_res.get_json()["id"]
    res = client.post(
        f"/api/offers/{offer_id}/counter",
        json={"price": 450, "message": "Can you do 450?"},
        headers=auth_headers,
    )
    assert res.status_code == 201
    assert res.get_json()["counter_offer"]["price"] == 450


def test_supplier_cannot_accept(client, supplier_headers, auth_headers):
    req_id = _create_request(client, auth_headers)
    offer_res = client.post(
        "/api/offers",
        json={"request_id": req_id, "price": 500},
        headers=supplier_headers,
    )
    offer_id = offer_res.get_json()["id"]
    res = client.post(f"/api/offers/{offer_id}/accept", headers=supplier_headers)
    assert res.status_code == 403
