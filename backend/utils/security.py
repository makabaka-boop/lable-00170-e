"""安全工具模块"""
import hashlib
import secrets
import hmac
from datetime import datetime, timedelta
from functools import wraps
from flask import request, jsonify, current_app
import base64
import json

# JWT简单实现（生产环境建议使用PyJWT库）
class SimpleJWT:
    """简单JWT实现"""
    
    @staticmethod
    def encode(payload, secret_key, expires_in=3600):
        """生成JWT token"""
        header = {'alg': 'HS256', 'typ': 'JWT'}
        
        # 添加过期时间
        payload = payload.copy()
        payload['exp'] = (datetime.utcnow() + timedelta(seconds=expires_in)).timestamp()
        payload['iat'] = datetime.utcnow().timestamp()
        
        # Base64编码
        header_b64 = base64.urlsafe_b64encode(
            json.dumps(header).encode()
        ).decode().rstrip('=')
        payload_b64 = base64.urlsafe_b64encode(
            json.dumps(payload).encode()
        ).decode().rstrip('=')
        
        # 签名
        message = f'{header_b64}.{payload_b64}'
        signature = hmac.new(
            secret_key.encode(),
            message.encode(),
            hashlib.sha256
        ).digest()
        signature_b64 = base64.urlsafe_b64encode(signature).decode().rstrip('=')
        
        return f'{header_b64}.{payload_b64}.{signature_b64}'
    
    @staticmethod
    def decode(token, secret_key):
        """解码并验证JWT token"""
        try:
            parts = token.split('.')
            if len(parts) != 3:
                return None, 'Token格式无效'
            
            header_b64, payload_b64, signature_b64 = parts
            
            # 验证签名
            message = f'{header_b64}.{payload_b64}'
            expected_sig = hmac.new(
                secret_key.encode(),
                message.encode(),
                hashlib.sha256
            ).digest()
            expected_sig_b64 = base64.urlsafe_b64encode(expected_sig).decode().rstrip('=')
            
            if not hmac.compare_digest(signature_b64, expected_sig_b64):
                return None, '签名验证失败'
            
            # 解码payload
            padding = 4 - len(payload_b64) % 4
            if padding != 4:
                payload_b64 += '=' * padding
            
            payload = json.loads(base64.urlsafe_b64decode(payload_b64))
            
            # 检查过期
            if payload.get('exp', 0) < datetime.utcnow().timestamp():
                return None, 'Token已过期'
            
            return payload, None
        except Exception as e:
            return None, f'Token解析失败: {str(e)}'


def generate_secure_token(length=32):
    """生成安全随机token"""
    return secrets.token_urlsafe(length)


def hash_password_with_salt(password, salt=None):
    """使用盐值哈希密码（增强版）"""
    if salt is None:
        salt = secrets.token_hex(16)
    
    # 使用PBKDF2进行密码哈希
    key = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode(),
        salt.encode(),
        iterations=100000
    )
    return f'{salt}${base64.b64encode(key).decode()}'


def verify_password_hash(password, password_hash):
    """验证密码哈希"""
    try:
        salt, hash_value = password_hash.split('$')
        expected = hash_password_with_salt(password, salt)
        return hmac.compare_digest(expected, password_hash)
    except Exception:
        return False


def require_auth(f):
    """认证装饰器"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        auth_header = request.headers.get('Authorization')
        
        if not auth_header:
            return jsonify({'error': '未提供认证信息'}), 401
        
        # 支持 Bearer token
        if auth_header.startswith('Bearer '):
            token = auth_header[7:]
        else:
            token = auth_header
        
        secret_key = current_app.config.get('SECRET_KEY', 'dev-secret-key')
        payload, error = SimpleJWT.decode(token, secret_key)
        
        if error:
            return jsonify({'error': error}), 401
        
        # 将用户信息存储到g对象
        from flask import g
        g.current_user = payload
        
        return f(*args, **kwargs)
    return decorated_function


def require_role(*roles):
    """角色权限装饰器"""
    def decorator(f):
        @wraps(f)
        @require_auth
        def decorated_function(*args, **kwargs):
            from flask import g
            user_role = g.current_user.get('role', '')
            
            if user_role not in roles:
                return jsonify({'error': '权限不足'}), 403
            
            return f(*args, **kwargs)
        return decorated_function
    return decorator
