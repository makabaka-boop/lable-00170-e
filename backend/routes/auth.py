"""认证路由"""
from flask import Blueprint, request, jsonify
from services.auth_service import authenticate_user, create_user, update_user_password
from models.user import User
from models.db import db
from utils.logger import app_logger, operation_logger
from utils.rate_limiter import rate_limit, login_limiter, default_limiter
from utils.security import require_auth, require_role
from utils.validators import InputValidator, validate_email

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
@rate_limit(login_limiter)  # 登录接口限制更严格
def login():
    """用户登录"""
    try:
        data = request.get_json()
        username = data.get('username', '').strip()
        password = data.get('password', '')
        
        if not username or not password:
            return jsonify({'error': '用户名和密码不能为空'}), 400
        
        result = authenticate_user(username, password)
        if result:
            return jsonify(result), 200
        else:
            return jsonify({'error': '用户名或密码错误'}), 401
    except Exception as e:
        app_logger.error(f'登录接口错误: {str(e)}')
        return jsonify({'error': '服务器内部错误'}), 500

@auth_bp.route('/logout', methods=['POST'])
def logout():
    """用户登出"""
    operation_logger.info('用户登出')
    return jsonify({'message': '已退出登录'}), 200


@auth_bp.route('/auth/me', methods=['GET'])
@require_auth
def get_current_user():
    """获取当前登录用户信息"""
    try:
        from flask import g
        user_id = g.current_user.get('user_id')
        user = User.query.get(user_id)
        if not user:
            return jsonify({'error': '用户不存在'}), 401
        return jsonify({
            'id': user.id,
            'username': user.username,
            'role': user.role
        })
    except Exception as e:
        app_logger.error(f'获取当前用户错误: {str(e)}')
        return jsonify({'error': '获取用户信息失败'}), 500

@auth_bp.route('/users', methods=['GET'])
@rate_limit()
@require_role('admin')
def get_users():
    """获取用户列表（需要管理员权限）"""
    try:
        users = User.query.all()
        return jsonify([user.to_dict() for user in users]), 200
    except Exception as e:
        app_logger.error(f'获取用户列表错误: {str(e)}')
        return jsonify({'error': '获取用户列表失败'}), 500

@auth_bp.route('/users', methods=['POST'])
@rate_limit()
@require_role('admin')
def register_user():
    """创建新用户（需要管理员权限）"""
    try:
        data = request.get_json()
        username = data.get('username', '').strip()
        email = data.get('email', '').strip()
        password = data.get('password', '')
        role = data.get('role', 'admin')
        
        if not username or not email or not password:
            return jsonify({'error': '用户名、邮箱和密码不能为空'}), 400
        
        result = create_user(username, email, password, role)
        if result.get('success'):
            return jsonify(result), 201
        else:
            return jsonify(result), 400
    except Exception as e:
        app_logger.error(f'创建用户错误: {str(e)}')
        return jsonify({'error': '创建用户失败'}), 500

@auth_bp.route('/users/<int:user_id>/password', methods=['PUT'])
@rate_limit()
@require_auth
def change_password(user_id):
    """修改用户密码"""
    try:
        from flask import g
        # 只能修改自己的密码，除非是管理员
        if g.current_user.get('user_id') != user_id and g.current_user.get('role') != 'admin':
            return jsonify({'error': '权限不足'}), 403
        
        data = request.get_json()
        old_password = data.get('oldPassword', '')
        new_password = data.get('newPassword', '')
        
        if not old_password or not new_password:
            return jsonify({'error': '原密码和新密码不能为空'}), 400
        
        result = update_user_password(user_id, old_password, new_password)
        if result.get('success'):
            return jsonify(result), 200
        else:
            return jsonify(result), 400
    except Exception as e:
        app_logger.error(f'修改密码错误: {str(e)}')
        return jsonify({'error': '修改密码失败'}), 500

@auth_bp.route('/users/<int:user_id>', methods=['PUT'])
@rate_limit()
@require_role('admin')
def update_user(user_id):
    """更新用户信息"""
    try:
        user = User.query.get(user_id)
        if not user:
            return jsonify({'error': '用户不存在'}), 404
        
        data = request.get_json()
        
        # 更新邮箱
        if 'email' in data:
            try:
                email = validate_email(data['email'])
            except ValueError as e:
                return jsonify({'error': str(e)}), 400
            
            # 检查邮箱是否已被其他用户使用
            existing_user = User.query.filter_by(email=email).first()
            if existing_user and existing_user.id != user_id:
                return jsonify({'error': '邮箱已被使用'}), 400
            user.email = email
        
        # 更新角色
        if 'role' in data:
            if data['role'] not in ['admin', 'editor', 'viewer']:
                return jsonify({'error': '无效的角色'}), 400
            user.role = data['role']
        
        # 更新激活状态
        if 'isActive' in data:
            user.is_active = bool(data['isActive'])
        
        db.session.commit()
        operation_logger.info(f'更新用户信息: {user.username}')
        return jsonify({'message': '用户信息已更新', 'user': user.to_dict()}), 200
    except Exception as e:
        app_logger.error(f'更新用户信息错误: {str(e)}')
        db.session.rollback()
        return jsonify({'error': '更新用户信息失败'}), 500

@auth_bp.route('/users/<int:user_id>', methods=['DELETE'])
@rate_limit()
@require_role('admin')
def delete_user(user_id):
    """删除用户"""
    try:
        from flask import g
        # 不能删除自己
        if g.current_user.get('user_id') == user_id:
            return jsonify({'error': '不能删除自己的账户'}), 400
        
        user = User.query.get(user_id)
        if not user:
            return jsonify({'error': '用户不存在'}), 404
        
        username = user.username
        db.session.delete(user)
        db.session.commit()
        operation_logger.info(f'删除用户: {username}')
        return jsonify({'message': '用户已删除'}), 200
    except Exception as e:
        app_logger.error(f'删除用户错误: {str(e)}')
        db.session.rollback()
        return jsonify({'error': '删除用户失败'}), 500
