from flask import Blueprint,request,jsonify
from flask_jwt_extended import jwt_required,get_jwt


from utils.validation import validate_create_product,validate_update_product
from services import product_service

product_bp=Blueprint("product",__name__)

@product_bp.route("/",methods=["POST"])
@jwt_required()
def add_product():
    """
    Add a new product
    ---
    tags:
      - Products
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
            description:
              type: string
            price:
              type: number
            stock:
              type: integer
            category_id:
              type: integer
    responses:
      201:
        description: Product created successfully
      400:
        description: Invalid data or product already exist
      403:
        description: Admin access required
    """
    role=get_jwt()["role"]
    if role!="admin":
        return jsonify({"error":"Admin access required"}),403

    data=request.get_json()
    error=validate_create_product(data)
    if error:
        return jsonify({"error":error}),400
    product=product_service.create_product(data)
    if isinstance(product,tuple):
        return jsonify(product[0]),product[1]
    return jsonify(product.to_dict()),201

@product_bp.route("/",methods=["GET"])
@jwt_required()
def get_products():
    """
    Get all products
    ---
    tags:
      - Products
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
          description: Number of products per page

      - in: query
        name: sort
        required: false
        schema:
          type: string
          description: Sort products

      - in: query
        name: name
        required: false
        schema:
          type: string
          description: Filter products by name

      - in: query
        name: id
        required: false
        schema:
          type: integer
          description: Filter products by ID

      - in: query
        name: category_id
        required: false
        schema:
          type: integer
          description: Filter products by category ID
    responses:
      200:
        description: Products retrieved successfully
      400:
        description: Invalid filter value
    """
    page=request.args.get("page",type=int)
    per_page=request.args.get("per_page",type=int)
    sort=request.args.get("sort")

    filters=request.args.to_dict()
    if "id" in filters:
        try:
            filters["id"]= int(filters["id"])
        except ValueError:
            return jsonify({"error":"Enter valid product ID"}),400
    if "category_id" in filters:
        try:
            filters["category_id"]=int(filters["category_id"])
        except ValueError:
            return jsonify({"error":"Enter a valid category ID"})

    products=product_service.get_products(page=page,per_page=per_page,sort=sort,filters=filters)

    if page is not None and per_page is not None:
        return jsonify({
            "page":products.page,
            "total":products.total,
            "pages":products.pages,
            "products":[product.to_dict() for product in products.items]
        }),200

    return jsonify([
        product.to_dict() for product in products
    ]),200

@product_bp.route("/<int:pid>",methods=["GET"])
@jwt_required()
def get_product_by_id(pid):
    """
    Get product by ID
    ---
    tags:
      - Products
    security:
      - Bearer: []
    parameters:
      - in: path
        name: pid
        required: true
        schema:
          type: integer
    responses:
      200:
        description: Product retrieved successfully
      404:
        description: Product not found
    """
    product=product_service.get_product_by_id(pid)
    if isinstance(product,tuple):
        return jsonify(product[0]),product[1]
    return jsonify(product.to_dict()),200

@product_bp.route("/<int:pid>",methods=["PUT"])
@jwt_required()
def update_product(pid):
    """
    Update product by ID
    ---
    tags:
      - Products
    security:
      - Bearer: []
    parameters:
      - in: path
        name: pid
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
            description:
              type: string
            price:
              type: integer
            stock:
              type: integer
            category_id:
              type: integer
    responses:
      200:
        description: Product updated successfully
      400:
        description: Product already exist
      403:
        description: Admin access required
      404:
        description: Product not found
    """
    role=get_jwt()["role"]
    if role!="admin":
        return jsonify({"error":"Admin access required"}),403
    data=request.get_json()
    error=validate_update_product(data)
    if error:
        return jsonify({"error":error}),400
    product=product_service.update_product(pid,data)
    if isinstance(product,tuple):
        return jsonify(product[0]),product[1]
    return jsonify(product.to_dict()),200

@product_bp.route("/<int:pid>",methods=["DELETE"])
@jwt_required()
def delete_product(pid):
    """
    Delete product by ID
    ---
    tags:
      - Products
    security:
      - Bearer: []
    parameters:
      - in: path
        name: pid
        required: true
        schema:
          type: integer
    responses:
      200:
        description: Product deleted successfully
      403:
        description: Admin access required
      404:
        description: Product not found
    """
    role = get_jwt()["role"]
    if role != "admin":
        return jsonify({"error": "Admin access required"}), 403
    result=product_service.delete_product(pid)
    if isinstance(result,tuple):
        return jsonify(result[0]),result[1]
    return jsonify({"message":"Product deleted successfully"}),200