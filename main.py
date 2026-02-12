from cms_calculator import CMSCalculator
from rule_engine import RuleEngine
from ai_decision import AIDecisionEngine
from utils.logger import setup_logger
import time

logger = setup_logger(__name__)

def _prompt_float(prompt, min_val=None, max_val=None):
    while True:
        try:
            val = float(input(prompt).strip())
        except ValueError:
            print("请输入数字。")
            continue
        if min_val is not None and val < min_val:
            print(f"必须 >= {min_val}")
            continue
        if max_val is not None and val > max_val:
            print(f"必须 <= {max_val}")
            continue
        return val


def get_user_portfolio():
    """运行时输入组合配置（测试阶段）"""
    print("请输入ETF数量（例如 3）：")
    n = int(_prompt_float("> ", min_val=1, max_val=50))
    portfolio = {}
    for i in range(n):
        print(f"\nETF #{i+1}")
        ticker = input("Ticker (例如 QQQ): ").strip().upper()
        target = _prompt_float("目标权重 % (例如 40): ", min_val=0, max_val=100) / 100
        current = _prompt_float("当前权重 % (例如 35): ", min_val=0, max_val=100) / 100
        country = input("国家代码 (默认 US): ").strip().upper() or "US"
        name = input("名称/备注 (可空): ").strip() or ticker
        portfolio[ticker] = {
            "target_weight": target,
            "current_weight": current,
            "name": name,
            "country": country,
        }
    return portfolio


def analyze_portfolio(portfolio_config):
    """分析整个投资组合"""
    logger.info("="*60)
    logger.info("开始投资组合分析")
    logger.info("="*60)
    
    # 初始化
    rule_engine = RuleEngine()
    ai_engine = AIDecisionEngine()
    
    results = {}
    
    for ticker, config in portfolio_config.items():
        logger.info(f"\n{'#'*60}")
        logger.info(f"# 分析: {ticker} ({config['name']})")
        logger.info(f"{'#'*60}\n")
        
        try:
            # 1. 计算CMS
            calc = CMSCalculator(ticker, config['country'])
            calc.fetch_all_data()
            cms_result = calc.calculate_cms()
            
            # 2. 规则检查（模拟当前持仓）
            rule_check = rule_engine.check_all_rules(
                ticker=ticker,
                target_weight=config['target_weight'],
                current_weight=config['current_weight'],
                cms_score=cms_result['cms_score'],
                rsi=cms_result['data_summary']['rsi'],
                days_since_last_trade=10
            )
            
            # 3. AI决策（如果通过规则）
            if rule_check.get('pass_to_ai'):
                drift = config['current_weight'] - config['target_weight']
                ai_decision = ai_engine.make_decision(
                    ticker=ticker,
                    data={
                        'target_weight': config['target_weight'],
                        'current_weight': config['current_weight'],
                        'drift': drift,
                        'cms_score': cms_result['cms_score'],
                        'rsi': cms_result['data_summary']['rsi'],
                        'volatility': cms_result['data_summary']['volatility'],
                        'return_12m': 15  # 简化
                    }
                )
                final_action = ai_decision['action']
                final_reason = ai_decision['reason']
            else:
                final_action = rule_check['action']
                final_reason = rule_check['reason']
            
            # 4. 汇总结果
            results[ticker] = {
                'cms_score': cms_result['cms_score'],
                'action': final_action,
                'reason': final_reason
            }
            
            logger.info(f"✅ {ticker} 完成: {final_action}")
            
            # 避免API限流
            time.sleep(2)
            
        except Exception as e:
            logger.error(f"❌ {ticker} 分析失败: {e}")
            results[ticker] = {'error': str(e)}
    
    # 输出汇总
    logger.info(f"\n{'='*60}")
    logger.info("📊 投资组合分析汇总")
    logger.info(f"{'='*60}\n")
    
    for ticker, result in results.items():
        if 'error' not in result:
            logger.info(f"{ticker:6s} | CMS:{result['cms_score']:5.1f} | {result['action']:6s} | {result['reason']}")
    
    return results

if __name__ == "__main__":
    portfolio = get_user_portfolio()
    results = analyze_portfolio(portfolio)
