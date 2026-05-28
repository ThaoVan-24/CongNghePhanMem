from flask import Blueprint, jsonify
from models.category import Category

category_bp = Blueprint('category_routes', __name__)

@category_bp.route('/api/categories', methods=['GET'])
def get_categories():
    try:
        categories = Category.query.all()
        return jsonify([c.to_dict() for c in categories]), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'message': 'Đã xảy ra lỗi khi tải danh mục.',
            'error': str(e)
        }), 500
