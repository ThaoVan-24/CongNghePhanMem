from flask import Flask, jsonify
from flask_cors import CORS
from config import Config
from models import db
from routes.category_routes import category_bp
from routes.product_routes import product_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Enable Cross-Origin Resource Sharing (CORS)
    CORS(app)
    
    # Initialize database
    db.init_app(app)
    
    # Register API blueprints
    app.register_blueprint(category_bp)
    app.register_blueprint(product_bp)
    
    # Define error handlers to return clean JSON
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            'success': False,
            'message': 'API endpoint không tồn tại.'
        }), 404
        
    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({
            'success': False,
            'message': 'Đã xảy ra lỗi hệ thống nội bộ.'
        }), 500
        
    @app.route('/')
    def home():
        return jsonify({
            'success': True,
            'name': 'Coffee Shop REST API',
            'status': 'Running',
            'endpoints': {
                'categories': '/api/categories',
                'products': '/api/products'
            }
        })
        
    return app

if __name__ == '__main__':
    app = create_app()
    # Runs the Flask server in debug mode on port 5000
    app.run(host='127.0.0.1', port=5000, debug=True)
