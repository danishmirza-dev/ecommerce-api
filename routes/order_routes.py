from flask import Blueprint,request,jsonify
from flask_jwt_extended import jwt_required,get_jwt_identity,get_jwt

from services import order_service
from utils.validation import validate_update_order

order_bp=Blueprint("order",__name__)

@order_bp.route("/",methods=["POST"])
@jwt_required()
def add_order():
    """
    Place a new Order
    ---
    tags:
      - Orders
    security:
      - Bearer: []
    responses:
      201:
        description: Order placed successfully
      400:
        description: Unable to place order
      404:
        description: Cart or product not found
    """
    user_id=int(get_jwt_identity())
    order=order_service.add_order(user_id)
    if isinstance(order,tuple):
        return jsonify(order[0]),order[1]
    return jsonify({
        "message":"Order placed successfully",
        "order":order.to_dict()
    }),201

@order_bp.route("/",methods=["GET"])
@jwt_required()
def get_orders():
    """
    Get all orders
    ---
    tags:
      - Orders
    security:
      - Bearer: []
    parameters:
      - in: query
        name: page
        required: false
        schema:
          type: integer
          description: Page number

      - in: query
        name: per_page
        required: false
        schema:
          type: integer
          description: Number of orders per page
    responses:
      200:
        description: Orders retrieved successfully
    """
    role=get_jwt()["role"]
    user_id = None if role=="admin" else int(get_jwt_identity())
    page=request.args.get("page",type=int)
    per_page=request.args.get("per_page",type=int)

    orders=order_service.get_orders(user_id,page=page,per_page=per_page)

    return jsonify({
            "orders":[order.to_dict() for order in orders["orders"]],
            "pagination":orders["pagination"]
        }),200

@order_bp.route("/<int:order_id>",methods=["GET"])
@jwt_required()
def get_order_by_id(order_id):
    """
    Get order by ID
    ---
    tags:
      - Orders
    security:
      - Bearer: []
    parameters:
      - in: path
        name: order_id
        required: true
        schema:
          type: integer
    responses:
      200:
        description: Order retrieved successfully
      404:
        description: Order not found
    """
    role=get_jwt()["role"]
    user_id = None if role=="admin" else int(get_jwt_identity())
    order=order_service.get_order_by_order_id(order_id,user_id)
    if isinstance(order,tuple):
        return jsonify(order[0]),order[1]
    return jsonify(order.to_dict()),200

@order_bp.route("/<int:order_id>",methods=["PUT"])
@jwt_required()
def update_order(order_id):
    """
    Update order by ID
    ---
    tags:
      - Orders
    security:
      - Bearer: []
    parameters:
      - in: path
        name: order_id
        required: true
        schema:
          type: integer

      - in: body
        name: body
        required: true
        schema:
          type: object
          properties:
            status:
              type: string
    responses:
      200:
        description: Order updated successfully
      400:
        description:  Invalid request
      403:
        description: Admin access required
      404:
        description: Order not found
    """
    role=get_jwt()["role"]
    if role!= "admin":
        return jsonify({"error":"Admin access required"}),403

    data=request.get_json()
    error=validate_update_order(data)
    if error:
        return jsonify({"error":error}),400
    order=order_service.update_order(order_id,data["status"])
    if isinstance(order,tuple):
        return jsonify(order[0]),order[1]
    return jsonify({
        "message":"Order updated successfully",
        "order":order.to_dict()
    }),200

@order_bp.route("/<int:order_id>",methods=["DELETE"])
@jwt_required()
def cancel_order(order_id):
    """
    Cancel an order
    ---
    tags:
      - Orders
    security:
      - Bearer: []
    parameters:
      - in: path
        name: order_id
        required: true
        schema:
          type: integer
    responses:
      200:
        description: Order deleted successfully
      404:
        description: Order not found
    """
    user_id=int(get_jwt_identity())
    order=order_service.cancel_order(order_id,user_id)
    if isinstance(order,tuple):
        return jsonify(order[0]),order[1]
    return jsonify({
        "message":"Order deleted successfully",
        "order":order
    }),200