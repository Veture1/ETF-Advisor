# Country Momentum Score (CMS) Methodology

## Proprietary Scoring System for Swiss Investment Board

### Version 1.0 | January 2026

---

## Executive Summary

The **Country Momentum Score (CMS)** is a proprietary quantitative framework designed to evaluate countries for inclusion in a momentum-based portfolio strategy. The methodology integrates multiple dimensions of analysis specifically calibrated for Swiss institutional investors, incorporating currency risk, tax efficiency, and cost considerations unique to the Swiss investment landscape.

---

## Scoring Framework Overview

The CMS is calculated on a **0-100 scale** using a weighted composite of seven key dimensions:

| Dimension | Weight | Description |
|-----------|--------|-------------|
| **Momentum Performance** | 25% | Historical price momentum and trend strength |
| **Currency Stability** | 15% | Currency depreciation risk vs CHF |
| **Investment Risk & Resilience** | 15% | Country-level investment risk assessment |
| **ETF Accessibility** | 10% | Availability and quality of ETF options |
| **Cost Efficiency** | 10% | Total cost of ownership (TER, spreads, taxes) |
| **Tax Efficiency** | 10% | Withholding tax and Swiss tax treatment |
| **Macroeconomic Fundamentals** | 15% | Economic indicators and policy environment |

**Total Weight: 100%**

---

## Dimension 1: Momentum Performance (25%)

### Indicators

| Indicator | Weight | Scoring Criteria |
|-----------|--------|------------------|
| 12-Month Return | 40% | >50%: 100pts, 30-50%: 75pts, 10-30%: 50pts, 0-10%: 25pts, <0%: 0pts |
| 6-Month Return | 25% | >25%: 100pts, 15-25%: 75pts, 5-15%: 50pts, 0-5%: 25pts, <0%: 0pts |
| 3-Month Return | 15% | >15%: 100pts, 8-15%: 75pts, 3-8%: 50pts, 0-3%: 25pts, <0%: 0pts |
| Relative Strength vs MSCI World | 20% | Outperformance >20%: 100pts, 10-20%: 75pts, 0-10%: 50pts, <0%: 25pts |

### Calculation

```
Momentum Score = (12M_Return_Score × 0.40) + (6M_Return_Score × 0.25) + 
                 (3M_Return_Score × 0.15) + (Relative_Strength_Score × 0.20)
```

---

## Dimension 2: Currency Stability (15%)

### Indicators

| Indicator | Weight | Scoring Criteria |
|-----------|--------|------------------|
| 5-Year Currency Depreciation vs CHF | 40% | <10%: 100pts, 10-20%: 75pts, 20-40%: 50pts, 40-60%: 25pts, >60%: 0pts |
| 1-Year Currency Volatility | 30% | <5%: 100pts, 5-10%: 75pts, 10-15%: 50pts, 15-20%: 25pts, >20%: 0pts |
| Interest Rate Differential | 30% | <2%: 100pts, 2-5%: 75pts, 5-8%: 50pts, 8-12%: 25pts, >12%: 0pts |

### Calculation

```
Currency Score = (Depreciation_Score × 0.40) + (Volatility_Score × 0.30) + 
                 (Interest_Diff_Score × 0.30)
```

---

## Dimension 3: Investment Risk & Resilience (15%)

### Data Source
Henley Global Investment Risk and Resilience Index (or equivalent)

### Scoring Criteria

| Global Rank | Score |
|-------------|-------|
| 1-20 | 100 |
| 21-40 | 80 |
| 41-60 | 60 |
| 61-80 | 40 |
| 81-100 | 20 |
| >100 | 0 |

### Alternative Indicators (if Henley unavailable)

| Indicator | Weight |
|-----------|--------|
| Sovereign Credit Rating | 40% |
| Political Stability Index | 30% |
| Rule of Law Index | 30% |

---

## Dimension 4: ETF Accessibility (10%)

### Indicators

| Indicator | Weight | Scoring Criteria |
|-----------|--------|------------------|
| Number of UCITS ETFs Available | 30% | >3: 100pts, 2-3: 75pts, 1: 50pts, 0: 0pts |
| Largest ETF AUM | 30% | >$1B: 100pts, $500M-1B: 75pts, $100-500M: 50pts, <$100M: 25pts |
| Average Daily Volume | 20% | >$10M: 100pts, $5-10M: 75pts, $1-5M: 50pts, <$1M: 25pts |
| Bid-Ask Spread | 20% | <0.1%: 100pts, 0.1-0.3%: 75pts, 0.3-0.5%: 50pts, >0.5%: 25pts |

---

## Dimension 5: Cost Efficiency (10%)

### Indicators

| Indicator | Weight | Scoring Criteria |
|-----------|--------|------------------|
| Total Expense Ratio (TER) | 50% | <0.20%: 100pts, 0.20-0.40%: 80pts, 0.40-0.60%: 60pts, 0.60-0.80%: 40pts, >0.80%: 20pts |
| Tracking Difference | 30% | <0.10%: 100pts, 0.10-0.25%: 75pts, 0.25-0.50%: 50pts, >0.50%: 25pts |
| Transaction Costs | 20% | <0.20%: 100pts, 0.20-0.50%: 75pts, 0.50-1.0%: 50pts, >1.0%: 25pts |

---

## Dimension 6: Tax Efficiency (10%)

### Indicators

| Indicator | Weight | Scoring Criteria |
|-----------|--------|------------------|
| ETF Domicile Tax Treatment | 40% | Ireland/Luxembourg: 100pts, Other EU: 75pts, USA: 25pts |
| Dividend Withholding Tax | 30% | 0%: 100pts, 1-10%: 75pts, 10-20%: 50pts, >20%: 25pts |
| Swiss DTA Availability | 30% | Full DTA: 100pts, Partial: 50pts, None: 0pts |

---

## Dimension 7: Macroeconomic Fundamentals (15%)

### Indicators

| Indicator | Weight | Scoring Criteria |
|-----------|--------|------------------|
| GDP Growth (YoY) | 25% | >5%: 100pts, 3-5%: 80pts, 1-3%: 60pts, 0-1%: 40pts, <0%: 20pts |
| Inflation Rate | 20% | <2%: 100pts, 2-4%: 80pts, 4-6%: 60pts, 6-10%: 40pts, >10%: 20pts |
| Current Account Balance | 20% | Surplus >3%: 100pts, 0-3%: 75pts, -3-0%: 50pts, <-3%: 25pts |
| Central Bank Policy | 20% | Easing: 100pts, Neutral: 75pts, Tightening: 50pts |
| Fiscal Deficit | 15% | <2%: 100pts, 2-4%: 75pts, 4-6%: 50pts, >6%: 25pts |

---

## Final CMS Calculation

```
CMS = (Momentum_Score × 0.25) + (Currency_Score × 0.15) + 
      (Risk_Resilience_Score × 0.15) + (ETF_Access_Score × 0.10) + 
      (Cost_Score × 0.10) + (Tax_Score × 0.10) + 
      (Macro_Score × 0.15)
```

---

## Score Interpretation

| CMS Range | Rating | Recommendation |
|-----------|--------|----------------|
| 80-100 | **Excellent** | Strong Buy - Core holding (15-25% allocation) |
| 65-79 | **Good** | Buy - Significant allocation (10-15%) |
| 50-64 | **Moderate** | Hold/Small Position - Limited allocation (5-10%) |
| 35-49 | **Weak** | Avoid - Monitor only |
| 0-34 | **Poor** | Exclude from consideration |

---

## Rebalancing Triggers

The CMS should be recalculated:

1. **Quarterly**: Full recalculation for all countries in universe
2. **Monthly**: Momentum dimension update only
3. **Event-Driven**: Upon significant macro/political events

### Rebalancing Rules

| Condition | Action |
|-----------|--------|
| CMS drops below 50 | Reduce position by 50% |
| CMS drops below 35 | Exit position entirely |
| CMS rises above 65 | Consider adding to position |
| CMS rises above 80 | Increase to maximum allocation |

---

## Country Universe

The CMS methodology is designed to evaluate the following country categories:

1. **Developed Markets**: All MSCI World constituents
2. **Emerging Markets**: All MSCI EM constituents
3. **Frontier Markets**: Selected MSCI FM constituents with adequate ETF access

---

## Data Sources

| Dimension | Primary Source | Secondary Source |
|-----------|----------------|------------------|
| Momentum | Bloomberg, Yahoo Finance | JustETF, MSCI |
| Currency | XE.com, OANDA | Swiss National Bank |
| Risk/Resilience | Henley Global Index | World Bank, IMF |
| ETF Access | JustETF, ETF.com | Bloomberg |
| Costs | ETF Provider Factsheets | JustETF |
| Tax | Swiss FTA, PWC Tax Summaries | KPMG |
| Macro | IMF, World Bank | Trading Economics |

---

## Limitations and Disclaimers

1. **Historical Performance**: Past performance does not guarantee future results
2. **Data Lag**: Some indicators may have reporting delays
3. **Qualitative Factors**: The model may not capture all qualitative risks
4. **Currency Hedging**: Scores assume unhedged positions; hedged positions require adjustment
5. **Liquidity Risk**: Small fund sizes may limit practical allocation

---

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | January 2026 | Initial methodology release |

---

*Prepared by: Investment Strategy Team*
*For: Swiss Professional Investment Board*
*Classification: Confidential*
