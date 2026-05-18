"""Flask应用主文件 - 重构后的版本"""
from flask import Flask, jsonify
from flask_cors import CORS
import os
from config import Config
from utils.logger import app_logger, operation_logger

# 初始化Flask应用
app = Flask(__name__)
app.config.from_object(Config)

# 创建 uploads 目录
os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)

# 初始化数据库 - 使用共享的db实例
from models.db import db
db.init_app(app)

# 启用CORS
CORS(app, 
     resources={
         r"/api/*": {
             "origins": Config.CORS_ORIGINS,
             "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
             "allow_headers": ["Content-Type", "Authorization"],
             "supports_credentials": True
         },
         r"/uploads/*": {
             "origins": Config.CORS_ORIGINS,
             "methods": ["GET", "OPTIONS"],
             "allow_headers": ["Content-Type"],
             "supports_credentials": True
         }
     },
     supports_credentials=True)

# 导入模型（必须在db初始化之后）
from models.user import User
from models.hero import Hero
from models.service import Service
from models.product import Product
from models.about import About
from models.contact import Contact
from models.settings import Settings
from models.contact_message import ContactMessage

# 导入路由
from routes.auth import auth_bp
from routes.hero import hero_bp
from routes.services import services_bp
from routes.products import products_bp
from routes.common import common_bp

# 注册蓝图
app.register_blueprint(auth_bp, url_prefix='/api')
app.register_blueprint(hero_bp, url_prefix='/api/hero')
app.register_blueprint(services_bp, url_prefix='/api/services')
app.register_blueprint(products_bp, url_prefix='/api/products')
app.register_blueprint(common_bp, url_prefix='/api')

# 注册上传文件路由（独立路由，不在 /api 前缀下）
from flask import send_from_directory
from config import Config
@app.route('/uploads/<filename>')
def serve_uploaded_file(filename):
    """提供上传的文件"""
    try:
        return send_from_directory(Config.UPLOAD_FOLDER, filename)
    except Exception as e:
        app_logger.error(f'获取上传文件错误: {str(e)}')
        return jsonify({'error': '文件不存在'}), 404

# 健康检查
@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'message': '服务器运行正常'})

# 错误处理
@app.errorhandler(404)
def not_found(error):
    app_logger.warning(f'404错误: {error}')
    return jsonify({'error': '资源不存在'}), 404

@app.errorhandler(500)
def internal_error(error):
    app_logger.error(f'500错误: {error}')
    db.session.rollback()
    return jsonify({'error': '服务器内部错误'}), 500

# 初始化数据库
def init_db():
    """初始化数据库"""
    with app.app_context():
        db.create_all()
        
        # 检查是否已有数据，如果没有则创建默认数据
        if Hero.query.first() is None:
            hero = Hero()
            db.session.add(hero)
        
        about = About.query.first()
        default_image_url = 'https://images.unsplash.com/photo-1581091226825-a6a2a5aee158?w=800&h=600&fit=crop&auto=format'
        if about is None:
            about = About(media_type='image', media_url=default_image_url)
            db.session.add(about)
        else:
            # 迁移旧数据：如果 media_url 为空但 image_url 有值，迁移数据
            if not about.media_url and about.image_url:
                about.media_url = about.image_url
                about.media_type = 'image'
            # 如果 media_url 为空，设置默认值
            if not about.media_url:
                about.media_url = default_image_url
                about.media_type = 'image'
            db.session.add(about)
        
        if Contact.query.first() is None:
            contact = Contact()
            db.session.add(contact)
        
        if Settings.query.first() is None:
            settings = Settings()
            db.session.add(settings)
        
        # 添加默认服务
        if Service.query.count() == 0:
            default_services = [
                Service(title='SMT贴片加工', description='采用国际先进的贴片设备，精度达到±0.1mm，支持0201-BGA等多种元器件贴装'),
                Service(title='质量检测', description='配备AOI自动光学检测、X-ray检测等先进设备，确保产品质量100%可控'),
                Service(title='PCB组装', description='提供从设计、打样、小批量到大批量生产的全套PCB组装服务'),
                Service(title='快速交付', description='完善的生产计划管理，支持加急订单，最快24小时交付样品'),
                Service(title='技术支持', description='专业的技术团队提供全程技术支持，解决生产中的各类问题'),
                Service(title='数据管理', description='完整的生产数据追溯系统，支持ISO9001、IPC等国际标准认证')
            ]
            db.session.add_all(default_services)
        
        # 添加默认产品
        if Product.query.count() == 0:
            default_products = [
                Product(name='消费电子', description='手机、平板、智能穿戴等消费类电子产品的贴片加工', 
                       image_url='https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=400&h=300&fit=crop&auto=format'),
                Product(name='工业控制', description='工业控制器、PLC、变频器等工业设备的电子组件',
                       image_url='https://images.unsplash.com/photo-1581092160562-40aa08e78837?w=400&h=300&fit=crop&auto=format'),
                Product(name='通信设备', description='5G基站、路由器、交换机等通信设备的高精度贴片',
                       image_url='https://images.unsplash.com/photo-1544197150-b99a580bb7a8?w=400&h=300&fit=crop&auto=format'),
                Product(name='医疗设备', description='医疗监测设备、诊断仪器等医疗电子产品的组装',
                       image_url='https://images.unsplash.com/photo-1530026405186-ed1f139313f8?w=400&h=300&fit=crop&auto=format'),
                Product(name='汽车电子', description='车载控制系统、传感器等汽车电子产品的精密制造',
                       image_url='https://images.unsplash.com/photo-1492144534655-ae79c964c9d7?w=400&h=300&fit=crop&auto=format'),
                Product(name='新能源', description='光伏逆变器、储能系统等新能源设备的电子组件',
                       image_url='https://images.unsplash.com/photo-1509391366360-2e959784a276?w=400&h=300&fit=crop&auto=format')
            ]
            db.session.add_all(default_products)
        
        # 创建默认管理员用户（如果不存在）
        if User.query.count() == 0:
            admin_user = User(
                username=Config.ADMIN_USERNAME,
                email='admin@fulkang.com',
                role='admin'
            )
            admin_user.set_password(Config.ADMIN_PASSWORD)
            db.session.add(admin_user)
            app_logger.info(f'创建默认管理员用户: {Config.ADMIN_USERNAME}')
        else:
            # 检查默认管理员是否存在，如果不存在则创建
            admin_user = User.query.filter_by(username=Config.ADMIN_USERNAME).first()
            if not admin_user:
                admin_user = User(
                    username=Config.ADMIN_USERNAME,
                    email='admin@fulkang.com',
                    role='admin'
                )
                admin_user.set_password(Config.ADMIN_PASSWORD)
                db.session.add(admin_user)
                app_logger.info(f'创建默认管理员用户: {Config.ADMIN_USERNAME}')
        
        db.session.commit()
        app_logger.info('数据库初始化完成')

if __name__ == '__main__':
    init_db()
    app_logger.info('应用启动')
    app.run(debug=True, host='0.0.0.0', port=5001)
