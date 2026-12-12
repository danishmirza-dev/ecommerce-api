def test_home_route(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.get_json() == {"message": "Ecommerce API is running"}

def test_not_found_error_handler(client):
    response = client.get("/non-existent-route")
    assert response.status_code == 404
    assert response.get_json() == {"error": "route not found"}

def test_method_not_allowed_error_handler(client):
    response = client.post("/")
    assert response.status_code == 405
    assert response.get_json() == {"error": "method not allowed"}
