from models.cart import Cart
from models.cart_item import CartItem
from models.product import Product
from models.user import User
from config.database import db

def add_cart_item(user_id,product_id,quantity):
    user=User.query.get(user_id)
    if not user:
        return {"error":"User not found"},404
    cart=Cart.query.filter_by(user_id=user_id).first()
    if not cart:
        cart=Cart(user_id=user_id)
        db.session.add(cart)
        db.session.flush()

    product=Product.query.get(product_id)
    if not product:
        return {"error":"product not found"},404
    cart_item=CartItem.query.filter_by(cart_id=cart.id,product_id=product.id).first()
    current_quantity=cart_item.quantity if cart_item else 0
    requested_quantity=current_quantity+quantity
    available_stock=product.stock-current_quantity
    if requested_quantity > product.stock:
        return {
            "error":"insufficient stock",
            "available_stock":available_stock,
            "quantity_in_cart":current_quantity
        },400

    if cart_item:
        cart_item.quantity=requested_quantity
    else:
        cart_item=CartItem(
            cart_id=cart.id,
            product_id=product.id,
            quantity=quantity,
            price=product.price
        )
        db.session.add(cart_item)
    db.session.commit()
    return cart_item

def get_cart_item(user_id):
    cart=Cart.query.filter_by(user_id=user_id).first()
    if not cart:
        return {"error":"cart not found"},404
    cart_items=CartItem.query.filter_by(cart_id=cart.id).all()
    return cart_items

def update_cart_item(user_id,cart_item_id,quantity):
    cart=Cart.query.filter_by(user_id=user_id).first()
    if not cart:
        return {"error":"cart not found"},404
    cart_item=CartItem.query.filter_by(id=cart_item_id,cart_id=cart.id).first()
    if not cart_item:
        return {"error":"cart item not found"},404

    if quantity>cart_item.product.stock:
        return {
            "error":"Insufficient stock",
            "available_stock":cart_item.product.stock,
            "requested_quantity":quantity
        },400
    cart_item.quantity=quantity
    db.session.commit()
    return cart_item

def delete_cart_item(user_id,cart_item_id):
    cart=Cart.query.filter_by(user_id=user_id).first()
    if not cart:
        return {"error":"cart not found"},404
    cart_item=CartItem.query.filter_by(id=cart_item_id,cart_id=cart.id).first()
    if not cart_item:
        return {"error":"cart item not found"},404
    db.session.delete(cart_item)
    db.session.commit()
    return None