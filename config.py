import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# API配置
OPENROUTER_API_KEY = os.getenv('OPENROUTER_API_KEY')
OPENROUTER_MODEL = os.getenv('OPENROUTER_MODEL', 'deepseek/deepseek-chat')

# 投资组合配置
PORTFOLIO_CONFIG = {
    'QQQ': {
        'target_weight': 0.42,
        'name': '美国科技',
        'country': 'US'
    },
    'INDA': {
        'target_weight': 0.25,
        'name': '印度',
        'country': 'IN'
    },
    'EWT': {
        'target_weight': 0.15,
        'name': '台湾',
        'country': 'TW'
    },
    'AAXJ': {
        'target_weight': 0.10,
        'name': '亚洲科技',
        'country': 'ASIA'
    },
    'EWP': {
        'target_weight': 0.08,
        'name': '西班牙',
        'country': 'ES'
    }
}

# CMS权重配置
CMS_WEIGHTS = {
    'momentum': 0.25,
    'currency': 0.15,
    'risk': 0.15,
    'etf_access': 0.10,
    'cost': 0.10,
    'tax': 0.10,
    'macro': 0.15
}

# 再平衡规则
REBALANCE_RULES = {
    'min_drift': 0.05,          # 最小偏离阈值（5%）
    'max_drift': 0.15,          # 最大偏离阈值（15%）
    'min_holding_days': 7,      # 最小持有天数
    'transaction_cost': 0.001   # 交易成本（0.1%）
}

# 数据配置
DATA_CONFIG = {
    'cache_days': int(os.getenv('DATA_CACHE_DAYS', 7)),
    'price_history_months': 12,
    'data_provider': 'yfinance'
}

# 日志配置
LOG_CONFIG = {
    'level': os.getenv('LOG_LEVEL', 'INFO'),
    'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    'file': 'data/logs/app.log'
}

# 宏观数据预设值（定期手动更新）？
MACRO_PRESETS = {
    'US': {'gdp_growth': 2.5, 'inflation': 3.2, 'interest_rate': 5.25},
    'IN': {'gdp_growth': 6.5, 'inflation': 5.5, 'interest_rate': 6.50},
    'TW': {'gdp_growth': 3.5, 'inflation': 2.8, 'interest_rate': 2.00},
    'ES': {'gdp_growth': 2.0, 'inflation': 3.5, 'interest_rate': 4.50},
    'ASIA': {'gdp_growth': 4.0, 'inflation': 3.0, 'interest_rate': 4.00},
}
