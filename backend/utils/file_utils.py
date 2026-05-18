"""文件处理工具"""
import os
from werkzeug.utils import secure_filename
from datetime import datetime

# 允许的图片扩展名
ALLOWED_IMAGE_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp', 'svg'}
# 允许的视频扩展名
ALLOWED_VIDEO_EXTENSIONS = {'mp4', 'webm', 'ogg', 'mov', 'avi', 'mkv'}
# 所有允许的扩展名
ALLOWED_EXTENSIONS = ALLOWED_IMAGE_EXTENSIONS | ALLOWED_VIDEO_EXTENSIONS

def allowed_file(filename, file_type='all'):
    """检查文件扩展名是否允许
    
    Args:
        filename: 文件名
        file_type: 'image', 'video', 或 'all'
    """
    if '.' not in filename:
        return False
    
    ext = filename.rsplit('.', 1)[1].lower()
    
    if file_type == 'image':
        return ext in ALLOWED_IMAGE_EXTENSIONS
    elif file_type == 'video':
        return ext in ALLOWED_VIDEO_EXTENSIONS
    else:
        return ext in ALLOWED_EXTENSIONS

def get_file_type(filename):
    """根据文件名判断文件类型
    
    Returns:
        'image', 'video', 或 None
    """
    if '.' not in filename:
        return None
    
    ext = filename.rsplit('.', 1)[1].lower()
    
    if ext in ALLOWED_IMAGE_EXTENSIONS:
        return 'image'
    elif ext in ALLOWED_VIDEO_EXTENSIONS:
        return 'video'
    else:
        return None

def generate_filename(original_filename):
    """生成安全的文件名"""
    filename = secure_filename(original_filename)
    timestamp = datetime.utcnow().strftime('%Y%m%d%H%M%S_')
    return timestamp + filename
