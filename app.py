"""
Flask API for Order Counter - JSON URL Generator
Integrates with Smirl Order Counter system
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
import json
from datetime import datetime
from orders import OrderManager

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Initialize order manager
order_manager = OrderManager()


@app.route('/', methods=['GET'])
def index():
    """Home endpoint - provides API information"""
    return jsonify({
        'status': 'success',
        'message': 'Order Counter API',
        'version': '1.0.0',
        'endpoints': {
            'total_orders': '/api/orders/total',
            'all_orders': '/api/orders',
            'order_by_id': '/api/orders/<id>',
            'add_order': '/api/orders (POST)',
            'stats': '/api/orders/stats'
        }
    }), 200


@app.route('/api/orders/total', methods=['GET'])
def get_total_orders():
    """
    Returns total number of orders in JSON format
    Used by Smirl Order Counter
    """
    total = order_manager.get_total_orders()
    return jsonify({
        'status': 'success',
        'total_orders': total,
        'timestamp': datetime.now().isoformat(),
        'integration': 'Smirl Order Counter'
    }), 200


@app.route('/api/orders', methods=['GET'])
def get_all_orders():
    """Returns all orders in JSON format"""
    orders = order_manager.get_all_orders()
    return jsonify({
        'status': 'success',
        'count': len(orders),
        'orders': orders,
        'timestamp': datetime.now().isoformat()
    }), 200


@app.route('/api/orders/<order_id>', methods=['GET'])
def get_order(order_id):
    """Returns a specific order by ID"""
    order = order_manager.get_order(order_id)
    if not order:
        return jsonify({
            'status': 'error',
            'message': f'Order {order_id} not found'
        }), 404
    
    return jsonify({
        'status': 'success',
        'order': order,
        'timestamp': datetime.now().isoformat()
    }), 200


@app.route('/api/orders', methods=['POST'])
def add_order():
    """Add a new order"""
    data = request.get_json()
    
    if not data or 'customer_name' not in data or 'amount' not in data:
        return jsonify({
            'status': 'error',
            'message': 'Missing required fields: customer_name, amount'
        }), 400
    
    try:
        new_order = order_manager.add_order(
            customer_name=data['customer_name'],
            amount=float(data['amount']),
            product=data.get('product', 'Unknown'),
            status=data.get('status', 'pending')
        )
        return jsonify({
            'status': 'success',
            'message': 'Order created successfully',
            'order': new_order,
            'timestamp': datetime.now().isoformat()
        }), 201
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/api/orders/stats', methods=['GET'])
def get_order_stats():
    """Returns order statistics"""
    stats = order_manager.get_stats()
    return jsonify({
        'status': 'success',
        'stats': stats,
        'timestamp': datetime.now().isoformat()
    }), 200


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({
        'status': 'error',
        'message': 'Endpoint not found'
    }), 404


@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return jsonify({
        'status': 'error',
        'message': 'Internal server error'
    }), 500


if __name__ == '__main__':
    # Development server configuration
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True,
        threaded=True
    )
