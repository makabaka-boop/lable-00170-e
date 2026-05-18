"""输入验证工具"""
import re
from functools import wraps
from flask import request, jsonify

# 验证规则
EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
USERNAME_REGEX = re.compile(r'^[a-zA-Z0-9_]{3,30}$')
PHONE_REGEX = re.compile(r'^1[3-9]\d{9}$')  # 中国手机号

# 危险字符（防止XSS和SQL注入）
DANGEROUS_PATTERNS = [
    r'<script[^>]*>',
    r'javascript:',
    r'on\w+\s*=',
    r'--',
    r';.*drop\s+table',
    r';.*delete\s+from',
    r'union\s+select',
]


def sanitize_string(value, max_length=500):
    """清理字符串输入"""
    if not isinstance(value, str):
        return value
    
    # 去除首尾空白
    value = value.strip()
    
    # 限制长度
    if len(value) > max_length:
        value = value[:max_length]
    
    # 检查危险模式
    for pattern in DANGEROUS_PATTERNS:
        if re.search(pattern, value, re.IGNORECASE):
            raise ValueError(f'输入包含不允许的内容')
    
    return value


def validate_email(email):
    """验证邮箱格式"""
    if not email or not EMAIL_REGEX.match(email):
        raise ValueError('邮箱格式不正确')
    return email.lower()


def validate_username(username):
    """验证用户名格式"""
    if not username or not USERNAME_REGEX.match(username):
        raise ValueError('用户名必须是3-30个字符，只能包含字母、数字和下划线')
    return username


def validate_password(password):
    """验证密码强度"""
    if not password or len(password) < 8:
        raise ValueError('密码长度至少8个字符')
    
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    
    if not (has_upper and has_lower and has_digit):
        raise ValueError('密码必须包含大写字母、小写字母和数字')
    
    return password


def validate_phone(phone):
    """验证手机号格式"""
    if not phone or not PHONE_REGEX.match(phone):
        raise ValueError('手机号格式不正确')
    return phone


def validate_request_json(*required_fields):
    """装饰器：验证请求JSON必填字段"""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            data = request.get_json()
            if not data:
                return jsonify({'error': '请求体不能为空'}), 400
            
            missing = [field for field in required_fields if not data.get(field)]
            if missing:
                return jsonify({'error': f'缺少必填字段: {", ".join(missing)}'}), 400
            
            return f(*args, **kwargs)
        return decorated_function
    return decorator


class InputValidator:
    """输入验证器类"""
    
    def __init__(self, data):
        self.data = data or {}
        self.errors = []
        self.cleaned = {}
    
    def require(self, field, validator=None, max_length=500):
        """验证必填字段"""
        value = self.data.get(field)
        if not value:
            self.errors.append(f'{field} 不能为空')
            return self
        
        try:
            value = sanitize_string(value, max_length) if isinstance(value, str) else value
            if validator:
                value = validator(value)
            self.cleaned[field] = value
        except ValueError as e:
            self.errors.append(str(e))
        
        return self
    
    def optional(self, field, validator=None, max_length=500, default=None):
        """验证可选字段"""
        value = self.data.get(field)
        if value is None:
            self.cleaned[field] = default
            return self
        
        try:
            value = sanitize_string(value, max_length) if isinstance(value, str) else value
            if validator:
                value = validator(value)
            self.cleaned[field] = value
        except ValueError as e:
            self.errors.append(str(e))
        
        return self
    
    def is_valid(self):
        """检查是否验证通过"""
        return len(self.errors) == 0
    
    def get_errors(self):
        """获取错误信息"""
        return self.errors
    
    def get_cleaned_data(self):
        """获取清理后的数据"""
        return self.cleaned
