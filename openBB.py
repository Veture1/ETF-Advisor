from openbb import obb
import pandas as pd

# 1) 拿 VOO 的历史数据
res = obb.etf.historical(symbol="VOO", provider="yfinance")
df = res.to_dataframe()

# 确保日期是索引、按时间排序
df = df.sort_values("date").set_index("date")

# 2) 计算简单 RSI（以收盘价为例）
def compute_rsi(close: pd.Series, period: int = 14) -> pd.Series:
    delta = close.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.rolling(window=period, min_periods=period).mean()
    avg_loss = loss.rolling(window=period, min_periods=period).mean()

    rs = avg_gain / avg_loss
    rsi = 100 - (100 / (1 + rs))
    return rsi

df["rsi_14"] = compute_rsi(df["close"], period=14)

print(df[["close", "rsi_14"]].tail())
