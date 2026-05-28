from flask import Blueprint, request, jsonify
from models import db
from models.product import Product
from models.category import Category

product_bp = Blueprint('product_routes', __name__)

@product_bp.route('/api/products', methods=['GET'])
def get_products():
    try:
        # Get query parameters
        search_query = request.args.get('search', '').strip()
        category_id = request.args.get('category_id', type=int)
        
        query = Product.query
        
        if search_query:
            query = query.filter(Product.Name.ilike(f"%{search_query}%"))
            
        if category_id:
            query = query.filter(Product.Category_Id == category_id)
            
        # Order by creation date (newest first)
        products = query.order_by(Product.Created_At.desc()).all()
        return jsonify([p.to_dict() for p in products]), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'message': 'Lỗi máy chủ khi lấy danh sách sản phẩm.',
            'error': str(e)
        }), 500

@product_bp.route('/api/products/<int:id>', methods=['GET'])
def get_product(id):
    try:
        product = Product.query.get(id)
        if not product:
            return jsonify({
                'success': False,
                'message': 'Không tìm thấy sản phẩm.'
            }), 404
        return jsonify(product.to_dict()), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'message': 'Lỗi máy chủ khi lấy chi tiết sản phẩm.',
            'error': str(e)
        }), 500

@product_bp.route('/api/products', methods=['POST'])
def create_product():
    try:
        data = request.get_json() or {}
        
        # Validation
        name = data.get('name', '').strip()
        price_val = data.get('price')
        description = data.get('description', '').strip()
        image_url = data.get('image_url', '').strip()
        category_id = data.get('category_id')
        status = data.get('status', 'Còn hàng').strip()
        
        if not name:
            return jsonify({'success': False, 'message': 'Tên sản phẩm không được để trống.'}), 400
            
        if price_val is None:
            return jsonify({'success': False, 'message': 'Giá sản phẩm không được để trống.'}), 400
            
        try:
            price = float(price_val)
        except ValueError:
            return jsonify({'success': False, 'message': 'Giá sản phẩm phải là một số hợp lệ.'}), 400
            
        if price <= 0:
            return jsonify({'success': False, 'message': 'Giá sản phẩm phải lớn hơn 0.'}), 400
            
        if category_id:
            category = Category.query.get(category_id)
            if not category:
                return jsonify({'success': False, 'message': 'Danh mục sản phẩm không tồn tại.'}), 400
        else:
            category_id = None
            
        if status not in ['Còn hàng', 'Hết hàng']:
            status = 'Còn hàng'
            
        product = Product(
            Name=name,
            Price=price,
            Description=description,
            Image_URL=image_url,
            Category_Id=category_id,
            Status=status
        )
        
        db.session.add(product)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Thêm sản phẩm thành công.',
            'product': product.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': 'Lỗi máy chủ khi thêm sản phẩm.',
            'error': str(e)
        }), 500

@product_bp.route('/api/products/<int:id>', methods=['PUT'])
def update_product(id):
    try:
        product = Product.query.get(id)
        if not product:
            return jsonify({
                'success': False,
                'message': 'Sản phẩm không tồn tại.'
            }), 404
            
        data = request.get_json() or {}
        
        # Validation
        name = data.get('name', '').strip()
        price_val = data.get('price')
        description = data.get('description', '').strip()
        image_url = data.get('image_url', '').strip()
        category_id = data.get('category_id')
        status = data.get('status', 'Còn hàng').strip()
        
        if not name:
            return jsonify({'success': False, 'message': 'Tên sản phẩm không được để trống.'}), 400
            
        if price_val is None:
            return jsonify({'success': False, 'message': 'Giá sản phẩm không được để trống.'}), 400
            
        try:
            price = float(price_val)
        except ValueError:
            return jsonify({'success': False, 'message': 'Giá sản phẩm phải là một số hợp lệ.'}), 400
            
        if price <= 0:
            return jsonify({'success': False, 'message': 'Giá sản phẩm phải lớn hơn 0.'}), 400
            
        if category_id:
            category = Category.query.get(category_id)
            if not category:
                return jsonify({'success': False, 'message': 'Danh mục sản phẩm không tồn tại.'}), 400
        else:
            category_id = None
            
        if status not in ['Còn hàng', 'Hết hàng']:
            status = 'Còn hàng'
            
        product.Name = name
        product.Price = price
        product.Description = description
        product.Image_URL = image_url
        product.Category_Id = category_id
        product.Status = status
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Cập nhật sản phẩm thành công.',
            'product': product.to_dict()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': 'Lỗi máy chủ khi cập nhật sản phẩm.',
            'error': str(e)
        }), 500

@product_bp.route('/api/products/<int:id>', methods=['DELETE'])
def delete_product(id):
    try:
        product = Product.query.get(id)
        if not product:
            return jsonify({
                'success': False,
                'message': 'Sản phẩm không tồn tại.'
            }), 404
            
        db.session.delete(product)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Xóa sản phẩm thành công.'
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': 'Lỗi máy chủ khi xóa sản phẩm.',
            'error': str(e)
        }), 500
