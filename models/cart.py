from config.database import db

class Cart(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    user_id=db.Column(db.Integer,db.ForeignKey("user.id"),unique=True,nullable=False)
    cart_items=db.relationship("CartItem")

    def to_dict(self):
        items=[item.to_dict() for item in self.cart_items]
        return {
            "cart_id":self.id,
            "user_id":self.user_id,
            "items":items,
            "total_amount":sum(item["subtotal"] for item in items)
        }