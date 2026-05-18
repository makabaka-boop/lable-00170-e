"""Settings模型"""
from datetime import datetime
from .db import db

class Settings(db.Model):
    """系统设置数据模型"""
    __tablename__ = 'settings'
    
    id = db.Column(db.Integer, primary_key=True)
    site_title = db.Column(db.String(200), nullable=False, default='四川富尔康电子科技有限公司')
    site_desc = db.Column(db.Text, nullable=False, default='专业的SMT贴片加工服务商')
    icp = db.Column(db.String(100), nullable=False, default='蜀ICP备XXXXXXXX号')
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'siteTitle': self.site_title,
            'siteDesc': self.site_desc,
            'icp': self.icp,
            'updatedAt': self.updated_at.isoformat()
        }
