"""数据模型模块"""
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# 延迟导入模型类以避免循环导入
def init_models():
    """初始化所有模型"""
    from .user import User
    from .hero import Hero
    from .service import Service
    from .product import Product
    from .about import About
    from .contact import Contact
    from .settings import Settings
    from .contact_message import ContactMessage
    return {
        'User': User,
        'Hero': Hero,
        'Service': Service,
        'Product': Product,
        'About': About,
        'Contact': Contact,
        'Settings': Settings,
        'ContactMessage': ContactMessage
    }
