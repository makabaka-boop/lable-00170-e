"""Services路由"""
from flask import Blueprint, request, jsonify
from models.service import Service
from models.db import db
from utils.logger import app_logger, operation_logger
from utils.security import require_auth

services_bp = Blueprint('services', __name__)

@services_bp.route('', methods=['GET'])
def get_services():
    """获取所有服务"""
    try:
        services = Service.query.all()
        return jsonify([s.to_dict() for s in services])
    except Exception as e:
        app_logger.error(f'获取服务列表错误: {str(e)}')
        return jsonify({'error': '获取数据失败'}), 500

@services_bp.route('', methods=['POST'])
@require_auth
def create_service():
    """创建新服务"""
    try:
        data = request.get_json()
        if not data.get('title') or not data.get('description'):
            return jsonify({'error': '标题和描述不能为空'}), 400
        
        service = Service(
            title=data.get('title'),
            description=data.get('description')
        )
        db.session.add(service)
        db.session.commit()
        operation_logger.info(f'创建服务: {service.title}')
        return jsonify({'message': '服务已创建', 'data': service.to_dict()}), 201
    except Exception as e:
        app_logger.error(f'创建服务错误: {str(e)}')
        db.session.rollback()
        return jsonify({'error': '创建失败'}), 500

@services_bp.route('/<int:service_id>', methods=['PUT'])
@require_auth
def update_service(service_id):
    """更新服务"""
    try:
        data = request.get_json()
        service = Service.query.get(service_id)
        if not service:
            return jsonify({'error': '服务不存在'}), 404
        
        service.title = data.get('title', service.title)
        service.description = data.get('description', service.description)
        db.session.commit()
        operation_logger.info(f'更新服务: {service.title}')
        return jsonify({'message': '服务已更新', 'data': service.to_dict()}), 200
    except Exception as e:
        app_logger.error(f'更新服务错误: {str(e)}')
        db.session.rollback()
        return jsonify({'error': '更新失败'}), 500

@services_bp.route('/<int:service_id>', methods=['DELETE'])
@require_auth
def delete_service(service_id):
    """删除服务"""
    try:
        service = Service.query.get(service_id)
        if not service:
            return jsonify({'error': '服务不存在'}), 404
        
        title = service.title
        db.session.delete(service)
        db.session.commit()
        operation_logger.info(f'删除服务: {title}')
        return jsonify({'message': '服务已删除'}), 200
    except Exception as e:
        app_logger.error(f'删除服务错误: {str(e)}')
        db.session.rollback()
        return jsonify({'error': '删除失败'}), 500
