from config.database import db

class Product(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(100),nullable=False)
    description=db.Column(db.Text,nullable=True)
    price=db.Column(db.Float,nullable=False)
    stock=db.Column(db.Integer,nullable=False,default=0)
    category_id=db.Column(db.Integer,db.ForeignKey("category.id"),nullable=False)
    category=db.relationship("Category",back_populates="products")
    cart_items=db.relationship("CartItem",back_populates="product")
    order_items=db.relationship("OrderItem",back_populates="product")

    def to_dict(self):
        return {
            "id":self.id,
            "name":self.name,
            "description":self.description,
            "price":self.price,
            "stock":self.stock,
            "category_id":self.category_id
        }