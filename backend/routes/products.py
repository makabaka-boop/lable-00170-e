"""Products路由"""
from flask import Blueprint, request, jsonify
from models.product import Product
from models.db import db
from utils.logger import app_logger, operation_logger
from utils.security import require_auth

products_bp = Blueprint('products', __name__)

@products_bp.route('', methods=['GET'])
def get_products():
    """获取所有产品"""
    try:
        products = Product.query.all()
        return jsonify([p.to_dict() for p in products])
    except Exception as e:
        app_logger.error(f'获取产品列表错误: {str(e)}')
        return jsonify({'error': '获取数据失败'}), 500

@products_bp.route('', methods=['POST'])
@require_auth
def create_product():
    """创建新产品"""
    try:
        data = request.get_json()
        if not data.get('name') or not data.get('description'):
            return jsonify({'error': '产品名称和描述不能为空'}), 400
        
        product = Product(
            name=data.get('name'),
            description=data.get('description'),
            image_url=data.get('imageUrl', '/src/assets/images/placeholder-300x200.svg')
        )
        db.session.add(product)
        db.session.commit()
        operation_logger.info(f'创建产品: {product.name}')
        return jsonify({'message': '产品已创建', 'data': product.to_dict()}), 201
    except Exception as e:
        app_logger.error(f'创建产品错误: {str(e)}')
        db.session.rollback()
        return jsonify({'error': '创建失败'}), 500

@products_bp.route('/<int:product_id>', methods=['PUT'])
@require_auth
def update_product(product_id):
    """更新产品"""
    try:
        data = request.get_json()
        product = Product.query.get(product_id)
        if not product:
            return jsonify({'error': '产品不存在'}), 404
        
        product.name = data.get('name', product.name)
        product.description = data.get('description', product.description)
        product.image_url = data.get('imageUrl', product.image_url)
        db.session.commit()
        operation_logger.info(f'更新产品: {product.name}')
        return jsonify({'message': '产品已更新', 'data': product.to_dict()}), 200
    except Exception as e:
        app_logger.error(f'更新产品错误: {str(e)}')
        db.session.rollback()
        return jsonify({'error': '更新失败'}), 500

@products_bp.route('/<int:product_id>', methods=['DELETE'])
@require_auth
def delete_product(product_id):
    """删除产品"""
    try:
        product = Product.query.get(product_id)
        if not product:
            return jsonify({'error': '产品不存在'}), 404
        
        name = product.name
        db.session.delete(product)
        db.session.commit()
        operation_logger.info(f'删除产品: {name}')
        return jsonify({'message': '产品已删除'}), 200
    except Exception as e:
        app_logger.error(f'删除产品错误: {str(e)}')
        db.session.rollback()
        return jsonify({'error': '删除失败'}), 500
