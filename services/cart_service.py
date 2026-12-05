from models.cart import Cart

def get_cart(user_id):
    cart=Cart.query.filter_by(user_id=user_id).first()
    if not cart:
        return {"error":"cart not found"},404
    return cart