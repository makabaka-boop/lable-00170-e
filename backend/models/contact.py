"""Contact模型"""
from datetime import datetime
from .db import db

class Contact(db.Model):
    """联系信息数据模型"""
    __tablename__ = 'contact'
    
    id = db.Column(db.Integer, primary_key=True)
    address = db.Column(db.String(200), nullable=False, default='四川省成都市高新区')
    phone = db.Column(db.String(50), nullable=False, default='+86 (028) 1234-5678')
    email = db.Column(db.String(100), nullable=False, default='info@fulkang.com')
    work_time = db.Column(db.String(100), nullable=False, default='周一至周五 9:00-18:00')
    wechat = db.Column(db.String(100), nullable=False, default='fulkang_tech')
    qq = db.Column(db.String(50), nullable=False, default='123456789')
    weibo = db.Column(db.String(100), nullable=False, default='@富尔康电子')
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'address': self.address,
            'phone': self.phone,
            'email': self.email,
            'workTime': self.work_time,
            'wechat': self.wechat,
            'qq': self.qq,
            'weibo': self.weibo,
            'updatedAt': self.updated_at.isoformat()
        }
