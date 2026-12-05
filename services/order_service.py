from config.database import db
from models.order import Order
from models.cart import Cart
from models.order_item import OrderItem


def add_order(user_id):
    cart=Cart.query.filter_by(user_id=user_id).first()
    if not cart:
        return {"error":"cart not found"},404
    if not cart.cart_items:
        return {"error":"cart is empty"},400
    total_amount=sum(cart_item.quantity*cart_item.price for cart_item in cart.cart_items)

    for cart_item in cart.cart_items:
        product=cart_item.product
        if cart_item.quantity>product.stock:
            return {
                "error":f"Insufficient stock for {product.name}",
                "available_stock":product.stock
            },400
    order=Order(
        user_id=user_id,
        total_amount=total_amount,
        status="pending"
    )
    db.session.add(order)
    db.session.flush()

    for cart_item in cart.cart_items:
        order_item=OrderItem(
            order_id=order.id,
            product_id=cart_item.product_id,
            quantity=cart_item.quantity,
            price=cart_item.price
        )
        db.session.add(order_item)
        cart_item.product.stock-=cart_item.quantity

    for cart_item in cart.cart_items:
        db.session.delete(cart_item)

    db.session.delete(cart)
    db.session.commit()

    return order

def get_orders(user_id,page=None,per_page=None):
    query=Order.query
    if user_id is not None:
        query=query.filter_by(user_id=user_id)

    if page is not None and per_page is not None:
        orders=query.paginate(page=page,per_page=per_page,error_out=False)
        pagination={
            "page":orders.page,
            "per_page":orders.per_page,
            "total_orders":orders.total,
            "total_pages":orders.pages
        }
        order_list=orders.items
    else:
        pagination=None
        order_list=query.all()

    return {
        "orders": order_list,
        "pagination":pagination
    }

def get_order_by_order_id(order_id,user_id):
    if user_id is not None:
        order=Order.query.filter_by(id=order_id,user_id=user_id).first()
    else:
        order=Order.query.filter_by(id=order_id).first()
    if not order:
        return {'error':"Order not found"},404
    return order


def update_order(order_id,status):
    order=Order.query.filter_by(id=order_id).first()
    if not order:
        return {"error":"Order not found"},404

    order.status=status
    db.session.commit()

    return order

def cancel_order(order_id,user_id):
    order=Order.query.filter_by(id=order_id,user_id=user_id).first()
    if not order:
        return {"error":"Order not found"},404

    if order.status in ["shipped","delivered","cancelled"]:
        return {"error":f"Order cannot be cancelled because its status is {order.status}"},400

    for item in order.order_items:
        product=item.product
        product.stock+=item.quantity

    order.status="cancelled"
    db.session.commit()

    return order

