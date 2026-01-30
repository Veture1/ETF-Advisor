from utils.logger import setup_logger
from config import REBALANCE_RULES

logger = setup_logger(__name__)

class RuleEngine:
    """规则引擎"""
    
    def __init__(self):
        self.rules = REBALANCE_RULES
    
    def check_drift(self, target, current):
        """检查偏离度"""
        drift = abs(current - target)
        
        if drift < self.rules['min_drift']:
            return False, f"偏离{drift:.1%} < 阈值{self.rules['min_drift']:.1%}"
        
        if drift > self.rules['max_drift']:
            return True, f"偏离{drift:.1%} > 强制阈值{self.rules['max_drift']:.1%}"
        
        return None, f"偏离{drift:.1%}，需AI判断"
    
    def check_all_rules(self, ticker, target_weight, current_weight, 
                       cms_score, rsi, days_since_last_trade):
        """检查所有规则"""
        logger.info(f"规则检查: {ticker}")
        
        # 规则1: 偏离度
        drift_result, drift_msg = self.check_drift(target_weight, current_weight)
        logger.info(f"  偏离检查: {drift_msg}")
        
        if drift_result == False:
            return {'action': '持有', 'reason': drift_msg, 'pass_to_ai': False}
        
        if drift_result == True:
            return {'action': '强制调整', 'reason': drift_msg, 'pass_to_ai': False}
        
        # 规则2: 持有期
        if days_since_last_trade < self.rules['min_holding_days']:
            msg = f"距上次操作仅{days_since_last_trade}天"
            logger.info(f"  持有期检查: {msg}")
            return {'action': '持有', 'reason': msg, 'pass_to_ai': False}
        
        # 规则3: 极端情况
        if cms_score < 50:
            msg = f"CMS({cms_score:.1f}) < 50，质量过低"
            logger.warning(f"  极端检查: {msg}")
            return {'action': '强制卖出', 'reason': msg, 'pass_to_ai': False}
        
        if rsi > 90:
            msg = f"RSI({rsi:.1f}) > 90，极度超买"
            logger.warning(f"  极端检查: {msg}")
            return {'action': '强制卖出', 'reason': msg, 'pass_to_ai': False}
        
        if rsi < 10:
            msg = f"RSI({rsi:.1f}) < 10，极度超卖"
            logger.warning(f"  极端检查: {msg}")
            return {'action': '强制买入', 'reason': msg, 'pass_to_ai': False}
        
        # 通过所有规则，交给AI
        logger.info(f"  ✅ 通过规则检查，进入AI决策")
        return {'pass_to_ai': True}