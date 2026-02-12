"""
数据获取模块
功能：从OpenBB、Yahoo Finance等获取价格、指标、宏观数据
"""
from openbb import obb
import pandas as pd
from datetime import datetime, timedelta
import yfinance as yf
from utils.logger import setup_logger
from utils.helpers import save_json, load_json, is_cache_valid
from config import DATA_CONFIG, MACRO_PRESETS

logger = setup_logger(__name__)

class DataFetcher:
    """数据获取类"""
    
    def __init__(self, use_cache=True):
        self.use_cache = use_cache
        self.cache_dir = 'data/cache'
        # 确保缓存目录存在
        import os
        os.makedirs(self.cache_dir, exist_ok=True)
    
    def get_price_data(self, ticker, months=12):
        """获取价格数据"""
        cache_file = f"{self.cache_dir}/price_{ticker}.json"
        
        # 检查缓存
        if self.use_cache and is_cache_valid(cache_file, DATA_CONFIG['cache_days']):
            logger.info(f"使用缓存数据: {ticker}")
            cached_data = load_json(cache_file)
            
            if cached_data is not None:
                # 重建DataFrame
                df = pd.DataFrame(cached_data)
                
                # 如果有日期列，设为索引
                if 'date' in df.columns:
                    df['date'] = pd.to_datetime(df['date'])
                    df.set_index('date', inplace=True)
                elif 'index' in df.columns:
                    df['index'] = pd.to_datetime(df['index'])
                    df.set_index('index', inplace=True)
                
                return df
        
        # 获取新数据
        logger.info(f"获取价格数据: {ticker}")
        try:
            end_date = datetime.now()
            start_date = end_date - timedelta(days=months*30+30)
            
            data = obb.equity.price.historical(
                symbol=ticker,
                start_date=start_date.strftime('%Y-%m-%d'),
                provider="yfinance"
            )
            
            df = data.to_df()
            
            # 保存前清理数据
            # 确保列名是小写的
            df.columns = df.columns.str.lower()

            # 统一日期索引
            if 'date' in df.columns:
                df['date'] = pd.to_datetime(df['date'])
                df.set_index('date', inplace=True)
            elif 'index' in df.columns:
                df['index'] = pd.to_datetime(df['index'])
                df.set_index('index', inplace=True)
            elif not isinstance(df.index, pd.DatetimeIndex):
                # 某些provider直接把日期放在索引里
                if df.index.name in ('date', 'index'):
                    df.index = pd.to_datetime(df.index)
                else:
                    inferred = pd.api.types.infer_dtype(df.index, skipna=True)
                    if inferred in ('datetime', 'date'):
                        df.index = pd.to_datetime(df.index)
            
            # 保存缓存
            save_json(df, cache_file)
            
            logger.info(f"✅ {ticker}: 获取了 {len(df)} 天数据")
            return df
            
        except Exception as e:
            logger.error(f"❌ {ticker}: 获取失败 - {e}")
            return None
    
    def get_etf_info(self, ticker):
        """获取ETF基本信息"""
        cache_file = f"{self.cache_dir}/info_{ticker}.json"
        
        if self.use_cache and is_cache_valid(cache_file, 30):  # 缓存30天
            logger.info(f"使用缓存ETF信息: {ticker}")
            return load_json(cache_file)
        
        logger.info(f"获取ETF信息: {ticker}")
        try:
            # 用yfinance（更稳定）
            etf = yf.Ticker(ticker)
            info = etf.info
            
            etf_data = {
                'name': info.get('longName', ticker),
                'expense_ratio': info.get('annualReportExpenseRatio'),
                'aum': info.get('totalAssets'),
                'category': info.get('category', 'N/A')
            }
            
            save_json(etf_data, cache_file)
            logger.info(f"✅ {ticker}: 信息获取成功")
            return etf_data
            
        except Exception as e:
            logger.error(f"❌ {ticker}: 信息获取失败 - {e}")
            return None
    
    def get_macro_data(self, country_code):
        """获取宏观数据（使用预设值）"""
        logger.info(f"获取宏观数据: {country_code}")
        return MACRO_PRESETS.get(country_code, MACRO_PRESETS['US'])
    
    def get_currency_data(self, pair="USDCHF=X", months=12):
        """获取汇率数据"""
        logger.info(f"获取汇率: {pair}")
        try:
            etf = yf.Ticker(pair)
            hist = etf.history(period=f"{months}mo")
            
            if hist.empty:
                raise Exception("未获取到汇率数据")
            
            current = hist['Close'].iloc[-1]
            year_ago = hist['Close'].iloc[0]
            depreciation = (current / year_ago - 1) * 100
            volatility = hist['Close'].pct_change().std() * (252 ** 0.5) * 100
            
            return {
                'current_rate': float(current),
                'depreciation_12m': float(depreciation),
                'volatility_12m': float(volatility)
            }
        except Exception as e:
            logger.warning(f"汇率获取失败，使用默认值: {e}")
            return {
                'current_rate': 1.0,
                'depreciation_12m': 0,
                'volatility_12m': 5
            }
