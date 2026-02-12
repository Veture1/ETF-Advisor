"""
Lightweight smoke tests for core modules.
Run: python smoke_test.py
"""
from __future__ import annotations

import os
import sys
from typing import Tuple

import pandas as pd

from data_fetcher import DataFetcher
from cms_calculator import CMSCalculator
from rule_engine import RuleEngine
from ai_decision import AIDecisionEngine


def check(condition: bool, message: str) -> Tuple[bool, str]:
    return (condition, message)


def run_data_fetcher() -> Tuple[bool, str]:
    f = DataFetcher(use_cache=False)

    df = f.get_price_data("QQQ")
    if df is None or df.empty:
        return check(False, "data_fetcher.price_df empty")
    required_cols = {"open", "high", "low", "close", "volume"}
    if not required_cols.issubset(set(df.columns)):
        return check(False, f"data_fetcher.price_df missing cols: {required_cols - set(df.columns)}")
    if not isinstance(df.index, pd.DatetimeIndex):
        return check(False, "data_fetcher.price_df index is not DatetimeIndex")

    info = f.get_etf_info("QQQ")
    if not info or "name" not in info:
        return check(False, "data_fetcher.etf_info missing name")

    macro = f.get_macro_data("US")
    for k in ("gdp_growth", "inflation", "interest_rate"):
        if k not in macro:
            return check(False, f"data_fetcher.macro missing {k}")

    fx = f.get_currency_data("USDCHF=X")
    for k in ("current_rate", "depreciation_12m", "volatility_12m"):
        if k not in fx or not isinstance(fx[k], (int, float)):
            return check(False, f"data_fetcher.currency missing/invalid {k}")

    return check(True, "data_fetcher OK")


def run_cms_calculator() -> Tuple[bool, str]:
    calc = CMSCalculator("QQQ", "US")
    calc.fetch_all_data()
    res = calc.calculate_cms()
    if not (0 <= res.get("cms_score", -1) <= 100):
        return check(False, "cms_calculator cms_score out of range")
    return check(True, "cms_calculator OK")


def run_rule_engine() -> Tuple[bool, str]:
    r = RuleEngine()
    _ = r.check_all_rules("QQQ", 0.4, 0.41, 70, 50, 10)
    _ = r.check_all_rules("QQQ", 0.4, 0.50, 70, 50, 10)
    _ = r.check_all_rules("QQQ", 0.4, 0.41, 40, 50, 10)
    return check(True, "rule_engine OK")


def run_ai_decision() -> Tuple[bool, str]:
    # If no key, just validate prompt building.
    ai = AIDecisionEngine()
    prompt = ai.build_prompt(
        "QQQ",
        {
            "target_weight": 0.4,
            "current_weight": 0.45,
            "drift": 0.05,
            "cms_score": 70,
            "rsi": 55,
            "volatility": 20,
            "return_12m": 12,
        },
    )
    if not prompt or "JSON" not in prompt:
        return check(False, "ai_decision prompt invalid")

    if not os.getenv("DEEPSEEK_API_KEY"):
        return check(True, "ai_decision prompt OK (no API key)")

    try:
        res = ai.make_decision(
            "QQQ",
            {
                "target_weight": 0.4,
                "current_weight": 0.45,
                "drift": 0.05,
                "cms_score": 70,
                "rsi": 55,
                "volatility": 20,
                "return_12m": 12,
            },
        )
        if "action" not in res or "confidence" not in res or "reason" not in res:
            return check(False, "ai_decision missing fields")
    except Exception as e:
        return check(False, f"ai_decision call failed: {e}")

    return check(True, "ai_decision OK")


def main() -> int:
    tests = [
        ("data_fetcher", run_data_fetcher),
        ("cms_calculator", run_cms_calculator),
        ("rule_engine", run_rule_engine),
        ("ai_decision", run_ai_decision),
    ]

    failed = 0
    for name, fn in tests:
        ok, msg = fn()
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {name}: {msg}")
        if not ok:
            failed += 1

    if failed:
        print(f"\n{failed} test(s) failed.")
        return 1
    print("\nAll smoke tests passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
