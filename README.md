# ETF-Advisor

## Project Overview

ETF-Advisor is a quantitative decision-support system designed for managing global ETF portfolios.

The primary goal of the project is not to predict short-term price movements, but to:

> Maintain a predefined portfolio allocation,  
> evaluate the condition of each country market using the Country Momentum Score (CMS),  
> rebalance the portfolio when appropriate,  
> and restore positions to their target weights.

The system emphasizes disciplined, structured asset allocation rather than emotion-driven market timing.

------------------------------------------------------------------------

## Core Objectives

1. Build a clear and interpretable country scoring framework (CMS)  
2. Provide quantitative signals indicating whether an ETF portfolio requires rebalancing  
3. Guide the portfolio back toward its original target weights when the portfolio structure deviates  
4. Provide a standardized approach for managing country-to-ETF mappings

This project is positioned as:

An asset allocation management tool  
rather than an active trading system.

------------------------------------------------------------------------

## ETF Portfolio Management Logic

### 1. Initial Allocation (Target Allocation)

For example:

| Country | ETF | Target Weight |
|---------|-----|---------------|
| US | VOO | 40% |
| JP | EWJ | 20% |
| CH | EWL | 15% |
| DE | EWG | 15% |
| Emerging | EEM | 10% |

This represents the long-term strategic allocation.

------------------------------------------------------------------------

### 2. After Market Movements

As markets rise and fall, actual portfolio weights will deviate from their targets:

- Some country markets outperform → their portfolio weights increase  
- Some country markets underperform → their portfolio weights decrease

As a result, the portfolio structure may become unbalanced.

------------------------------------------------------------------------

### 3. Role of CMS

The Country Momentum Score is used to assess:

- Whether a country's market still maintains structural strength  
- Whether there are meaningful risk signals  
- Whether it is appropriate to restore the original target weight

CMS does not directly determine the exact amount to buy or sell. Instead, it provides a quantitative basis for structural portfolio decisions.

------------------------------------------------------------------------

### 4. Rebalancing Principles

Rebalancing is considered when:

- The portfolio weight deviation exceeds a predefined threshold (e.g. ±5%)  
- CMS indicates that the underlying market structure has not materially deteriorated

In this case:

> The portfolio is rebalanced back to its target allocation.

If CMS indicates structural risk, the restoration may be delayed or the target adjustment may be modified.

------------------------------------------------------------------------

## Country Momentum Score (CMS)

CMS is a weighted composite scoring framework ranging from 0 to 100. It incorporates:

1. Market momentum  
2. Currency stability  
3. Investment risk and resilience  
4. ETF accessibility  
5. Cost efficiency  
6. Tax efficiency  
7. Macroeconomic fundamentals

Calculation pipeline:

    Raw Data → Normalization → Weighted Aggregation → CMS Score

------------------------------------------------------------------------

## Importance of ETF Identification Information

This project places particular emphasis on three core identifiers:

### 1. ETF Name

Official standardized ETF names should be used to avoid ambiguity.

Examples:

- Vanguard S&P 500 ETF
- iShares MSCI Japan ETF

------------------------------------------------------------------------

### 2. Country Code

A consistent ISO standard should be used, for example:

- US
- JP
- CH
- DE

Non-standard abbreviations should be avoided.

------------------------------------------------------------------------

### 3. ISIN (International Securities Identification Number)

An ISIN is a unique international identifier for a financial security, including ETFs.

Examples:

- US9229083632
- IE00B4L5Y983

ISINs are important for:

- Unique security identification  
- Consistency across exchanges  
- Avoiding ticker-symbol conflicts  
- Accurate database mapping

When building the portfolio database, the ISIN should be used as the primary key.

------------------------------------------------------------------------

## System Architecture

### Data Layer

- Market data retrieval  
- Macroeconomic indicator collection  
- ETF reference data retrieval

### Scoring Layer

- Indicator normalization  
- Weight application  
- CMS calculation

### Decision Layer

- Determine whether rebalancing is required  
- Generate structural portfolio recommendations

### Execution Interface

- Receive a list of countries  
- Calculate scores  
- Output rankings and structural assessments

------------------------------------------------------------------------

## End-to-End Workflow

1. Define the target ETF portfolio and allocation weights  
2. Establish ETF → country mappings, including ISINs  
3. Retrieve data periodically  
4. Calculate CMS  
5. Check deviations between actual and target portfolio weights  
6. Determine whether rebalancing should be performed  
7. Generate an output report

Simplified workflow:

    Allocation → Monitoring → Scoring → Deviation Detection → Rebalancing Decision → Output

------------------------------------------------------------------------

## Design Philosophy

- Emphasize discipline rather than prediction  
- Emphasize structure rather than emotion  
- Emphasize standardized identifier management  
- Emphasize long-term portfolio stability

The core principle of the system is:

> Within a long-term asset allocation framework,  
> maintain portfolio structural stability through a rational scoring mechanism.

------------------------------------------------------------------------

## License

MIT License
