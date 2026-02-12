"""
CMS评分计算模块
"""
from data_fetcher import DataFetcher
from utils.logger import setup_logger
from config import CMS_WEIGHTS

logger = setup_logger(__name__)

class CMSCalculator:
    """CMS评分计算器"""
    
    def __init__(self, ticker, country='US'):
        self.ticker = ticker
        self.country = country
        self.fetcher = DataFetcher()
        self.data = {}
        self.scores = {}
    
    def fetch_all_data(self):
        """获取所有必要数据"""
        logger.info(f"开始获取 {self.ticker} 数据")
        
        self.data['price_df'] = self.fetcher.get_price_data(self.ticker)
        self.data['etf_info'] = self.fetcher.get_etf_info(self.ticker)
        self.data['macro'] = self.fetcher.get_macro_data(self.country)
        self.data['currency'] = self.fetcher.get_currency_data()
        
        # 计算技术指标
        if self.data['price_df'] is not None:
            df = self.data['price_df']
            self.data['rsi'] = self._compute_rsi(df['close'], period=14).iloc[-1]
            self.data['volatility'] = df['close'].pct_change().std() * (252**0.5) * 100
        
        logger.info(f"✅ 数据获取完成: {self.ticker}")
        return self.data

    def _compute_rsi(self, close, period=14):
        """简单RSI计算，避免外部依赖"""
        delta = close.diff()
        gain = delta.clip(lower=0)
        loss = -delta.clip(upper=0)

        avg_gain = gain.rolling(window=period, min_periods=period).mean()
        avg_loss = loss.rolling(window=period, min_periods=period).mean()

        rs = avg_gain / avg_loss
        rsi = 100 - (100 / (1 + rs))
        return rsi
    
    def calculate_momentum_score(self):
        """计算动量得分"""
        df = self.data.get('price_df')
        if df is None:
            return 50
        
        current = df['close'].iloc[-1]
        
        def get_return(days):
            if len(df) < days:
                return 0
            return (current / df['close'].iloc[-days] - 1) * 100
        
        r12 = get_return(252)
        r6 = get_return(126)
        r3 = get_return(63)
        
        def score(ret, thresholds):
            if ret > thresholds[0]: return 100
            if ret > thresholds[1]: return 75
            if ret > thresholds[2]: return 50
            if ret > thresholds[3]: return 25
            return 0
        
        s12 = score(r12, [50, 30, 10, 0])
        s6 = score(r6, [25, 15, 5, 0])
        s3 = score(r3, [15, 8, 3, 0])
        
        momentum = s12*0.4 + s6*0.25 + s3*0.15 + 75*0.2  # 简化相对强度
        
        logger.debug(f"{self.ticker} 动量: {momentum:.1f}")
        return momentum
    
    def calculate_risk_score(self):
        """计算风险得分"""
        vol = self.data.get('volatility', 20)
        
        if vol < 15: score = 100
        elif vol < 20: score = 80
        elif vol < 25: score = 60
        elif vol < 30: score = 40
        else: score = 20
        
        logger.debug(f"{self.ticker} 风险: {score:.1f}")
        return score
    
    def calculate_cost_score(self):
        """计算成本得分"""
        info = self.data.get('etf_info', {})
        ter = info.get('expense_ratio', 0.005)
        
        if ter is None:
            ter = 0.005
        
        ter_pct = ter * 100
        
        if ter_pct < 0.20: score = 100
        elif ter_pct < 0.40: score = 80
        elif ter_pct < 0.60: score = 60
        else: score = 40
        
        logger.debug(f"{self.ticker} 成本: {score:.1f}")
        return score
    
    def calculate_macro_score(self):
        """计算宏观得分"""
        macro = self.data.get('macro', {})
        gdp = macro.get('gdp_growth', 2.5)
        
        if gdp > 5: score = 100
        elif gdp > 3: score = 80
        elif gdp > 1: score = 60
        else: score = 40
        
        logger.debug(f"{self.ticker} 宏观: {score:.1f}")
        return score
    
    def calculate_cms(self):
        """计算最终CMS"""
        logger.info(f"计算 {self.ticker} CMS评分")
        
        self.scores['momentum'] = self.calculate_momentum_score()
        self.scores['risk'] = self.calculate_risk_score()
        self.scores['cost'] = self.calculate_cost_score()
        self.scores['macro'] = self.calculate_macro_score()
        
        # 简化其他维度
        self.scores['currency'] = 80
        self.scores['tax'] = 80
        self.scores['etf_access'] = 80
        
        # 加权
        cms = sum(
            self.scores[k] * CMS_WEIGHTS.get(k, 0)
            for k in self.scores
        )
        
        logger.info(f"✅ {self.ticker} CMS: {cms:.1f}")
        
        return {
            'ticker': self.ticker,
            'cms_score': cms,
            'breakdown': self.scores,
            'data_summary': {
                'rsi': self.data.get('rsi'),
                'volatility': self.data.get('volatility'),
                'ter': self.data.get('etf_info', {}).get('expense_ratio')
            }
        }
