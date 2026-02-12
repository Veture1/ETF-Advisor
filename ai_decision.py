import openai
import json
import os
from utils.logger import setup_logger
from config import OPENROUTER_API_KEY, OPENROUTER_MODEL

logger = setup_logger(__name__)

class AIDecisionEngine:
    """AI决策引擎"""
    
    def __init__(self):
        self.client = openai.OpenAI(
            api_key=OPENROUTER_API_KEY,
            base_url="https://openrouter.ai/api/v1",
        )
    
    def build_prompt(self, ticker, data):
        """构建提示词"""
        drift = data["drift"]
        drift_pct = drift * 100
        direction = "高于" if drift > 0 else ("低于" if drift < 0 else "等于")
        prompt = f"""
你是专业的量化交易分析师。分析{ticker}并给出再平衡建议。

## 当前状态
- 目标比例: {data['target_weight']:.0%}
- 当前比例: {data['current_weight']:.0%}
- 偏离: {drift:+.1%}（当前比例{direction}目标比例 {drift_pct:+.1f}%）

## 市场数据
- CMS评分: {data['cms_score']:.1f}/100
- RSI: {data['rsi']:.1f}
- 波动率: {data['volatility']:.1f}%
- 12月回报: {data['return_12m']:+.1f}%

## 任务
判断是否应该调回目标比例，并给出买入/卖出建议。

输出JSON格式：
{{
  "action": "买入/卖出/持有",
  "confidence": 0-100,
  "reason": "简短理由",
  "suggested_change_pct": "建议调整的百分比(正数即可,例如5.0)",
  "adjust_to_target": true/false
}}
"""
        return prompt
    
    def make_decision(self, ticker, data):
        """AI决策"""
        logger.info(f"AI分析: {ticker}")
        
        try:
            prompt = self.build_prompt(ticker, data)

            extra_headers = {}
            referer = os.getenv("OPENROUTER_HTTP_REFERER")
            title = os.getenv("OPENROUTER_X_TITLE")
            if referer:
                extra_headers["HTTP-Referer"] = referer
            if title:
                extra_headers["X-Title"] = title
            
            response = self.client.chat.completions.create(
                extra_headers=extra_headers or None,
                extra_body={},
                model=OPENROUTER_MODEL,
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
            drift = data.get('drift', 0)
            if abs(drift) > 0.02:
                action = '卖出' if drift > 0 else '买入'
                return {
                    'action': action,
                    'confidence': 50,
                    'reason': 'Fallback规则',
                    'suggested_change_pct': round(abs(drift) * 100, 1),
                    'adjust_to_target': True,
                }
            return {
                'action': '持有',
                'confidence': 50,
                'reason': 'Fallback规则',
                'suggested_change_pct': 0,
                'adjust_to_target': False,
            }
