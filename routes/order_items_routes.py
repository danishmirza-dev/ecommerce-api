from flask import Blueprint,jsonify
from flask_jwt_extended import jwt_required,get_jwt_identity,get_jwt
from services import order_items_service

order_items_bp=Blueprint("order_items",__name__)

@order_items_bp.route("/<int:order_id>",methods=["GET"])
@jwt_required()
def get_order_items(order_id):
    """
    Get all order items
    ---
    tags:
      - Order items
    security:
      - Bearer: []
    parameters:
      - in: path
        name: order_id
        required: true
        schema:
          type: object
    responses:
      200:
        description: Order items retrieved successfully
      404:
        description: Order not found
    """
    role=get_jwt()["role"]
    user_id = None if role=="admin" else int(get_jwt_identity())
    order_items=order_items_service.get_order_items(order_id, user_id)
    if isinstance(order_items,tuple):
        return jsonify(order_items[0]),order_items[1]
    return jsonify({
        "order_items":[item.to_dict() for item in order_items]
    }), 200