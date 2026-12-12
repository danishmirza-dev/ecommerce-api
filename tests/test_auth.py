def test_register_and_login_user(client):
    register_payload = {
        "name": "Test User",
        "email": "testuser@example.com",
        "password": "Password@123"
    }
    res_register = client.post("users/", json=register_payload)
    assert res_register.status_code == 201

    res_duplicate = client.post("/users/", json=register_payload)
    assert res_duplicate.status_code == 400

    res_login = client.post("/users/login", json={
        "email": "testuser@example.com",
        "password": "Password@123"
    })
    assert res_login.status_code == 200
    data = res_login.get_json()
    assert "access_token" in data

def test_customer_cannot_create_category(client):
    client.post("/users/", json={
        "name": "Customer User",
        "email": "customer@example.com",
        "password": "Password@123"
    })
    login_res = client.post("/users/login", json={
        "email": "customer@example.com",
        "password": "Password@123"
    })
    token = login_res.get_json()["access_token"]

    res = client.post(
        "/categories/",
        json={"name": "Electronics"},
        headers={"Authorization": f"Bearer {token}"}
    )
    assert res.status_code == 403
