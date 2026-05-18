"""About模型"""
from datetime import datetime
from .db import db

class About(db.Model):
    """关于我们数据模型"""
    __tablename__ = 'about'
    
    id = db.Column(db.Integer, primary_key=True)
    intro = db.Column(db.Text, nullable=False, default='四川富尔康电子科技有限公司是一家专业从事电子元件贴片加工的高新技术企业。')
    experience = db.Column(db.String(50), nullable=False, default='15+')
    clients = db.Column(db.String(50), nullable=False, default='500+')
    quality_rate = db.Column(db.String(50), nullable=False, default='99.8%')
    response_time = db.Column(db.String(50), nullable=False, default='24h')
    # 媒体相关字段
    media_type = db.Column(db.String(20), nullable=False, default='image')  # 'image' 或 'video'
    media_url = db.Column(db.String(500), nullable=False, default='https://images.unsplash.com/photo-1581091226825-a6a2a5aee158?w=800&h=600&fit=crop&auto=format')
    # 保留 image_url 字段以兼容旧数据
    image_url = db.Column(db.String(500), nullable=True)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        # 为了兼容性，如果 media_url 为空但 image_url 有值，使用 image_url
        media_url = self.media_url or self.image_url or ''
        media_type = self.media_type or 'image'
        
        return {
            'id': self.id,
            'intro': self.intro,
            'experience': self.experience,
            'clients': self.clients,
            'qualityRate': self.quality_rate,
            'responseTime': self.response_time,
            'mediaType': media_type,
            'mediaUrl': media_url,
            # 保持向后兼容
            'imageUrl': media_url,
            'updatedAt': self.updated_at.isoformat()
        }
