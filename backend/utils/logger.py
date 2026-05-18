"""日志工具模块"""
import logging
import os
from logging.handlers import RotatingFileHandler

# 延迟导入Config以避免循环导入
try:
    from config import Config
except ImportError:
    # 如果导入失败，使用默认配置
    class Config:
        LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
        LOG_FILE = os.getenv('LOG_FILE', 'logs/app.log')
        LOG_MAX_BYTES = int(os.getenv('LOG_MAX_BYTES', '10485760'))
        LOG_BACKUP_COUNT = int(os.getenv('LOG_BACKUP_COUNT', '5'))

def setup_logger(name='app', log_file=None, level=None):
    """设置日志记录器"""
    logger = logging.getLogger(name)
    
    # 如果已经配置过，直接返回
    if logger.handlers:
        return logger
    
    # 设置日志级别
    log_level = level or getattr(logging, Config.LOG_LEVEL.upper(), logging.INFO)
    logger.setLevel(log_level)
    
    # 创建日志目录
    if log_file:
        log_dir = os.path.dirname(log_file)
        if log_dir and not os.path.exists(log_dir):
            os.makedirs(log_dir, exist_ok=True)
    
    # 文件处理器（带轮转）
    if log_file:
        file_handler = RotatingFileHandler(
            log_file,
            maxBytes=Config.LOG_MAX_BYTES,
            backupCount=Config.LOG_BACKUP_COUNT,
            encoding='utf-8'
        )
        file_handler.setLevel(log_level)
        file_formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s'
        )
        file_handler.setFormatter(file_formatter)
        logger.addHandler(file_handler)
    
    # 控制台处理器
    console_handler = logging.StreamHandler()
    console_handler.setLevel(log_level)
    console_formatter = logging.Formatter(
        '%(asctime)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s'
    )
    console_handler.setFormatter(console_formatter)
    logger.addHandler(console_handler)
    
    return logger

# 创建应用日志记录器
app_logger = setup_logger('app', Config.LOG_FILE)
operation_logger = setup_logger('operation', 'logs/operation.log')
