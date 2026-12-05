from  models.order import Order

def get_order_items(order_id,user_id):
    if user_id is None:
        order=Order.query.filter_by(id=order_id,user_id=user_id).first()
    else:
        order=Order.query.filter_by(id=order_id).first()
    if not order:
        return {"error":"Order not found"},404

    return order.order_items