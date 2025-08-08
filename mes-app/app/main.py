import os
from flask import Flask, request, jsonify
from .models import db, ProductionLine, Product, WorkOrder

app = Flask(__name__)

# Database configuration
DB_USER = os.environ.get('DB_USER', 'user')
DB_PASSWORD = os.environ.get('DB_PASSWORD', 'password')
DB_HOST = os.environ.get('DB_HOST', 'db') # 'db' is the service name in docker-compose
DB_PORT = os.environ.get('DB_PORT', '5432')
DB_NAME = os.environ.get('DB_NAME', 'mes_db')

app.config['SQLALCHEMY_DATABASE_URI'] = f'postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

@app.route('/')
def hello_world():
    return 'Hello, World!'

# Production Line endpoints
@app.route('/production_lines', methods=['POST'])
def create_production_line():
    data = request.get_json()
    new_line = ProductionLine(name=data['name'])
    db.session.add(new_line)
    db.session.commit()
    return jsonify({'message': 'Production line created successfully'}), 201

@app.route('/production_lines', methods=['GET'])
def get_production_lines():
    lines = ProductionLine.query.all()
    return jsonify([{'id': line.id, 'name': line.name} for line in lines])

# Product endpoints
@app.route('/products', methods=['POST'])
def create_product():
    data = request.get_json()
    new_product = Product(name=data['name'], description=data.get('description', ''))
    db.session.add(new_product)
    db.session.commit()
    return jsonify({'message': 'Product created successfully'}), 201

@app.route('/products', methods=['GET'])
def get_products():
    products = Product.query.all()
    return jsonify([{'id': p.id, 'name': p.name, 'description': p.description} for p in products])

# Work Order endpoints
@app.route('/work_orders', methods=['POST'])
def create_work_order():
    data = request.get_json()
    new_order = WorkOrder(
        product_id=data['product_id'],
        production_line_id=data['production_line_id'],
        quantity=data['quantity'],
        status=data.get('status', 'pending')
    )
    db.session.add(new_order)
    db.session.commit()
    return jsonify({'message': 'Work order created successfully'}), 201

@app.route('/work_orders', methods=['GET'])
def get_work_orders():
    orders = WorkOrder.query.all()
    return jsonify([{
        'id': o.id,
        'product_id': o.product_id,
        'production_line_id': o.production_line_id,
        'quantity': o.quantity,
        'status': o.status
    } for o in orders])

@app.route('/work_orders/<int:id>', methods=['GET'])
def get_work_order(id):
    order = WorkOrder.query.get_or_404(id)
    return jsonify({
        'id': order.id,
        'product_id': order.product_id,
        'production_line_id': order.production_line_id,
        'quantity': order.quantity,
        'status': order.status
    })

@app.route('/work_orders/<int:id>', methods=['PUT'])
def update_work_order(id):
    order = WorkOrder.query.get_or_404(id)
    data = request.get_json()
    order.quantity = data.get('quantity', order.quantity)
    order.status = data.get('status', order.status)
    db.session.commit()
    return jsonify({'message': 'Work order updated successfully'})

@app.route('/work_orders/<int:id>', methods=['DELETE'])
def delete_work_order(id):
    order = WorkOrder.query.get_or_404(id)
    db.session.delete(order)
    db.session.commit()
    return jsonify({'message': 'Work order deleted successfully'})
