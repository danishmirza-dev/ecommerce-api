from config.database import db
from models.category import Category

def create_category(data):
    existing_category=Category.query.filter_by(name=data["name"]).first()
    if existing_category:
        return {"error":"category already exist"},400
    category=Category(
        name=data["name"]
    )
    db.session.add(category)
    db.session.commit()

    return category

def get_all_categories(page=None,per_page=None,sort=None,filters=None):
    query=Category.query
    if filters:
        search_filters={
            "name":Category.name
        }
        for key,column in search_filters.items():
            value=filters.get(key)
            if value:
                query=query.filter(column.ilike(f"%{value}%"))

        exact_filters={
            "id":Category.id
        }
        for key,column in exact_filters.items():
            value=filters.get(key)
            if value:
                query=query.filter(column==value)

    if sort:
        if sort.startswith("-"):
            field=sort[1:]
            column=getattr(Category,field,None)
            if column:
                query=query.order_by(column.desc())
        else:
            column=getattr(Category,sort,None)
            if column:
                query=query.order_by(column.asc())

    if page is not None and per_page is not None:
        paginated_result=query.paginate(page=page,per_page=per_page,error_out=False)
        return paginated_result
    return query.all()

def get_category_by_id(cid):
    category=Category.query.get(cid)
    if not category:
        return {'error':"category not found"},404
    return category

def update_category(cid,data):
    category=Category.query.get(cid)
    if not category:
        return {'error': "category not found"}, 404
    if "name" in data:
        existing_category=Category.query.filter_by(name=data["name"]).first()
        if existing_category and existing_category.id!=category.id:
            return {"error":"category already exist"},400

        category.name=data["name"]
        db.session.commit()
        return category

def delete_category(cid):
    category = Category.query.get(cid)
    if not category:
        return {'error': "category not found"}, 404
    if category.products:
        return {"error":"Cannot delete category because it has associated products"},400
    db.session.delete(category)
    db.session.commit()
    return None

