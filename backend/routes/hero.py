"""Hero路由"""
from flask import Blueprint, request, jsonify
from models.hero import Hero
from models.db import db
from utils.logger import app_logger, operation_logger
from utils.security import require_auth

hero_bp = Blueprint('hero', __name__)

@hero_bp.route('', methods=['GET'])
def get_hero():
    """获取首页Banner数据"""
    try:
        hero = Hero.query.first()
        if not hero:
            hero = Hero()
            db.session.add(hero)
            db.session.commit()
        return jsonify(hero.to_dict())
    except Exception as e:
        app_logger.error(f'获取Hero数据错误: {str(e)}')
        return jsonify({'error': '获取数据失败'}), 500

@hero_bp.route('', methods=['PUT'])
@require_auth
def update_hero():
    """更新首页Banner数据"""
    try:
        data = request.get_json()
        hero = Hero.query.first()
        if not hero:
            hero = Hero()
        
        hero.title = data.get('title', hero.title)
        hero.subtitle = data.get('subtitle', hero.subtitle)
        hero.badge = data.get('badge', hero.badge)
        hero.button1_text = data.get('button1Text', hero.button1_text)
        hero.button2_text = data.get('button2Text', hero.button2_text)
        hero.stat1_value = data.get('stat1Value', hero.stat1_value)
        hero.stat2_value = data.get('stat2Value', hero.stat2_value)
        hero.stat3_value = data.get('stat3Value', hero.stat3_value)
        
        db.session.add(hero)
        db.session.commit()
        operation_logger.info('Hero数据已更新')
        return jsonify({'message': '首页Banner已更新', 'data': hero.to_dict()}), 200
    except Exception as e:
        app_logger.error(f'更新Hero数据错误: {str(e)}')
        db.session.rollback()
        return jsonify({'error': '更新失败'}), 500
