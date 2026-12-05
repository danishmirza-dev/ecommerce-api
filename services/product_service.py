from config.database import db
from models.product import Product
from models.category import Category

def create_product(data):
    existing_product=Product.query.filter_by(name=data["name"]).first()
    if existing_product:
        return {"error":"product already exist"},400
    category=Category.query.get(data["category_id"])
    if not category:
        return {"error":"category not found"},404
    product=Product(
        name=data["name"],
        description=data["description"],
        price=data["price"],
        stock=data['stock'],
        category_id=data["category_id"]
    )

    db.session.add(product)
    db.session.commit()
    return product

def get_products(page=None,per_page=None,sort=None,filters=None):
    query=Product.query
    if filters:
        search_filters={
            "name":Product.name
        }
        for key,column in search_filters.items():
            value=filters.get(key)
            if value:
                query=query.filter(column.ilike(f"%{value}%"))

        exact_filters={
            "id":Product.id,
            "category_id":Product.category_id
        }

        for key,column in exact_filters.items():
            value=filters.get(key)
            if value:
                query=query.filter(column==value)

    if sort:
        if sort.startswith("-"):
            field=sort[1:]
            column=getattr(Product,field,None)
            if column:
                query=query.order_by(column.desc())
        else:
            column=getattr(Product,sort,None)
            if column:
                query=query.order_by(column.asc())

    if page is not None and per_page is not None:
        paginated_result=query.paginate(page=page,per_page=per_page,error_out=False)
        return paginated_result
    return query.all()

def get_product_by_id(pid):
    product=Product.query.get(pid)
    if not product:
        return {"error":"Product not found"},404
    return product

def update_product(pid,data):
    product = Product.query.get(pid)
    if not product:
        return {"error":"product not found"}, 404

    if "name" in data:
        existing_product=Product.query.filter_by(name=data["name"]).first()
        if existing_product and existing_product.id!=product.id:
            return {"error":"product already exists"},400
        product.name=data["name"]

    if "description" in data:
        product.description=data["description"]

    if "price" in data:
        product.price=data["price"]

    if "stock" in data:
        product.stock=data["stock"]

    if "category_id" in data:
        category=Category.query.get(data["category_id"])
        if not category:
            return {"error":"category not found"},404
        product.category_id=data["category_id"]
    db.session.commit()
    return product

def delete_product(pid):
    product=Product.query.get(pid)
    if not product:
        return {"error":"product not found"}, 404
    db.session.delete(product)
    db.session.commit()
    return None

