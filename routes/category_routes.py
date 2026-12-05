from flask import Blueprint,jsonify,request
from flask_jwt_extended import jwt_required,get_jwt
from services import category_service
from utils.validation import validate_create_category,validate_update_category

category_bp=Blueprint("category",__name__)

@category_bp.route("/",methods=["POST"])
@jwt_required()
def add_category():
    """
    Add a new category
    ---
    tags:
      - Categories
    security:
      - Bearer: []
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          properties:
            name:
              type: string
    responses:
      201:
        description: Category created successfully
      400:
        description: Invalid data
      403:
        description: Admin access required
    """
    role=get_jwt()["role"]
    if role!="admin":
        return jsonify({"error":"Admin access required"}),403

    data=request.get_json()
    error=validate_create_category(data)
    if error:
        return jsonify({"error":error}),400
    category=category_service.create_category(data)
    if isinstance(category,tuple):
        return jsonify(category[0]),category[1]
    return jsonify(category.to_dict()),201

@category_bp.route("/",methods=["GET"])
@jwt_required()
def get_categories():
    """
    Get all categories
    ---
    tags:
      - Categories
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
          description: Number of categories per page

      - in: query
        name: sort
        required: false
        schema:
          type: string
          description: Sort categories

      - in: query
        name: name
        required: false
        schema:
          type: string
          description: Filter categories by name

      - in: query
        name: id
        required: false
        schema:
          type: integer
          description: Filter categories by ID
    responses:
      200:
        description: Categories retrieved successfully
      400:
        description: Invalid Category ID
    """
    page=request.args.get("page",type=int)
    per_page=request.args.get("per_page",type=int)
    sort=request.args.get("sort")

    filters=request.args.to_dict()

    if "id" in filters:
        try:
            filters["id"]=int(filters["id"])
        except ValueError:
            return jsonify({"error":"Enter a valid ID"}),400

    categories=category_service.get_all_categories(page=page,per_page=per_page,sort=sort,filters=filters)

    if page is not None and per_page is not None:
        return jsonify({
            "page":categories.page,
            "total":categories.total,
            "pages":categories.total,
            "categories":[
                category.to_dict() for category in categories.items
            ]
        }),200
    return jsonify([
        category.to_dict() for category in categories
    ]),200

@category_bp.route("/<int:cid>",methods=["GET"])
@jwt_required()
def get_category_by_id(cid):
    """
    Get category by ID
    ---
    tags:
      - Categories
    security:
      - Bearer: []
    parameters:
      - in: path
        name: cid
        required: true
        schema:
          type: integer
    responses:
      200:
        description: Category retrieved successfully
      404:
        description: Category not found
    """
    category=category_service.get_category_by_id(cid)

    if isinstance(category,tuple):
        return jsonify(category[0]),category[1]

    return jsonify(category.to_dict()),200

@category_bp.route("/<int:cid>",methods=["PUT"])
@jwt_required()
def update_category(cid):
    """
    Update category by ID
    ---
    tags:
      - Categories
    security:
      - Bearer: []
    parameters:
      - in: path
        name: cid
        required: true
        schema:
          type: integer

      - in: body
        name: body
        required: true
        schema:
          type: object
          properties:
            name:
              type: string
    responses:
      200:
        description: Category updated successfully
      400:
        description: Category already exist
      403:
        description: Admin access required
      404:
        description: Category not found
    """
    role=get_jwt()["role"]
    if role!="admin":
        return jsonify({"error":"Admin access required"}),403
    data=request.get_json()
    error=validate_update_category(data)
    if error:
        return jsonify({"error":error}),400

    category=category_service.update_category(cid,data)
    if isinstance(category,tuple):
        return jsonify(category[0]),category[1]
    return jsonify(category.to_dict()),200

@category_bp.route("/<int:cid>",methods=["DELETE"])
@jwt_required()
def delete_category(cid):
    """
    Delete category by ID
    ---
    tags:
      - Categories
    security:
      - Bearer: []
    parameters:
      - in: path
        name: cid
        required: true
        schema:
          type: integer
    responses:
      200:
        description: Category deleted successfully
      403:
        description: Admin access required
      404:
        description: Category not found
    """
    role=get_jwt()["role"]
    if role!="admin":
        return jsonify({"error":"Admin access required"}),403
    result=category_service.delete_category(cid)
    if isinstance(result,tuple):
        return jsonify(result[0]),result[1]
    return jsonify({"message":"Category deleted successfully"}),200