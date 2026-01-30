import openai
import json
from utils.logger import setup_logger
from config import DEEPSEEK_API_KEY

logger = setup_logger(__name__)

class AIDecisionEngine:
    """AI决策引擎"""
    
    def __init__(self):
        self.client = openai.OpenAI(
            api_key=DEEPSEEK_API_KEY,
            base_url="https://api.deepseek.com"
        )
    
    def build_prompt(self, ticker, data):
        """构建提示词"""
        prompt = f"""
你是专业的量化交易分析师。分析{ticker}并给出再平衡建议。

## 当前状态
- 目标比例: {data['target_weight']:.0%}
- 当前比例: {data['current_weight']:.0%}
- 偏离: {data['drift']:+.1%}

## 市场数据
- CMS评分: {data['cms_score']:.1f}/100
- RSI: {data['rsi']:.1f}
- 波动率: {data['volatility']:.1f}%
- 12月回报: {data['return_12m']:+.1f}%

## 任务
判断是否应该调回目标比例。

输出JSON格式：
{{
  "action": "调整/持有",
  "confidence": 0-100,
  "reason": "简短理由"
}}
"""
        return prompt
    
    def make_decision(self, ticker, data):
        """AI决策"""
        logger.info(f"AI分析: {ticker}")
        
        try:
            prompt = self.build_prompt(ticker, data)
            
            response = self.client.chat.completions.create(
                model="deepseek-chat",
                messages=[
                    {"role": "system", "content": "你是专业的投资分析师，输出简洁的JSON。"},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                response_format={"type": "json_object"}
            )
            
            result = json.loads(response.choices[0].message.content)
            logger.info(f"  AI建议: {result['action']} (置信度{result['confidence']})")
            
            return result
            
        except Exception as e:
            logger.error(f"AI决策失败: {e}")
            # fallback: 简单规则
            if abs(data['drift']) > 0.08 and data['rsi'] > 70:
                return {'action': '调整', 'confidence': 50, 'reason': 'Fallback规则'}
            else:
                return {'action': '持有', 'confidence': 50, 'reason': 'Fallback规则'}