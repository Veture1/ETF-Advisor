"""
辅助函数
"""
import json
from datetime import datetime, date
import os
import pandas as pd
import numpy as np

def save_json(data, filepath):
    """保存数据到JSON（处理pandas和numpy类型）"""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    
    # 如果是DataFrame，转换为dict
    if isinstance(data, pd.DataFrame):
        # 重置索引，把日期变成普通列
        data = data.reset_index()
        # 转换为dict
        data = data.to_dict('records')
    
    # 清理不能序列化的类型
    def clean_data(obj):
        """递归清理数据"""
        if isinstance(obj, (np.integer, np.int64)):
            return int(obj)
        elif isinstance(obj, (np.floating, np.float64)):
            if np.isnan(obj):
                return None
            return float(obj)
        elif isinstance(obj, np.ndarray):
            return obj.tolist()
        elif isinstance(obj, pd.Timestamp):
            return obj.isoformat()
        elif isinstance(obj, datetime):
            return obj.isoformat()
        elif isinstance(obj, date):
            return obj.isoformat()
        elif isinstance(obj, dict):
            return {k: clean_data(v) for k, v in obj.items()}
        elif isinstance(obj, (list, tuple)):
            return [clean_data(item) for item in obj]
        else:
            return obj
    
    cleaned_data = clean_data(data)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(cleaned_data, f, indent=2, ensure_ascii=False)

def load_json(filepath):
    """从JSON加载数据"""
    if not os.path.exists(filepath):
        return None
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except json.JSONDecodeError as e:
        print(f"⚠️ JSON解析失败: {filepath}")
        print(f"   错误: {e}")
        # 删除损坏的文件
        os.remove(filepath)
        print(f"   已删除损坏的缓存文件")
        return None
    except Exception as e:
        print(f"⚠️ 读取文件失败: {e}")
        return None

def calculate_returns(prices):
    """计算收益率"""
    if len(prices) < 2:
        return 0
    return (prices[-1] / prices[0] - 1) * 100

def is_cache_valid(cache_path, max_age_days=7):
    """检查缓存是否有效"""
    if not os.path.exists(cache_path):
        return False
    
    try:
        file_time = os.path.getmtime(cache_path)
        age_days = (datetime.now().timestamp() - file_time) / 86400
        return age_days < max_age_days
    except Exception:
        return False
