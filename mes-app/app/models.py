from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class ProductionLine(db.Model):
    __tablename__ = 'production_lines'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)

    def __repr__(self):
        return f'<ProductionLine {self.name}>'

class Product(db.Model):
    __tablename__ = 'products'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    description = db.Column(db.Text, nullable=True)

    def __repr__(self):
        return f'<Product {self.name}>'

class WorkOrder(db.Model):
    __tablename__ = 'work_orders'
    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey('products.id'), nullable=False)
    production_line_id = db.Column(db.Integer, db.ForeignKey('production_lines.id'), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    status = db.Column(db.String(50), nullable=False, default='pending') # e.g., pending, in_progress, completed

    product = db.relationship('Product', backref=db.backref('work_orders', lazy=True))
    production_line = db.relationship('ProductionLine', backref=db.backref('work_orders', lazy=True))

    def __repr__(self):
        return f'<WorkOrder {self.id}>'
