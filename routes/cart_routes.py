from flask import Blueprint,request,jsonify
from flask_jwt_extended import jwt_required,get_jwt_identity,get_jwt


from services import cart_service

cart_bp=Blueprint("cart",__name__)

@cart_bp.route("/",methods=["GET"])
@jwt_required()
def get_cart():
    """
    Get cart
    ---
    tags:
      - Carts
    security:
      - Bearer: []
    parameters:
      - in: query
        name: user_id
        required: false
        schema:
          type: integer
        description: Optional user ID (Admin only)
    responses:
      200:
        description: Cart retrieved successfully
      404:
        description: Cart not found
    """
    role=get_jwt()["role"]
    current_user_id=int(get_jwt_identity())
    requested_user_id=request.args.get("user_id",type=int)
    user_id = requested_user_id if (role=="admin" and requested_user_id) else current_user_id
    cart=cart_service.get_cart(user_id)
    if isinstance(cart,tuple):
        return jsonify(cart[0]),cart[1]
    return jsonify(cart.to_dict()),200