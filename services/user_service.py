from config.database import db
from models.order import Order
from models.user import User
from models.cart import Cart
from models.cart_item import CartItem
from werkzeug.security import generate_password_hash,check_password_hash
from flask_jwt_extended import create_access_token,create_refresh_token

def create_user(data):
    existing_user=User.query.filter_by(email=data["email"]).first()
    if existing_user:
        return {"error":"user already exist"},400
    user=User(
        name=data["name"],
        email=data["email"],
        password=generate_password_hash(data["password"])
    )

    db.session.add(user)
    db.session.flush()

    cart=Cart(user_id=user.id)
    db.session.add(cart)


    db.session.commit()
    return user

def get_all_users(page=None,per_page=None,sort=None,filters=None):
    query=User.query
    if filters:
        search_filters={"name":User.name}
        exact_filters={
            "id":User.id,
            "email":User.email
        }

        for key,column in search_filters.items():
            value=filters.get(key)
            if value:
                query=query.filter(column.ilike(f"%{value}%"))
        for key,column in exact_filters.items():
            value=filters.get(key)
            if value:
                query=query.filter(column==value)
    if sort:
        if sort.startswith("-"):
            field=sort[1:]
            column=getattr(User,field,None)
            if column:
                query=query.order_by(column.desc())
        else:
            column=getattr(User,sort,None)
            if column:
                query=query.order_by(column.asc())

    if page is not None and per_page is not None:
        paginated_result=query.paginate(page=page,per_page=per_page,error_out=False)
        return paginated_result

    return query.all()

def get_user_by_id(uid):
    user=User.query.get(uid)
    if not user:
        return {"error":"user not found"},404
    return user

def update_user(uid,data):
    user=User.query.get(uid)
    if not user:
        return {"error":"user not found"},404
    changes=[]
    if "email" in data:
        existing_user=User.query.filter_by(email=data["email"]).first()
        if existing_user and existing_user.id!=user.id:
            return {"error":"email already exist"},400
        user.email=data["email"]
        changes.append("email")

    if "name" in data:
        user.name=data["name"]
        changes.append("name")

    if "password" in data:
        user.password=generate_password_hash(data["password"])
        changes.append("password")

    db.session.commit()
    return user, f"{', '.join(changes)} updated successfully"

def delete_user(uid):
    user = User.query.get(uid)
    if not user:
        return {"error": "user not found"}, 404

    orders=Order.query.filter_by(user_id=user.id).first()
    if orders:
        return {"message":"Cannot delete user with existing orders"},400

    cart= Cart.query.filter_by(user_id=user.id).first()
    if cart:
        CartItem.query.filter_by(cart_id=cart.id).delete()
        db.session.delete(cart)

    db.session.delete(user)
    db.session.commit()

    return None

def login(data):
    user=User.query.filter_by(email=data["email"]).first()
    if not user:
        return {"error":"user not found"},404
    if not check_password_hash(user.password,data["password"]):
        return {'error':"Invalid password"},401
    access_token=create_access_token(
        identity=str(user.id),
        additional_claims={"role":user.role}
    )
    refresh_token=create_refresh_token(
        identity=str(user.id),
        additional_claims={"role":user.role}
    )
    return {"access_token":access_token,"refresh_token":refresh_token}

def refresh(user_id):
    user=User.query.get(user_id)
    if not user:
        return {"error":"user not found"},404
    new_access_token=create_access_token(
        identity=str(user_id),
        additional_claims={"role":user.role}
    )
    return {"new_access_token":new_access_token}


