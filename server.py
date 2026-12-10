from flask import Flask, jsonify, request
from flask_jwt_extended import  JWTManager
from flasgger import Swagger

from config.config import Config
from config.database import db

from routes.user_routes import user_bp
from routes.category_routes import category_bp
from routes.product_routes import product_bp
from routes.cart_routes import cart_bp
from routes.cart_items_routes import cart_item_bp
from routes.order_routes import order_bp
from routes.order_items_routes import order_items_bp

app=Flask(__name__)
app.config.from_object(Config)
db.init_app(app)
jwt=JWTManager(app)

app.register_blueprint(user_bp,url_prefix="/users")
app.register_blueprint(category_bp,url_prefix="/categories")
app.register_blueprint(product_bp,url_prefix="/products")
app.register_blueprint(cart_bp,url_prefix="/cart")
app.register_blueprint(cart_item_bp,url_prefix="/cart_items")
app.register_blueprint(order_bp,url_prefix="/orders")
app.register_blueprint(order_items_bp,url_prefix="/order_items")

Swagger(
    app,template={
        "securityDefinitions": {
            "Bearer": {
                "type":"apiKey",
                "name": "Authorization",
                "in": "header"
            }
        }
    }
)


with app.app_context():
    db.create_all()

@app.route("/")
def home():
    return {"message":"Ecommerce API is running"}

@app.errorhandler(404)
def route_not_found(error):
    return jsonify({"error":"route not found"}), 404

@app.errorhandler(405)
def method_not_allowed(error):
    return jsonify({"error":"method not allowed"}), 405

@app.errorhandler(500)
def server_error(error):
    return jsonify({"error":"internal server error"}), 500

@app.before_request
def before_request():
    print(request.path, request.method)

@app.after_request
def after_request(response):
    print(response.status_code)
    return response

if __name__=="__main__":
    app.run(debug=True)
