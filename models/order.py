from config.database import db

class Order(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    user_id=db.Column(db.Integer,db.ForeignKey("user.id"),nullable=False)
    total_amount=db.Column(db.Float,nullable=False)
    status=db.Column(db.String(50),nullable=False,default="pending")
    order_items=db.relationship("OrderItem",back_populates="order",lazy=True,cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "order_id":self.id,
            "user_id":self.user_id,
            "total_amount":self.total_amount,
            "status":self.status,
            "order_items":[item.to_dict() for item in self.order_items]
        }