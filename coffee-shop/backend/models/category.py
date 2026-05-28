from . import db

class Category(db.Model):
    __tablename__ = 'Categories'
    
    Id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    Name = db.Column(db.NVARCHAR(100), nullable=False)
    
    # Relationship to Product model
    products = db.relationship('Product', backref='category', lazy=True)
    
    def to_dict(self):
        return {
            'id': self.Id,
            'name': self.Name
        }
