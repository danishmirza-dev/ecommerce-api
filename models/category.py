from config.database import db

class Category(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(100),unique=True,nullable=False)
    products=db.relationship("Product",back_populates="category")

    def to_dict(self):
        return {
            "id":self.id,
            "name":self.name
        }