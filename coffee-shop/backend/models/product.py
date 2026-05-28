from datetime import datetime
from . import db

class Product(db.Model):
    __tablename__ = 'Products'
    
    Id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    Name = db.Column(db.NVARCHAR(255), nullable=False)
    Price = db.Column(db.Numeric(18, 2), nullable=False)
    Description = db.Column(db.NVARCHAR(None), nullable=True) # NVARCHAR(MAX) in SQL Server maps to NVARCHAR(None) or db.Text / db.NVARCHAR
    Image_URL = db.Column(db.NVARCHAR(500), nullable=True)
    Category_Id = db.Column(db.Integer, db.ForeignKey('Categories.Id', ondelete='SET NULL'), nullable=True)
    Status = db.Column(db.NVARCHAR(50), nullable=False, default='Còn hàng')
    Created_At = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.Id,
            'name': self.Name,
            'price': float(self.Price),
            'description': self.Description or '',
            'image_url': self.Image_URL or '',
            'category_id': self.Category_Id,
            'category_name': self.category.Name if self.category else 'Không xác định',
            'status': self.Status,
            'created_at': self.Created_At.strftime('%Y-%m-%d %H:%M:%S') if self.Created_At else None
        }
