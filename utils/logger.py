"""
日志工具
"""
import logging
import os
import sys
from config import LOG_CONFIG

def setup_logger(name):
    """设置logger"""
    
    # 创建logs目录
    os.makedirs('data/logs', exist_ok=True)

    # 尝试将控制台编码切换到UTF-8，避免Windows下Unicode报错
    try:
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        if hasattr(sys.stderr, "reconfigure"):
            sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    
    # 创建logger
    logger = logging.getLogger(name)
    logger.setLevel(LOG_CONFIG['level'])
    
    # 避免重复添加handler
    if logger.handlers:
        return logger
    
    # 控制台handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_formatter = logging.Formatter(
        '%(levelname)s - %(message)s'
    )
    console_handler.setFormatter(console_formatter)
    
    # 文件handler
    file_handler = logging.FileHandler(LOG_CONFIG['file'], encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_formatter = logging.Formatter(LOG_CONFIG['format'])
    file_handler.setFormatter(file_formatter)
    
    # 添加handlers
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)
    
    return logger
