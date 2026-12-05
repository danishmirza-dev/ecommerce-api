from config.database import db

class CartItem(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    cart_id=db.Column(db.Integer,db.ForeignKey("cart.id"),nullable=False)
    product_id=db.Column(db.Integer,db.ForeignKey("product.id"),nullable=False)
    quantity=db.Column(db.Integer,nullable=False,default=1)
    price=db.Column(db.Float,nullable=False)
    product=db.relationship("Product",back_populates="cart_items")


    def to_dict(self):
        return {
            "id":self.id,
            "product_id":self.product_id,
            "product_name":self.product.name,
            "quantity":self.quantity,
            "price":self.price,
            "subtotal":self.price*self.quantity
        }