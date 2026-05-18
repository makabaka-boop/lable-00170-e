"""认证服务"""
from datetime import datetime
from flask import current_app
from models.user import User
from models.db import db
from utils.logger import app_logger, operation_logger
from utils.security import SimpleJWT

# Token有效期（秒）
TOKEN_EXPIRES_IN = 86400  # 24小时

def authenticate_user(username, password):
    """验证用户身份"""
    try:
        # 从数据库查询用户
        user = User.query.filter_by(username=username).first()
        
        if not user:
            app_logger.warning(f'用户 {username} 登录失败: 用户不存在')
            return None
        
        # 检查用户是否激活
        if not user.is_active:
            app_logger.warning(f'用户 {username} 登录失败: 账户已被禁用')
            return None
        
        # 验证密码
        if not user.check_password(password):
            app_logger.warning(f'用户 {username} 登录失败: 密码错误')
            return None
        
        # 更新最后登录时间
        user.last_login = datetime.utcnow()
        db.session.commit()
        
        # 生成JWT token
        secret_key = current_app.config.get('SECRET_KEY', 'dev-secret-key')
        token = SimpleJWT.encode(
            payload={
                'user_id': user.id,
                'username': user.username,
                'role': user.role
            },
            secret_key=secret_key,
            expires_in=TOKEN_EXPIRES_IN
        )
        
        app_logger.info(f'用户 {username} 登录成功')
        operation_logger.info(f'用户登录: {username} (ID: {user.id}, Role: {user.role})')
        
        return {
            'token': token,
            'user': user.to_dict(),
            'expires_in': TOKEN_EXPIRES_IN
        }
    except Exception as e:
        app_logger.error(f'认证过程出错: {str(e)}')
        db.session.rollback()
        return None

def create_user(username, email, password, role='admin'):
    """创建新用户"""
    from utils.validators import validate_username, validate_email, validate_password
    
    try:
        # 验证输入
        try:
            username = validate_username(username)
            email = validate_email(email)
            validate_password(password)
        except ValueError as e:
            return {'error': str(e)}
        
        # 检查用户名是否已存在
        if User.query.filter_by(username=username).first():
            return {'error': '用户名已存在'}
        
        # 检查邮箱是否已存在
        if User.query.filter_by(email=email).first():
            return {'error': '邮箱已被使用'}
        
        # 创建新用户
        user = User(username=username, email=email, role=role)
        user.set_password(password)
        
        db.session.add(user)
        db.session.commit()
        
        app_logger.info(f'创建新用户: {username} (Role: {role})')
        operation_logger.info(f'创建用户: {username}')
        
        return {'success': True, 'user': user.to_dict()}
    except Exception as e:
        app_logger.error(f'创建用户出错: {str(e)}')
        db.session.rollback()
        return {'error': f'创建用户失败: {str(e)}'}

def update_user_password(user_id, old_password, new_password):
    """更新用户密码"""
    from utils.validators import validate_password
    
    try:
        user = User.query.get(user_id)
        if not user:
            return {'error': '用户不存在'}
        
        # 验证旧密码
        if not user.check_password(old_password):
            return {'error': '原密码错误'}
        
        # 验证新密码强度
        try:
            validate_password(new_password)
        except ValueError as e:
            return {'error': str(e)}
        
        # 设置新密码
        user.set_password(new_password)
        db.session.commit()
        
        app_logger.info(f'用户 {user.username} 修改密码成功')
        operation_logger.info(f'用户修改密码: {user.username}')
        
        return {'success': True, 'message': '密码修改成功'}
    except Exception as e:
        app_logger.error(f'修改密码出错: {str(e)}')
        db.session.rollback()
        return {'error': f'修改密码失败: {str(e)}'}
