from flask import Blueprint,request,jsonify
from flask_jwt_extended import jwt_required,get_jwt,get_jwt_identity

from services import cart_item_service
from utils.validation import validate_create_cart_item,validate_update_cart_item

cart_item_bp=Blueprint("cart_item",__name__)

@cart_item_bp.route("/",methods=["POST"])
@jwt_required()
def add_cart_item():
    """
    Add a product to cart
    ---
    tags:
      - Cart items
    security:
      - Bearer: []
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          properties:
            product_id:
              type: integer
            quantity:
              type: integer
    responses:
      201:
        description: Cart item added successfully
      400:
        description: Invalid request
      404:
        description: Product or cart not found
    """
    user_id=int(get_jwt_identity())
    data=request.get_json()
    error=validate_create_cart_item(data)
    if error:
        return jsonify({"error":error}),400
    cart_item=cart_item_service.add_cart_item(user_id,data["product_id"],data["quantity"])
    if isinstance(cart_item,tuple):
        return jsonify(cart_item[0]),cart_item[1]
    return jsonify(cart_item.to_dict()),201

@cart_item_bp.route("/",methods=["GET"])
@jwt_required()
def get_cart_item():
    """
    Get cart items
    ---
    tags:
      - Cart items
    security:
      - Bearer: []

    responses:
      200:
        description: Cart items retrieved successfully
      404:
        description: Cart not found
    """
    user_id=int(get_jwt_identity())
    cart_items=cart_item_service.get_cart_item(user_id)
    if isinstance(cart_items,tuple):
        return jsonify(cart_items[0]),cart_items[1]
    return jsonify([item.to_dict() for item in cart_items]),200

@cart_item_bp.route("/<int:cart_item_id>",methods=["PUT"])
@jwt_required()
def update_cart_item(cart_item_id):
    """
    Update cart item
    ---
    tags:
      - Cart items
    security:
      - Bearer: []
    parameters:
      - in: path
        name: cart_item_id
        required: true
        schema:
          type: integer

      - in: body
        name: body
        required: true
        schema:
          type: object
          properties:
            quantity:
              type: integer
    responses:
      200:
        description: Cart item updated successfully
      400:
        description:  Invalid request
      404:
        description: Cart item or product not found
    """
    user_id=int(get_jwt_identity())
    data=request.get_json()
    error=validate_update_cart_item(data)
    if error:
        return jsonify({"error":error}),400
    cart_item=cart_item_service.update_cart_item(user_id,cart_item_id,data["quantity"])
    if isinstance(cart_item,tuple):
        return jsonify(cart_item[0]),cart_item[1]
    return jsonify(cart_item.to_dict()),200

@cart_item_bp.route("/<int:cart_item_id>",methods=["DELETE"])
@jwt_required()
def delete_cart_item(cart_item_id):
    """
    Delete cart item
    ---
    tags:
      - Cart items
    security:
      - Bearer: []
    parameters:
      - in: path
        name: cart_item_id
        required: true
        schema:
          type: integer
    responses:
      200:
        description: Cart item deleted successfully
      404:
        description: Cart item not found
    """
    user_id=int(get_jwt_identity())
    result=cart_item_service.delete_cart_item(user_id, cart_item_id)
    if isinstance(result,tuple):
        return jsonify(result[0]),result[1]
    return jsonify({"message":"Cart item deleted successfully"}),200