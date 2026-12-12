from server import app
from config.database import db
from models.user import User

def test_admin_create_product_and_customer_place_order(client):
    client.post("/users/", json={
        "name": "Admin User",
        "email": "admin@example.com",
        "password": "Password@123"
    })
    with app.app_context():
         admin = User.query.filter_by(email="admin@example.com").first()
         admin.role = "admin"
         db.session.commit()

    admin_login = client.post("/users/login", json={
        "email": "admin@example.com",
        "password": "Password@123"
    })
    admin_token = admin_login.get_json()["access_token"]
    admin_headers = {"Authorization": f"Bearer {admin_token}"}

    cat_res = client.post("/categories/", json={"name": "Electronics"}, headers=admin_headers)
    assert cat_res.status_code == 201

    prod_res = client.post("/products/", json={
        "name": "Wireless Headphones",
        "description": "Noise cancelling headphones",
        "price": 699,
        "stock": 50,
        "category_id": 1
    }, headers=admin_headers)
    assert prod_res.status_code == 201

    client.post("/users/", json={
        "name": "Buyer User",
        "email": "buyer@example.com",
        "password": "Password@123"
    })
    buyer_login = client.post("/users/login", json={
        "email": "buyer@example.com",
        "password": "Password@123"
    })
    buyer_token = buyer_login.get_json()["access_token"]
    buyer_headers = {"Authorization": f"Bearer {buyer_token}"}

    cart_res = client.post("/cart_items/", json={
        "product_id": 1,
        "quantity": 2
    }, headers=buyer_headers)
    assert cart_res.status_code == 201

    order_res = client.post("/orders/", headers=buyer_headers)
    assert order_res.status_code == 201

    order_list = client.get("/orders/", headers=buyer_headers)
    assert order_list.status_code == 200
