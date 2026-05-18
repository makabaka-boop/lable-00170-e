"""API请求速率限制"""
import time
from functools import wraps
from flask import request, jsonify, g
from collections import defaultdict
import threading

# 存储请求记录
_request_records = defaultdict(list)
_lock = threading.Lock()


class RateLimiter:
    """速率限制器"""
    
    def __init__(self, requests_per_minute=60, requests_per_hour=1000):
        self.requests_per_minute = requests_per_minute
        self.requests_per_hour = requests_per_hour
    
    def _get_client_id(self):
        """获取客户端标识"""
        # 优先使用 X-Forwarded-For（反向代理场景）
        forwarded = request.headers.get('X-Forwarded-For')
        if forwarded:
            return forwarded.split(',')[0].strip()
        return request.remote_addr or 'unknown'
    
    def _clean_old_records(self, client_id, current_time):
        """清理过期记录"""
        hour_ago = current_time - 3600
        with _lock:
            _request_records[client_id] = [
                t for t in _request_records[client_id] if t > hour_ago
            ]
    
    def is_allowed(self):
        """检查是否允许请求"""
        client_id = self._get_client_id()
        current_time = time.time()
        
        self._clean_old_records(client_id, current_time)
        
        with _lock:
            records = _request_records[client_id]
            
            # 检查每分钟限制
            minute_ago = current_time - 60
            requests_last_minute = sum(1 for t in records if t > minute_ago)
            if requests_last_minute >= self.requests_per_minute:
                return False, 'minute'
            
            # 检查每小时限制
            if len(records) >= self.requests_per_hour:
                return False, 'hour'
            
            # 记录本次请求
            records.append(current_time)
            return True, None
    
    def get_remaining(self):
        """获取剩余请求次数"""
        client_id = self._get_client_id()
        current_time = time.time()
        
        with _lock:
            records = _request_records.get(client_id, [])
            minute_ago = current_time - 60
            
            requests_last_minute = sum(1 for t in records if t > minute_ago)
            requests_last_hour = len(records)
            
            return {
                'minute': max(0, self.requests_per_minute - requests_last_minute),
                'hour': max(0, self.requests_per_hour - requests_last_hour)
            }


# 默认限制器实例
default_limiter = RateLimiter(requests_per_minute=60, requests_per_hour=1000)
# 登录接口更严格的限制
login_limiter = RateLimiter(requests_per_minute=5, requests_per_hour=30)


def rate_limit(limiter=None):
    """速率限制装饰器"""
    if limiter is None:
        limiter = default_limiter
    
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            allowed, limit_type = limiter.is_allowed()
            
            if not allowed:
                remaining = limiter.get_remaining()
                if limit_type == 'minute':
                    return jsonify({
                        'error': '请求过于频繁，请稍后再试',
                        'retry_after': 60,
                        'remaining': remaining
                    }), 429
                else:
                    return jsonify({
                        'error': '已达到每小时请求限制',
                        'retry_after': 3600,
                        'remaining': remaining
                    }), 429
            
            # 添加速率限制信息到响应头
            response = f(*args, **kwargs)
            return response
        
        return decorated_function
    return decorator
