"""通用路由（About, Contact, Settings, ContactMessage, Upload等）"""
from flask import Blueprint, request, jsonify, send_from_directory
from models.about import About
from models.contact import Contact
from models.settings import Settings
from models.contact_message import ContactMessage
from models.db import db
from config import Config
from utils.logger import app_logger, operation_logger
from utils.security import require_auth
from utils.file_utils import allowed_file, generate_filename, get_file_type, ALLOWED_IMAGE_EXTENSIONS, ALLOWED_VIDEO_EXTENSIONS
import os

common_bp = Blueprint('common', __name__)

# About路由
@common_bp.route('/about', methods=['GET'])
def get_about():
    """获取关于我们数据"""
    try:
        about = About.query.first()
        if not about:
            default_url = 'https://images.unsplash.com/photo-1581091226825-a6a2a5aee158?w=800&h=600&fit=crop&auto=format'
            about = About(media_type='image', media_url=default_url)
            db.session.add(about)
            db.session.commit()
        else:
            # 迁移旧数据：如果 media_url 为空但 image_url 有值，迁移数据
            if not about.media_url and about.image_url:
                about.media_url = about.image_url
                about.media_type = 'image'
                db.session.commit()
            # 如果 media_url 为空，设置默认值
            if not about.media_url:
                default_url = 'https://images.unsplash.com/photo-1581091226825-a6a2a5aee158?w=800&h=600&fit=crop&auto=format'
                about.media_url = default_url
                about.media_type = 'image'
                db.session.commit()
        return jsonify(about.to_dict())
    except Exception as e:
        app_logger.error(f'获取About数据错误: {str(e)}')
        return jsonify({'error': '获取数据失败'}), 500

@common_bp.route('/about', methods=['PUT'])
@require_auth
def update_about():
    """更新关于我们数据"""
    try:
        data = request.get_json()
        about = About.query.first()
        if not about:
            default_url = 'https://images.unsplash.com/photo-1581091226825-a6a2a5aee158?w=800&h=600&fit=crop&auto=format'
            about = About(media_type='image', media_url=default_url)
        
        about.intro = data.get('intro', about.intro)
        about.experience = data.get('experience', about.experience)
        about.clients = data.get('clients', about.clients)
        about.quality_rate = data.get('qualityRate', about.quality_rate)
        about.response_time = data.get('responseTime', about.response_time)
        
        # 更新媒体信息（支持图片和视频）
        if 'mediaType' in data:
            about.media_type = data.get('mediaType', 'image')
        if 'mediaUrl' in data:
            about.media_url = data.get('mediaUrl', about.media_url)
        # 向后兼容：如果只提供了 imageUrl，使用它
        if 'imageUrl' in data and not data.get('mediaUrl'):
            about.media_url = data.get('imageUrl', about.media_url)
            about.media_type = 'image'
        
        db.session.add(about)
        db.session.commit()
        operation_logger.info('About数据已更新')
        return jsonify({'message': '关于我们已更新', 'data': about.to_dict()}), 200
    except Exception as e:
        app_logger.error(f'更新About数据错误: {str(e)}')
        db.session.rollback()
        return jsonify({'error': '更新失败'}), 500

# Contact路由
@common_bp.route('/contact', methods=['GET'])
def get_contact():
    """获取联系信息"""
    try:
        contact = Contact.query.first()
        if not contact:
            contact = Contact()
            db.session.add(contact)
            db.session.commit()
        return jsonify(contact.to_dict())
    except Exception as e:
        app_logger.error(f'获取Contact数据错误: {str(e)}')
        return jsonify({'error': '获取数据失败'}), 500

@common_bp.route('/contact', methods=['PUT'])
@require_auth
def update_contact():
    """更新联系信息"""
    try:
        data = request.get_json()
        contact = Contact.query.first()
        if not contact:
            contact = Contact()
        
        contact.address = data.get('address', contact.address)
        contact.phone = data.get('phone', contact.phone)
        contact.email = data.get('email', contact.email)
        contact.work_time = data.get('workTime', contact.work_time)
        contact.wechat = data.get('wechat', contact.wechat)
        contact.qq = data.get('qq', contact.qq)
        contact.weibo = data.get('weibo', contact.weibo)
        
        db.session.add(contact)
        db.session.commit()
        operation_logger.info('Contact数据已更新')
        return jsonify({'message': '联系信息已更新', 'data': contact.to_dict()}), 200
    except Exception as e:
        app_logger.error(f'更新Contact数据错误: {str(e)}')
        db.session.rollback()
        return jsonify({'error': '更新失败'}), 500

# Settings路由
@common_bp.route('/settings', methods=['GET'])
def get_settings():
    """获取系统设置"""
    try:
        settings = Settings.query.first()
        if not settings:
            settings = Settings()
            db.session.add(settings)
            db.session.commit()
        return jsonify(settings.to_dict())
    except Exception as e:
        app_logger.error(f'获取Settings数据错误: {str(e)}')
        return jsonify({'error': '获取数据失败'}), 500

@common_bp.route('/settings', methods=['PUT'])
@require_auth
def update_settings():
    """更新系统设置"""
    try:
        data = request.get_json()
        settings = Settings.query.first()
        if not settings:
            settings = Settings()
        
        settings.site_title = data.get('siteTitle', settings.site_title)
        settings.site_desc = data.get('siteDesc', settings.site_desc)
        settings.icp = data.get('icp', settings.icp)
        
        db.session.add(settings)
        db.session.commit()
        operation_logger.info('Settings数据已更新')
        return jsonify({'message': '系统设置已更新', 'data': settings.to_dict()}), 200
    except Exception as e:
        app_logger.error(f'更新Settings数据错误: {str(e)}')
        db.session.rollback()
        return jsonify({'error': '更新失败'}), 500

# ContactMessage路由
@common_bp.route('/contact-message', methods=['POST'])
def create_contact_message():
    """创建联系表单消息"""
    try:
        data = request.get_json()
        if not all([data.get('name'), data.get('email'), data.get('phone'), data.get('message')]):
            return jsonify({'error': '所有字段都是必填的'}), 400
        
        message = ContactMessage(
            name=data.get('name'),
            email=data.get('email'),
            phone=data.get('phone'),
            message=data.get('message')
        )
        db.session.add(message)
        db.session.commit()
        operation_logger.info(f'收到咨询消息: {message.name} - {message.email}')
        return jsonify({'message': '消息已提交', 'data': message.to_dict()}), 201
    except Exception as e:
        app_logger.error(f'创建ContactMessage错误: {str(e)}')
        db.session.rollback()
        return jsonify({'error': '提交失败'}), 500

@common_bp.route('/contact-messages', methods=['GET'])
@require_auth
def get_contact_messages():
    """获取所有联系表单消息"""
    try:
        messages = ContactMessage.query.order_by(ContactMessage.created_at.desc()).all()
        return jsonify([m.to_dict() for m in messages])
    except Exception as e:
        app_logger.error(f'获取ContactMessage列表错误: {str(e)}')
        return jsonify({'error': '获取数据失败'}), 500

@common_bp.route('/contact-messages/<int:message_id>', methods=['GET'])
@require_auth
def get_contact_message(message_id):
    """获取单个咨询消息详情"""
    try:
        message = ContactMessage.query.get(message_id)
        if not message:
            return jsonify({'error': '消息不存在'}), 404
        return jsonify(message.to_dict())
    except Exception as e:
        app_logger.error(f'获取ContactMessage详情错误: {str(e)}')
        return jsonify({'error': '获取数据失败'}), 500

@common_bp.route('/contact-messages/<int:message_id>', methods=['DELETE'])
@require_auth
def delete_contact_message(message_id):
    """删除咨询消息"""
    try:
        message = ContactMessage.query.get(message_id)
        if not message:
            return jsonify({'error': '消息不存在'}), 404
        
        db.session.delete(message)
        db.session.commit()
        operation_logger.info(f'删除咨询消息: ID={message_id}, 姓名={message.name}')
        return jsonify({'message': '消息已删除'}), 200
    except Exception as e:
        app_logger.error(f'删除ContactMessage错误: {str(e)}')
        db.session.rollback()
        return jsonify({'error': '删除失败'}), 500

# Upload路由
@common_bp.route('/upload', methods=['POST'])
@require_auth
def upload_file():
    """上传文件（支持图片和视频）"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': '没有文件部分'}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({'error': '没有选择文件'}), 400
        
        # 检查文件类型
        file_type = get_file_type(file.filename)
        if not file_type:
            return jsonify({
                'error': '不支持的文件类型',
                'supported': {
                    'images': list(ALLOWED_IMAGE_EXTENSIONS),
                    'videos': list(ALLOWED_VIDEO_EXTENSIONS)
                }
            }), 400
        
        if not allowed_file(file.filename):
            return jsonify({
                'error': '不支持的文件类型',
                'supported': {
                    'images': list(ALLOWED_IMAGE_EXTENSIONS),
                    'videos': list(ALLOWED_VIDEO_EXTENSIONS)
                }
            }), 400
        
        filename = generate_filename(file.filename)
        filepath = os.path.join(Config.UPLOAD_FOLDER, filename)
        file.save(filepath)
        
        file_url = f'/uploads/{filename}'
        operation_logger.info(f'文件上传成功: {filename} (类型: {file_type})')
        return jsonify({
            'message': '文件上传成功',
            'url': file_url,
            'filename': filename,
            'type': file_type  # 'image' 或 'video'
        }), 201
    except Exception as e:
        app_logger.error(f'文件上传错误: {str(e)}')
        return jsonify({'error': f'上传失败: {str(e)}'}), 500

@common_bp.route('/uploads/<filename>')
def uploaded_file(filename):
    """获取上传的文件"""
    try:
        return send_from_directory(Config.UPLOAD_FOLDER, filename)
    except Exception as e:
        app_logger.error(f'获取上传文件错误: {str(e)}')
        return jsonify({'error': '文件不存在'}), 404
