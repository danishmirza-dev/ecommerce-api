from config.database import db

class OrderItem(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    order_id=db.Column(db.Integer,db.ForeignKey("order.id"),nullable=False)
    product_id=db.Column(db.Integer,db.ForeignKey("product.id"),nullable=False)
    quantity=db.Column(db.Integer,nullable=False)
    price=db.Column(db.Float,nullable=False)
    order=db.relationship("Order",back_populates="order_items")
    product=db.relationship("Product",back_populates="order_items")

    def to_dict(self):
        return {
            "id":self.id,
            "product_id":self.product_id,
            "product_name":self.product.name,
            "quantity":self.quantity,
            "price":self.price,
            "sub_total":self.price*self.quantity
        }