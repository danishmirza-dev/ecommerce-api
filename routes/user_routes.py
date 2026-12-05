from flask import Blueprint,request,jsonify
from flask_jwt_extended import jwt_required,get_jwt_identity,get_jwt

from services import user_service
from utils.validation import validate_create_user, validate_login_user,validate_update_user

user_bp=Blueprint("user",__name__)

@user_bp.route("/",methods=["POST"])
def register_user():
    """
    Register a new user
    ---
    tags:
      - Users
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - name
            - email
            - password
          properties:
            name:
              type: string
            email:
              type: string
            password:
              type: string
    responses:
      201:
        description: User registered successfully
      400:
       description: Invalid data or user already exist

    """

    data=request.get_json()
    error=validate_create_user(data)
    if error:
        return jsonify({"error":error}),400
    result=user_service.create_user(data)
    if isinstance(result,tuple):
        return jsonify(result[0]),result[1]
    return jsonify(result.to_dict()),201

@user_bp.route("/login",methods=["POST"])
def login_user():
    """
    Login user and generate access token and refresh token
    ---
    tags:
      - Users
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - email
            - password
          properties:
            email:
              type: string
            password:
              type: string
    responses:
      200:
        description: Login successful
      401:
        description: Invalid email or password
      404:
        description: User not found
    """
    data=request.get_json()
    error=validate_login_user(data)
    if error:
        return jsonify({"error":error}),400
    result=user_service.login(data)
    if isinstance(result,tuple):
        return jsonify(result[0]),result[1]
    return jsonify(result),200

@user_bp.route("/refresh",methods=["POST"])
@jwt_required(refresh=True)
def refresh_access_token():
    """
    Generate new access token using refresh token
    ---
    tags:
     - Users
    parameters:
      - in: header
        name: Authorization
        type: string
        required: true
        description: Enter Bearer followed by refresh token
    responses:
      200:
        description: New access token generated
      401:
        description: Invalid or missing refresh token
      404:
        description: User not found
    """
    user_id=get_jwt_identity()
    result=user_service.refresh(user_id)
    if isinstance(result,tuple):
        return jsonify(result[0]),result[1]
    return jsonify(result),200

@user_bp.route("/",methods=["GET"])
@jwt_required()
def get_users():
    """
    Get all users
    ---
    tags:
      - Users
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
        description: Number of users per page
      - in: query
        name: sort
        required: false
        schema:
          type: string
        description: Sort users
      - in: query
        name: id
        required: false
        schema:
          type: integer
        description: Filter users by ID
      - in: query
        name: name
        required: false
        schema:
          type: string
        description: Filter users by name
      - in: query
        name: email
        required: false
        schema:
          type: string
        description: Filter users by email
    responses:
      200:
        description: Users retrieved successfully
      403:
        description: Admin access required
    """
    role=get_jwt()["role"]
    if role!="admin":
        return jsonify({"message":"Admin access required"}),403
    page=request.args.get("page",type=int)
    per_page=request.args.get("per_page",type=int)
    sort=request.args.get("sort")

    filters=request.args.to_dict()

    if "id" in filters:
        try:
            filters["id"]=int(filters["id"])
        except ValueError:
            return jsonify({"error":"Enter a valid ID"}),400

    users=user_service.get_all_users(page=page,per_page=per_page,sort=sort,filters=filters)

    if page is not None and per_page is not None:
        return jsonify({
            "page":users.page,
            "total":users.total,
            "pages":users.pages,
            "users":[user.to_dict() for user in users.items]
        }),200
    return jsonify([user.to_dict() for user in users]),200

@user_bp.route("/<int:uid>",methods=["GET"])
@jwt_required()
def get_user_by_id(uid):
    """
    Get User by ID
    ---
    tags:
      - Users
    security:
      - Bearer: []
    parameters:
      - in: path
        name: uid
        required: true
        schema:
          type: integer
    responses:
      200:
        description: User retrieved successfully
      403:
        description: Unauthorized access
      404:
        description: User not found
    """
    role=get_jwt()["role"]
    user_id=get_jwt_identity()
    if role!="admin" and user_id!=str(uid):
        return jsonify({"message":"Unauthorized access"}),403

    user=user_service.get_user_by_id(uid)
    if isinstance(user,tuple):
        return jsonify(user[0]),user[1]

    return jsonify(user.to_dict()),200

@user_bp.route("/<int:uid>",methods=["PUT"])
@jwt_required()
def update_user(uid):
    """
    Update user by ID
    ---
    tags:
      - Users
    security:
      - Bearer: []
    parameters:
      - in: path
        name: uid
        required: true
        type: integer

      - in: body
        name: body
        required: true
        schema:
          type: object
          properties:
            name:
              type: string
            email:
              type: string
            password:
              type: string
    responses:
      200:
        description: User updated successfully
      400:
        description: Invalid data
      403:
        description: Unauthorized access
      404:
        description: User not found
    """
    role=get_jwt()["role"]
    user_id=get_jwt_identity()
    if role!="admin" and user_id!=str(uid):
        return jsonify({"message":"Unauthorized access"}),403

    data=request.get_json()
    error=validate_update_user(data)
    if error:
        return jsonify({"error":error}),400
    result,info=user_service.update_user(uid,data)
    if isinstance(result,dict):
        return jsonify(result),info
    response=result.to_dict()
    response["message"]=info
    return jsonify(response),200

@user_bp.route("/<int:uid>",methods=["DELETE"])
@jwt_required()
def delete_user(uid):
    """
    Delete User by ID
    ---
    tags:
      - Users
    security:
      - Bearer: []
    parameters:
      - in: path
        name: uid
        required: true
        schema:
          type: integer
    responses:
      200:
        description: User deleted successfully
      403:
        description: Unauthorized access
      404:
        description: User not found
    """
    role=get_jwt()["role"]
    user_id=get_jwt_identity()
    if role!="admin" and user_id!=str(uid):
        return jsonify({"message":"Unauthorized access"}),403

    result=user_service.delete_user(uid)
    if isinstance(result,tuple):
        return jsonify(result[0]),result[1]
    return jsonify({"message":"User successfully deleted"}), 200



