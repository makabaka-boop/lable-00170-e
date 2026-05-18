"""Hero模型"""
from datetime import datetime
from .db import db

class Hero(db.Model):
    """首页Banner数据模型"""
    __tablename__ = 'hero'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False, default='精密电子制造')
    subtitle = db.Column(db.Text, nullable=False, default='专业的SMT贴片加工服务')
    badge = db.Column(db.String(200), nullable=False, default='行业领先的SMT贴片制造商')
    button1_text = db.Column(db.String(100), nullable=False, default='立即咨询')
    button2_text = db.Column(db.String(100), nullable=False, default='了解更多')
    stat1_value = db.Column(db.String(50), nullable=False, default='15+')
    stat2_value = db.Column(db.String(50), nullable=False, default='500+')
    stat3_value = db.Column(db.String(50), nullable=False, default='99.8%')
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'subtitle': self.subtitle,
            'badge': self.badge,
            'button1Text': self.button1_text,
            'button2Text': self.button2_text,
            'stat1Value': self.stat1_value,
            'stat2Value': self.stat2_value,
            'stat3Value': self.stat3_value,
            'updatedAt': self.updated_at.isoformat()
        }
